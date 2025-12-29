#!/usr/bin/env python3
import sys
import subprocess

if __name__ == "__main__":
    result = subprocess.run(
        ["pytest", "tests/", "-v", "--cov=shared", "--cov=api_service", "--cov=worker_service"],
        env={"PYTHONPATH": "."}
    )
    sys.exit(result.returncode)
