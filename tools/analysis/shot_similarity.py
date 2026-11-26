"""Flag visually similar stills for editorial review."""

from __future__ import annotations

from itertools import combinations
import json
from pathlib import Path
from typing import Any

from PIL import Image, ImageOps

from tools.base_tool import BaseTool, DependencyError, ToolResult, ToolTier


class ShotSimilarity(BaseTool):
    name = "shot_similarity"
    version = "0.1.0"
    tier = ToolTier.ANALYZE
    capability = "analysis"
    provider = "imagehash"
    dependencies = ["python:imagehash"]
    install_instructions = "Install ImageHash with requirements-renemonster01.txt."
    capabilities = ["flag_near_duplicate_stills"]
    user_visible_verification = ["Inspect flagged pairs in the timeline before replacing shots."]

    input_schema = {
        "type": "object",
        "oneOf": [{"required": ["image_paths"]}, {"required": ["timeline_path"]}],
        "properties": {
            "image_paths": {
                "type": "array", "minItems": 2,
                "items": {"type": "string"},
                "description": "Still images or frame samples in editorial order.",
            },
            "timeline_path": {
                "type": "string",
                "description": "Archivo Nexo timeline JSON with fps and cuts containing src and start. Videos are skipped.",
            },
            "threshold": {"type": "integer", "minimum": 0, "maximum": 64, "default": 8},
            "max_pairs": {"type": "integer", "minimum": 1, "maximum": 100, "default": 30},
        },
        "additionalProperties": False,
    }

    def execute(self, inputs: dict[str, Any]) -> ToolResult:
        try:
            self.check_dependencies()
            import imagehash

            if "timeline_path" in inputs:
                shots, skipped = self._timeline_stills(Path(inputs["timeline_path"]))
            else:
                shots = [{"path": str(Path(path).resolve()), "shot": i}
                         for i, path in enumerate(inputs["image_paths"], 1)]
                skipped = 0
            threshold = inputs.get("threshold", 8)
            limit = inputs.get("max_pairs", 30)
            signatures = {}
            for shot in shots:
                path = shot["path"]
                if path not in signatures:
                    with Image.open(path) as image:
                        image = ImageOps.exif_transpose(image)
                        signatures[path] = (imagehash.phash(image), imagehash.dhash(image))
        except (DependencyError, OSError, ValueError, TypeError, KeyError) as exc:
            return ToolResult(success=False, error=str(exc))

        pairs = []
        for first, second in combinations(shots, 2):
            a, b = signatures[first["path"]], signatures[second["path"]]
            perceptual = int(a[0] - b[0])
            difference = int(a[1] - b[1])
            if max(perceptual, difference) <= threshold:
                pairs.append({"first": first, "second": second,
                              "perceptual_distance": perceptual, "difference_distance": difference})
        pairs.sort(key=lambda pair: pair["perceptual_distance"] + pair["difference_distance"])
        return ToolResult(success=True, data={
            "stills": len(shots), "skipped_video_cuts": skipped,
            "threshold": threshold, "match_count": len(pairs), "pairs": pairs[:limit],
        })

    @staticmethod
    def _timeline_stills(path: Path) -> tuple[list[dict], int]:
        timeline = json.loads(path.read_text(encoding="utf-8"))
        fps = float(timeline["fps"])
        if not 0 < fps < float("inf"):
            raise ValueError("Timeline FPS must be positive and finite.")
        shots = []
        for number, cut in enumerate(timeline["cuts"], 1):
            source = (path.parent / cut["src"]).resolve()
            if source.suffix.lower() in {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp"}:
                shots.append({"path": str(source), "shot": number, "seconds": round(cut["start"] / fps, 3)})
        return shots, len(timeline["cuts"]) - len(shots)
