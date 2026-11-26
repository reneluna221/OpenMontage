"""Expose OpenMontage's local production tools over MCP stdio."""

from __future__ import annotations

import asyncio
import base64
from dataclasses import asdict
from io import BytesIO
import json
import os
from pathlib import Path
import shutil
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
    os.chdir(ROOT)

from mcp import types
from mcp.server.lowlevel import Server
from mcp.server.stdio import stdio_server
from PIL import Image

from lib.checkpoint import get_completed_stages, get_next_stage
from lib.paths import PROJECTS_DIR
from lib.pipeline_loader import list_pipelines, load_pipeline
from tools.analysis.frame_sampler import FrameSampler
from tools.analysis.scene_detect import SceneDetect
from tools.analysis.shot_similarity import ShotSimilarity
from tools.analysis.visual_qa import VisualQA
from tools.audio.audio_mixer import AudioMixer
from tools.base_tool import ToolResult
from tools.graphics.image_cutout import ImageCutout
from tools.tool_registry import ToolRegistry
from tools.video.video_compose import VideoCompose

registry = ToolRegistry()
for tool in (VideoCompose(), AudioMixer(), FrameSampler(), SceneDetect(), VisualQA(), ImageCutout(), ShotSimilarity()):
    registry.register(tool)

server = Server("openmontage")

PROJECT_ID = {"type": "string", "pattern": r"^[a-z0-9][a-z0-9_-]*$"}

PROJECT_TOOLS = (
    types.Tool(
        name="openmontage_doctor",
        description="Check the installed OpenMontage render engines, local binaries, and pipeline catalog.",
        inputSchema={"type": "object", "additionalProperties": False},
    ),
    types.Tool(
        name="openmontage_project",
        description="Inspect an imported OpenMontage project, its pipeline, review gates and artifact paths.",
        inputSchema={
            "type": "object",
            "properties": {"project_id": PROJECT_ID},
            "required": ["project_id"],
            "additionalProperties": False,
        },
    ),
    types.Tool(
        name="openmontage_render_project",
        description=(
            "Render a project's saved artifacts/edit_decisions.json with native video_compose. "
            "Use a new MP4 filename for each revision. An optional draft scale is supported for Remotion atelier."
        ),
        inputSchema={
            "type": "object",
            "properties": {
                "project_id": PROJECT_ID,
                "output_name": {"type": "string", "pattern": r"^[a-zA-Z0-9][a-zA-Z0-9._-]*\.mp4$"},
                "scale": {"type": "number", "minimum": 0.1, "maximum": 1},
                "concurrency": {"type": "integer", "minimum": 1, "description": "Optional number of Remotion atelier render workers."},
                "audio_path": {"type": "string", "description": "Optional mix path inside the project directory."},
                "browser_executable": {"type": "string", "description": "Optional path to an existing Chrome or Chromium binary."},
            },
            "required": ["project_id", "output_name"],
            "additionalProperties": False,
        },
    ),
)


def read_object(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"Expected a JSON object in {path}.")
    return data


def doctor() -> dict[str, Any]:
    return {
        "edition": "OpenMontage renemonster01",
        "edition_version": "0.1.0",
        "root": str(ROOT),
        "projects_dir": str(PROJECTS_DIR.resolve()),
        "python": sys.executable,
        "binaries": {name: shutil.which(name) for name in ("ffmpeg", "ffprobe", "node", "npx")},
        "render_engines": registry.get("video_compose").get_info()["render_engines"],
        "tools": {name: registry.get(name).get_status().value for name in registry.list_all()},
        "pipelines": sorted(list_pipelines()),
    }


def project_path(project_id: str) -> Path:
    root = PROJECTS_DIR.resolve()
    path = (root / project_id).resolve()
    if path.parent != root or not (path / "project.json").is_file():
        raise ValueError(f"OpenMontage project {project_id!r} was not found under {root}.")
    return path


