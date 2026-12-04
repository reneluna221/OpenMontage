"""Create a transparent image layer on the CPU with rembg."""

from __future__ import annotations

from functools import cached_property
from importlib.util import find_spec
from io import BytesIO
from pathlib import Path
from typing import Any

from PIL import Image, ImageOps

from tools.base_tool import BaseTool, DependencyError, ToolResult, ToolTier


class ImageCutout(BaseTool):
    name = "image_cutout"
    version = "0.1.0"
    tier = ToolTier.CORE
    capability = "image_processing"
    provider = "rembg"
    dependencies = ["python:rembg", "python:onnxruntime"]
    install_instructions = "Use Python 3.11+ and install requirements-renemonster01.txt."
    capabilities = ["remove_image_background", "export_transparent_png"]
    side_effects = ["downloads and caches the u2netp model on first use", "writes a new PNG file"]
    user_visible_verification = ["Inspect hair, hands and other fine edges before compositing."]

    input_schema = {
        "type": "object",
        "properties": {
            "input_path": {"type": "string", "description": "Path to a local still image."},
            "output_path": {"type": "string", "description": "New PNG path for the transparent subject."},
            "alpha_matting": {"type": "boolean", "default": False, "description": "Refine soft edges at a higher CPU cost."},
        },
        "required": ["input_path", "output_path"],
        "additionalProperties": False,
    }

    def check_dependencies(self) -> None:
        if find_spec("rembg") is None or find_spec("onnxruntime") is None:
            raise DependencyError(self.install_instructions)

    @cached_property
    def session(self):
        from rembg import new_session

        return new_session("u2netp", providers=["CPUExecutionProvider"])

    def execute(self, inputs: dict[str, Any]) -> ToolResult:
        try:
            self.check_dependencies()
            from rembg import remove

            output = Path(inputs["output_path"]).resolve()
            if output.suffix.lower() != ".png":
                raise ValueError("The output file must be a .png.")
            if output.exists():
                raise FileExistsError(f"Choose a new output path: {output}")
            with Image.open(Path(inputs["input_path"])) as original:
                subject = remove(ImageOps.exif_transpose(original), session=self.session,
                                 alpha_matting=inputs.get("alpha_matting", False)).convert("RGBA")
            width, height = subject.size
            minimum, maximum = subject.getchannel("A").getextrema()
            if minimum == 255 or maximum == 0:
                return ToolResult(success=False, error="The model did not separate a foreground from its background.")
            output.parent.mkdir(parents=True, exist_ok=True)
            with BytesIO() as buffer:
                subject.save(buffer, format="PNG")
                with output.open("xb") as stream:
                    stream.write(buffer.getbuffer())
        except Exception as exc:
            return ToolResult(success=False, error=str(exc))

        return ToolResult(success=True, data={"output": str(output), "width": width, "height": height,
                                            "model": "u2netp", "mode": "RGBA"}, artifacts=[str(output)])
