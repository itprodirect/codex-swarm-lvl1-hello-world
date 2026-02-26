import argparse
import json

def main() -> None:
    p = argparse.ArgumentParser(prog="swarm-hello")
    p.add_argument("--name", default="world")
    p.add_argument("--json", action="store_true", help="output JSON")
    args = p.parse_args()

    msg = f"hello, {args.name}"
    if args.json:
        print(json.dumps({"message": msg}))
    else:
        print(msg)