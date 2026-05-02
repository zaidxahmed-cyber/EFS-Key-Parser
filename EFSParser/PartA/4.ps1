# Prompt the user for the full path to the .pfx file
$pfxPath = Read-Host "Enter the full path to the .pfx file"

# Prompt the user for the destination path for the private key
$privateKeyPath = Read-Host "Enter the destination path for the private key file (e.g., efs_private_key.pem)"

# Run the OpenSSL command
openssl pkcs12 -in "$pfxPath" -out "$privateKeyPath" -nodes -nocerts

# Wait for the user to press Enter before exiting
Read-Host -Prompt "Press Enter to exit"