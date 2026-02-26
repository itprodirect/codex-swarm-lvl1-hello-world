import subprocess
import sys


def run(*args: str) -> str:
    out = subprocess.check_output(
        [sys.executable, "-m", "swarm_hello.cli", *args])
    return out.decode().strip()


def test_default():
    assert run() == "hello, world"


def test_name():
    assert run("--name", "Nick") == "hello, Nick"


def test_json():
    assert run("--name", "Nick", "--json") == '{"message": "hello, Nick"}'
