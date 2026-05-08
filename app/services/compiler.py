import subprocess
import tempfile


def run_code(code):

    with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as f:

        f.write(code.encode())
        file_name = f.name

    result = subprocess.run(
        ["python", file_name],
        capture_output=True,
        text=True
    )

    return result.stdout