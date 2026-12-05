#!/usr/bin/env python3
"""Preview the captured Daniel Initiative site.

Serves each route at the same clean path as the live site (for example
/program) without redirecting to a trailing slash.
"""

from __future__ import annotations

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import urllib.parse

ROOT = Path(__file__).resolve().parent


class Handler(SimpleHTTPRequestHandler):
    def translate_path(self, path: str) -> str:
        parsed = urllib.parse.urlparse(path)
        rel = urllib.parse.unquote(parsed.path).lstrip("/")
        root = ROOT
        candidate = (root / rel).resolve()
        try:
            candidate.relative_to(root)
        except ValueError:
            return str(root / "missing")

        if ".git" in candidate.relative_to(root).parts:
            return str(root / "missing")

        if candidate.is_dir():
            index = candidate / "index.html"
            if index.is_file():
                return str(index)
        if candidate.is_file():
            return str(candidate)

        nested = (root / rel / "index.html").resolve()
        try:
            nested.relative_to(root)
        except ValueError:
            return str(candidate)
        if nested.is_file():
            return str(nested)
        return str(candidate)


def main() -> None:
    parser = argparse.ArgumentParser(description="Preview the Daniel Initiative site snapshot")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8080)
    args = parser.parse_args()
    server = ThreadingHTTPServer(
        (args.host, args.port),
        partial(Handler, directory=str(ROOT)),
    )
    print(f"Serving {ROOT} at http://{args.host}:{args.port}/")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped")


if __name__ == "__main__":
    main()
