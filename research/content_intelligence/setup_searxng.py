#!/usr/bin/env python3
"""Start one local-only, keyless SearXNG container with persistent config."""
import argparse
import secrets
import shutil
import subprocess
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--runtime", choices=("docker", "podman"), default="docker")
    a = p.parse_args()
    if not shutil.which(a.runtime):
        p.error(f"Install the free {a.runtime} container runtime before running this command.")
    home = Path.home() / ".bt38-intelligence" / "searxng"
    config = home / "config"
    data = home / "data"
    config.mkdir(parents=True, exist_ok=True)
    data.mkdir(parents=True, exist_ok=True)
    settings = config / "settings.yml"
    if not settings.exists():
        with settings.open("x", encoding="utf-8") as f:
            f.write("use_default_settings: true\n"
                    "general:\n  instance_name: BT38 local search\n"
                    "search:\n  formats:\n    - html\n    - json\n  safe_search: 1\n"
                    "server:\n  secret_key: '" + secrets.token_urlsafe(32) + "'\n"
                    "  limiter: false\n  image_proxy: false\n")
    print("Starting a loopback-only search service. Existing settings are preserved.")
    subprocess.run([a.runtime, "run", "-d", "--name", "bt38-searxng",
                    "-p", "127.0.0.1:8080:8080",
                    "-v", f"{config}:/etc/searxng", "-v", f"{data}:/var/cache/searxng",
                    "docker.io/searxng/searxng:latest"], check=True)
    print("Container started. Check http://127.0.0.1:8080 before running the pilot.")
    print(f"Stop with {a.runtime} stop bt38-searxng; restart with {a.runtime} start bt38-searxng.")


if __name__ == "__main__":
    main()
