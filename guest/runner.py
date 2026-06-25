import json
import subprocess
import tempfile
from pathlib import Path
from typing import Any


def execute_user_code(source: str, timeout: int = 5) -> dict[str, Any]:
    with tempfile.TemporaryDirectory() as workdir:
        script_path = Path(workdir) / "function.py"
        script_path.write_text(source)

        process = subprocess.Popen(
            ["python3", str(script_path)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        try:
            stdout, stderr = process.communicate(timeout=timeout)
            return {"stdout": stdout, "stderr": stderr, "returncode": process.returncode}
        except subprocess.TimeoutExpired:
            process.kill()
            return {"stdout": "", "stderr": "timeout expired", "returncode": -1}
