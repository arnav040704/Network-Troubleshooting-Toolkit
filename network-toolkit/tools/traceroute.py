import subprocess
import platform

def traceroute(host):
    cmd = "tracert" if platform.system().lower() == "windows" else "traceroute"
    try:
        return subprocess.getoutput(f"{cmd} {host}")
    except Exception as e:
        return f"Traceroute Error: {e}"