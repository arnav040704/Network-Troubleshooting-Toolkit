import subprocess
import platform

def run_ping(host):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = ["ping", param, "4", host]

    try:
        output = subprocess.check_output(command).decode()
        
        # Basic issue detection
        if "unreachable" in output.lower() or "timed out" in output.lower():
            output += "\n⚠️ Possible connectivity issue detected"

        return output
    except Exception as e:
        return f"Ping Error: {e}"