import subprocess
import os

def apply_patch(repo_path,patch_file):
    patch_path = os.path.abspath(patch_file)
    command = ["git","apply",patch_path]

    result = subprocess.run(command,
                            cwd=repo_path,
                            capture_output=True,
                            text=True)
    if result.returncode == 0:
        return "Patch Applied succesfully"
    else:
        return result.stderr