def project_info(project_id: str) -> dict[str, Any]:
    path = project_path(project_id)
    metadata = read_object(path / "project.json")
    pipeline = metadata["pipeline_type"]
    manifest = load_pipeline(pipeline)
    return {
        "project": metadata,
        "path": str(path),
        "manifest": f"pipeline_defs/{pipeline}.yaml",
        "stages": [
            {k: stage[k] for k in ("name", "skill", "checkpoint_required", "human_approval_default") if k in stage}
            for stage in manifest["stages"]
        ],
        "completed_stages": get_completed_stages(path.parent, project_id, pipeline),
        "next_stage": get_next_stage(path.parent, project_id, pipeline),
        "artifacts": sorted(str(file) for file in (path / "artifacts").glob("*.json")),
        "renders": sorted(str(file) for file in (path / "renders").glob("*.mp4")),
    }


def render_project(args: dict[str, Any]) -> ToolResult:
    path = project_path(args["project_id"])
    decisions = read_object(path / "artifacts" / "edit_decisions.json")
    output = path / "renders" / args["output_name"]
    if output.exists() or output.is_symlink():
        raise ValueError(f"{output} already exists. Use a new filename for this revision.")

    render_options = {name: args[name] for name in ("scale", "concurrency") if name in args}
    if render_options:
        if decisions.get("composition_mode") != "atelier" or decisions.get("render_runtime") != "remotion":
            raise ValueError("Scale and concurrency overrides are supported for saved Remotion atelier compositions.")
        decisions["bespoke"].update(render_options)

    inputs = {"operation": "render", "edit_decisions": decisions, "output_path": str(output)}
    manifest = path / "artifacts" / "asset_manifest.json"
    if manifest.is_file():
        inputs["asset_manifest"] = read_object(manifest)
    if audio := args.get("audio_path"):
        mix = (path / audio).resolve()
        if not mix.is_relative_to(path) or not mix.is_file():
            raise ValueError("audio_path must identify an existing mix inside the project.")
        inputs["audio_path"] = str(mix)
    if browser := args.get("browser_executable"):
        inputs["remotion_browser_executable"] = browser
    return registry.get("video_compose").execute(inputs)


def review_images(artifacts: list[str]) -> list[types.ImageContent]:
    images = []
    for path in artifacts[:6]:
        try:
            with Image.open(path) as frame, BytesIO() as buffer:
                frame.thumbnail((640, 640))
                frame.convert("RGB").save(buffer, "JPEG", quality=85, optimize=True)
                data = base64.b64encode(buffer.getvalue()).decode("ascii")
                images.append(types.ImageContent(type="image", data=data, mimeType="image/jpeg"))
        except OSError:
            continue  # The native result still contains the frame path.
    return images


@server.list_tools()
async def list_tools() -> list[types.Tool]:
    tools = list(PROJECT_TOOLS)
    for name in registry.list_all():
        tool = registry.get(name)
        description = f"Run OpenMontage {name}. {', '.join(tool.capabilities)}."
        if name == "visual_qa":
            description += " The review operation returns up to six thumbnails to inspect here."
        tools.append(types.Tool(name=name, description=description, inputSchema=tool.input_schema))
    return tools


def call_tool(name: str, args: dict[str, Any]) -> types.CallToolResult:
    if name == "openmontage_doctor":
        detail = doctor()
    elif name == "openmontage_project":
        detail = project_info(args["project_id"])
    elif name == "openmontage_render_project":
        detail = asdict(render_project(args))
    else:
        detail = asdict(registry.get(name).execute(args))

    content = [types.TextContent(type="text", text=json.dumps(detail, ensure_ascii=False, default=str))]
    if name == "visual_qa" and args["operation"] == "review" and detail["success"]:
        content.extend(review_images(detail["artifacts"]))
    return types.CallToolResult(content=content, isError=detail.get("success") is False)


@server.call_tool()
async def handle_call(name: str, arguments: dict[str, Any]) -> types.CallToolResult:
    return await asyncio.to_thread(call_tool, name, arguments)


async def main() -> None:
    async with stdio_server() as (reader, writer):
        await server.run(reader, writer, server.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())
