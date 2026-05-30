import re
import json
import sys

with open("signatures.db") as f:
    db = json.load(f)

caller_file = sys.argv[1]

with open(caller_file) as f:
    lines = f.readlines()

variables = {}

type_errors = 0
rank_errors = 0
count_errors = 0
missing_proc_errors = 0

calls_checked = 0

# Extract caller variable declarations
for line in lines:

    line = line.strip()

    if "REAL" in line.upper() and "::" in line:

        match = re.search(
            r"REAL\((\d+)\)(.*)::\s*(.*)",
            line,
            re.IGNORECASE
        )

        if match:

            kind = f"REAL({match.group(1)})"

            vars_decl = [
                v.strip().upper()
                for v in match.group(3).split(",")
            ]

            for var in vars_decl:

                clean_var = var.split("(")[0]

                rank = 0

                if "(" in var and ")" in var:

                    inside = var[
                        var.find("(")+1:var.find(")")
                    ]

                    rank = inside.count(",") + 1

                variables[clean_var] = {
                    "type": kind,
                    "rank": rank
                }

    elif "INTEGER" in line.upper() and "::" in line:

        vars_decl = [
            v.strip().upper()
            for v in line.split("::")[1].split(",")
        ]

        for var in vars_decl:

            clean_var = var.split("(")[0]

            rank = 0

            if "(" in var and ")" in var:

                inside = var[
                    var.find("(")+1:var.find(")")
                ]

                rank = inside.count(",") + 1

            variables[clean_var] = {
                "type": "INTEGER",
                "rank": rank
            }

# Detect CALL statements
for line in lines:

    line = line.strip()

    if line.upper().startswith("CALL"):

        match = re.search(
            r"CALL\s+(\w+)\((.*?)\)",
            line,
            re.IGNORECASE
        )

        if match:

            proc = match.group(1).upper()

            calls_checked += 1

            actual_args = [
                a.strip().upper()
                for a in match.group(2).split(",")
                if a.strip()
            ]

            print(f"[INFO] Checking procedure: {proc}")

            if proc not in db:

                missing_proc_errors += 1

                print("[ERROR] Procedure not found")

                print(
                    "[SUGGESTION] Add procedure definition or fix procedure name."
                )

                continue

            sig = db[proc]

            expected_args = sig["args"]

            if len(actual_args) != len(expected_args):

                count_errors += 1

                print(
                    f"[ERROR] Argument count mismatch:"
                    f" expected {len(expected_args)},"
                    f" got {len(actual_args)}"
                )

                print(
                    "[SUGGESTION] Verify number of arguments passed."
                )

                continue

            for i, arg in enumerate(actual_args):

                if arg not in variables:

                    print(
                        f"[ERROR] Unknown variable {arg}"
                    )

                    continue

                actual_type = variables[arg]["type"]

                expected_type = sig["types"][i]

                if actual_type != expected_type:

                    type_errors += 1

                    print(
                        f"[ERROR] Type mismatch:"
                        f" expected {expected_type},"
                        f" got {actual_type}"
                    )

                    print(
                        "[SUGGESTION] Use matching datatypes in caller and callee."
                    )

                actual_rank = variables[arg]["rank"]


                expected_rank = sig["ranks"][i]

                if actual_rank != expected_rank:

                    rank_errors += 1

                    print(
                        f"[ERROR] Rank mismatch:"
                        f" expected rank {expected_rank},"
                        f" got rank {actual_rank}"
                    )

                    print(
                        "[SUGGESTION] Verify scalar/array dimensions."
                    )

                expected_intent = sig["intent"][i]

                if expected_intent:

                    print(
                        f"[INFO] Expected INTENT({expected_intent})"
                    )

print("\n=========================")
print("VALIDATION REPORT")
print("=========================")

print(
    f"Calls Checked : {calls_checked}"
)

print(
    f"Type Errors : {type_errors}"
)

print(
    f"Rank Errors : {rank_errors}"
)

print(
    f"Argument Count Errors : {count_errors}"
)

print(
    f"Missing Procedures : {missing_proc_errors}"
)

print("[INFO] Validation completed")
