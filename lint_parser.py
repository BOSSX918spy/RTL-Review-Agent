from rule_database import RULE_DB

def parse_lint(output):

    findings = []

    for line in output.splitlines():

        line = line.strip()

        if not line:
            continue

        # Syntax errors
        if "%Error:" in line:

            findings.append({
                "type": "error",
                "rule": "SYNTAX",
                "raw": line
            })

        # Named errors
        elif "%Error-" in line:

            rule = line.split("%Error-")[1]
            rule = rule.split(":")[0]

            findings.append({
                "type": "error",
                "rule": rule,
                "raw": line,
                **RULE_DB.get(rule, {})
            })

        # Warnings
        elif "%Warning-" in line:

            rule = line.split("%Warning-")[1]
            rule = rule.split(":")[0]

            findings.append({
                "type": "warning",
                "rule": rule,
                "raw": line,
                **RULE_DB.get(rule, {})
            })

    return findings