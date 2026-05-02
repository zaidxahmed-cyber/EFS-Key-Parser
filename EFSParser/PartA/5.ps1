# Prompt the user for the private key file path
$privateKeyPath = Read-Host "Enter the full path to the private key file (e.g., efs_privateKey.pem)"

# Prompt the user for the encrypted FEK file path
$encryptedFekPath = Read-Host "Enter the full path to the encrypted FEK file (e.g., reversed.bin)"

# Prompt the user for the destination path for the decrypted FEK file
$decryptedFekPath = Read-Host "Enter the destination path for the decrypted FEK file (e.g., fek_decrypted)"

# Run the OpenSSL command
openssl pkeyutl -decrypt -inkey "$privateKeyPath" -in "$encryptedFekPath" -out "$decryptedFekPath"

# Wait for the user to press Enter before exiting
Read-Host -Prompt "Press Enter to exit"
