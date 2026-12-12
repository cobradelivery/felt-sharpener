"""Start a built Felt Sharpener executable and check it serves the game and the harness API.

Usage: python packaging/smoke_test.py dist/FeltSharpener[.exe]
"""
import json
import socket
import subprocess
import sys
import time
import urllib.request


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def get(url):
    with urllib.request.urlopen(url, timeout=5) as r:
        return r.status, r.read()


def main(exe):
    port = free_port()
    base = f"http://127.0.0.1:{port}/"
    proc = subprocess.Popen([exe, "--port", str(port), "--no-browser"])
    try:
        for _ in range(60):  # one-file builds unpack on first start, so allow some time
            try:
                status, body = get(base + "api/health")
                break
            except OSError:
                time.sleep(0.5)
        else:
            raise SystemExit("executable never answered on " + base)
        assert json.loads(body)["harness"] == "felt-sharpener", body
        status, body = get(base)
        assert status == 200 and b"<html" in body.lower(), "index.html not served"
        status, body = get(base + "js/main.js")
        assert status == 200 and body, "js/main.js not served"
        status, body = get(base + "api/prompt")
        assert "Texas Hold'em" in json.loads(body)["prompt"], "coach prompt missing"
        try:
            get(base + "base_library.zip")
            raise SystemExit("bundle internals are being served")
        except urllib.error.HTTPError as e:
            assert e.code == 404
        # A second launch must hand off to the running copy instead of failing or picking a new port.
        second = subprocess.run([exe, "--port", str(port), "--no-browser"], capture_output=True, text=True, timeout=60)
        assert second.returncode == 0 and "already running" in second.stdout, second.stdout + second.stderr
        print("smoke test passed:", exe)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()


if __name__ == "__main__":
    main(sys.argv[1])
