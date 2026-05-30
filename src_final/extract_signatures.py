import re
import json
import sys

db = {}

procedure_count = 0
duplicate_count = 0

for filename in sys.argv[1:]:

    with open(filename) as f:
        lines = f.readlines()

    proc = None
    args = []

    for line in lines:

        line = line.strip()

        # Detect subroutine
        if line.upper().startswith("SUBROUTINE"):

            match = re.search(
                r"SUBROUTINE\s+(\w+)\((.*?)\)",
                line,
                re.IGNORECASE
            )

            if match:

                proc = match.group(1).upper()

                args = [
                    a.strip().upper()
                    for a in match.group(2).split(",")
                ]

                procedure_count += 1

                if proc in db:

                    duplicate_count += 1

                    print(
                        f"[ERROR] Duplicate procedure definition: {proc}"
                    )

                db[proc] = {
                    "args": args,
                    "types": [None] * len(args),
                    "ranks": [0] * len(args),
                    "intent": [None] * len(args)
                }

        # REAL declarations
        elif "REAL" in line.upper() and "::" in line and proc:

            match = re.search(
                r"REAL\((\d+)\)(.*)::\s*(.*)",
                line,
                re.IGNORECASE
            )

            if match:

                kind = f"REAL({match.group(1)})"

                attrs = match.group(2).upper()

                vars_decl = [
                    v.strip().upper()
                    for v in match.group(3).split(",")
                ]

                current_intent = None

                if "INTENT(IN)" in attrs:
                    current_intent = "IN"

                elif "INTENT(OUT)" in attrs:
                    current_intent = "OUT"

                elif "INTENT(INOUT)" in attrs:
                    current_intent = "INOUT"

                for i, arg in enumerate(args):

                    for var in vars_decl:

                        clean_var = var.split("(")[0]

                        if arg == clean_var:

                            db[proc]["types"][i] = kind

                            db[proc]["intent"][i] = current_intent

                            if "(" in var and ")" in var:

                                inside = var[
                                    var.find("(")+1:var.find(")")
                                ]

                                db[proc]["ranks"][i] = (
                                    inside.count(",") + 1
                                )

        # INTEGER declarations
        elif "INTEGER" in line.upper() and "::" in line and proc:

            attrs = line.upper().split("::")[0]

            vars_decl = [
                v.strip().upper()
                for v in line.split("::")[1].split(",")
            ]

            current_intent = None

            if "INTENT(IN)" in attrs:
                current_intent = "IN"

            elif "INTENT(OUT)" in attrs:
                current_intent = "OUT"

            elif "INTENT(INOUT)" in attrs:
                current_intent = "INOUT"

            for i, arg in enumerate(args):

                for var in vars_decl:

                    clean_var = var.split("(")[0]

                    if arg == clean_var:

                        db[proc]["types"][i] = "INTEGER"

                        db[proc]["intent"][i] = current_intent

                        if "(" in var and ")" in var:

                            inside = var[
                                var.find("(")+1:var.find(")")
                            ]

                            db[proc]["ranks"][i] = (
                                inside.count(",") + 1
                            )

with open("signatures.db", "w") as f:
    json.dump(db, f, indent=2)

print("[INFO] Global signature database created")

print("\n=========================")
print("EXTRACTION REPORT")
print("=========================")

print(
    f"Procedures Found : {procedure_count}"
)

print(
    f"Duplicate Procedures : {duplicate_count}"
)
