#!/usr/bin/env python3

import json
import sys
from pathlib import Path


REQUIRED_SCENE_FIELDS = {
    "id",
    "type",
    "start",
    "duration",
    "narration",
    "visual",
    "motion",
    "caption",
    "audio",
    "emotion",
}


def fail(message):
    print(f"Error: {message}", file=sys.stderr)
    raise SystemExit(1)


def require_number(value, field):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        fail(f"{field} must be a number")


def main():
    if len(sys.argv) != 2:
        print(
            "Usage: python3 validate_storyboard.py <storyboard.json>",
            file=sys.stderr,
        )
        raise SystemExit(2)

    path = Path(sys.argv[1])
    if not path.is_file():
        fail(f"file not found: {path}")

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        fail(f"invalid JSON: {error}")

    if not isinstance(data, dict):
        fail("storyboard root must be a JSON object")

    for field in ("title", "format", "fps", "canvas", "scenes"):
        if field not in data:
            fail(f"missing root field: {field}")

    require_number(data["fps"], "fps")
    if data["fps"] <= 0:
        fail("fps must be greater than zero")

    canvas = data["canvas"]
    if not isinstance(canvas, dict):
        fail("canvas must be an object")
    for field in ("width", "height"):
        if field not in canvas:
            fail(f"missing canvas field: {field}")
        require_number(canvas[field], f"canvas.{field}")
        if canvas[field] <= 0:
            fail(f"canvas.{field} must be greater than zero")

    scenes = data["scenes"]
    if not isinstance(scenes, list) or not scenes:
        fail("scenes must be a non-empty array")

    ids = set()
    previous_end = 0
    word_count = 0

    for index, scene in enumerate(scenes):
        label = f"scenes[{index}]"
        if not isinstance(scene, dict):
            fail(f"{label} must be an object")

        missing = REQUIRED_SCENE_FIELDS - scene.keys()
        if missing:
            fail(f"{label} missing fields: {', '.join(sorted(missing))}")

        scene_id = scene["id"]
        if not isinstance(scene_id, str) or not scene_id:
            fail(f"{label}.id must be a non-empty string")
        if scene_id in ids:
            fail(f"duplicate scene id: {scene_id}")
        ids.add(scene_id)

        for field in REQUIRED_SCENE_FIELDS - {"id", "start", "duration"}:
            if not isinstance(scene[field], str) or not scene[field].strip():
                fail(f"{label}.{field} must be a non-empty string")

        require_number(scene["start"], f"{label}.start")
        require_number(scene["duration"], f"{label}.duration")
        if scene["start"] < 0:
            fail(f"{label}.start cannot be negative")
        if scene["duration"] <= 0:
            fail(f"{label}.duration must be greater than zero")
        if scene["start"] < previous_end:
            fail(f"{label} overlaps the previous scene")

        previous_end = scene["start"] + scene["duration"]
        word_count += len(scene["narration"].split())

    duration = previous_end
    expected_words = duration * 2.5
    if word_count > expected_words * 1.25:
        print(
            "Warning: narration may be too dense for a natural 150-wpm pace.",
            file=sys.stderr,
        )

    print(
        f"Valid: {len(scenes)} scenes, "
        f"{duration:.2f} seconds, "
        f"{word_count} spoken words."
    )


if __name__ == "__main__":
    main()
