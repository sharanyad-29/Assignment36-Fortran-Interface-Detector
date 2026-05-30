import sys
import re
import json

db = {}

def extract(file):
    with open(file) as f:
        lines = f.readlines()

    proc = None
    args = []

    for line in lines:
        if "SUBROUTINE" in line:
            match = re.search(r"SUBROUTINE\s+(\w+)\((.*?)\)", line)
            if match:
                proc = match.group(1)
                args = [a.strip() for a in match.group(2).split(",")]
                db[proc] = {"args": args, "types": []}

        elif "REAL" in line and proc:
            db[proc]["types"] = ["REAL"] * len(args)

        elif "INTEGER" in line and proc:
            db[proc]["types"] = ["INTEGER"] * len(args)

extract(sys.argv[1])

with open("signatures.db", "w") as f:
    json.dump(db, f, indent=2)

print("Signatures extracted")

