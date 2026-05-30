import sys
import re
import json

with open("signatures.db") as f:
    db = json.load(f)

def validate(file):
    with open(file) as f:
        lines = f.readlines()

    for line in lines:
        if "CALL" in line:
            match = re.search(r"CALL\s+(\w+)\((.*?)\)", line)
            if match:
                name = match.group(1)
                args = [a.strip() for a in match.group(2).split(",")]

                print(f"\nChecking: {line.strip()}")

                if name not in db:
                    print("[ERROR] Procedure not found")
                    continue

                expected = db[name]["args"]

                if len(args) != len(expected):
                    print("[ERROR] Argument count mismatch")
                    continue

                print("[INFO] Arguments matched (basic check)")

validate(sys.argv[1])
