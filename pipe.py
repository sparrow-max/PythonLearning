import json
import sys

for line in sys.stdin:
    obj: object = json.loads(line)
    print(obj)
    if isinstance(obj, dict) and "a" in obj:
        print(obj["a"] * 2)
