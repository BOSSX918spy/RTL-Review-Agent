import subprocess

def run_lint(code):

    with open("temp/input.sv", "w") as f:
        f.write(code)

    result = subprocess.run(
    [
          "verilator",
            "--lint-only",
            "--sv",
            "-Wall",
            "temp/input.sv"
    ],
    capture_output=True,
    text=True
)

    return result.stdout + result.stderr