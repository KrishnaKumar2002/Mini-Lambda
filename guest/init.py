#!/usr/bin/env python3
import json
import sys

from guest.runner import execute_user_code


def main() -> int:
    payload = json.load(sys.stdin)
    result = execute_user_code(payload.get("code", ""), timeout=int(payload.get("timeout", 5)))
    json.dump(result, sys.stdout)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
