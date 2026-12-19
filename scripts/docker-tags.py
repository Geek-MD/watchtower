#!/usr/bin/env python3
"""Generate Docker Hub tags for the explicitly supported workflow events."""

import json
import os
from pathlib import Path
import re
import sys

IMAGE = "edisonmontes/watchtower"


def image_tags(event, payload, version):
    if not re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError("VERSION must have the format vMAJOR.MINOR.PATCH")
    if event == "pull_request":
        return [f"{IMAGE}:pr-{int(payload['number'])}"]
    if event == "workflow_dispatch":
        return [f"{IMAGE}:dev"]
    if event != "release" or payload.get("action") != "published":
        raise ValueError("Only published releases, manual builds, and PR validation are supported")
    release = payload["release"]
    if release.get("draft") or release.get("tag_name") != version:
        raise ValueError("A published release tag must match VERSION")
    tags = [f"{IMAGE}:{version[1:]}"]
    if release.get("prerelease") is False:
        tags.append(f"{IMAGE}:latest")
    return tags


def main():
    try:
        payload = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
        version = (Path(__file__).resolve().parent.parent / "VERSION").read_text().strip()
        tags = image_tags(os.environ["GITHUB_EVENT_NAME"], payload, version)
    except (OSError, ValueError, KeyError) as error:
        sys.exit(f"Docker image metadata error: {error}")
    print("tags<<DOCKER_TAGS")
    print("\n".join(tags))
    print("DOCKER_TAGS")


if __name__ == "__main__":
    main()
