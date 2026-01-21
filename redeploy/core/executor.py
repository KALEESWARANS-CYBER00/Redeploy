import subprocess
import sys
import os
import platform

def detect_shell():
    if platform.system() == "Windows":
        return "powershell.exe" if os.path.exists("C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe") else "cmd.exe"
    return "/bin/bash" if os.path.exists("/bin/bash") else "/bin/sh"

def run(cmd, cwd=None, env=None):
    if not cmd:
        return 0

    shell = detect_shell()
    
    if platform.system() == "Windows":
        if shell == "powershell.exe":
            full_cmd = [shell, "-Command", cmd]
        else:
            full_cmd = [shell, "/c", cmd]
    else:
        full_cmd = [shell, "-c", cmd]

    try:
        process = subprocess.Popen(
            full_cmd,
            cwd=cwd,
            env={**os.environ, **(env or {})},
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            bufsize=1,
            universal_newlines=True
        )

        for line in process.stdout:
            print(line, end='', flush=True)

        process.wait()
        return process.returncode
    except Exception as e:
        print(f"Error executing command: {e}")
        return 1

def run_safe(cmd, confirm=False, cwd=None):
    if confirm:
        ans = input(f"Execute: {cmd}? [y/N]: ").lower()
        if ans != 'y':
            print("Aborted.")
            return 0
    return run(cmd, cwd=cwd)
