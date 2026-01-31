import sys
import subprocess

SCRIPTS = [
    'scripts/check_home.py',
    'scripts/check_banner.py',
    'scripts/check_db.py',
    'scripts/seed.py',
    'scripts/e2e_test.py',
]


def run_script(path):
    # Run in a subprocess to avoid leaking DB state into pytest process
    res = subprocess.run([sys.executable, path], capture_output=True, text=True)
    # For debugging failures, include stdout/stderr in the assertion message
    assert res.returncode == 0, f"Script {path} failed with returncode={res.returncode}\nSTDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}"


def test_scripts_run_without_error():
    for s in SCRIPTS:
        run_script(s)
