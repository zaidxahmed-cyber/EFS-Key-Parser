import os
import subprocess
import ctypes

# Path to your thumbprint file
thumbprint_file = "certificatethumbprint.txt"

# Read the thumbprint from the file, removing BOM if present
with open(thumbprint_file, "r", encoding='utf-8-sig') as file:
    thumbprint = file.read().strip()

# Full command to run Mimikatz
mimikatz_command = f"crypto::system /file:\"SystemCertificates\\My\\Certificates\\{thumbprint}\" /export"

# Full command including Mimikatz executable
full_command = ["mimikatz.exe", mimikatz_command]

# Check if the script is running as administrator (Windows)
def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin() != 0
    except:
        return False

# Ensure the script is running with administrator privileges
if not is_admin():
    print("This script requires administrator privileges. Please run as administrator.")
else:
    # Run the Mimikatz command as an administrator
    subprocess.run(full_command, shell=True)