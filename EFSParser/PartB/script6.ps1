# Ask the user to input the password for the .pfx file
$password = Read-Host -Prompt "Please enter the password for the .pfx file" -AsSecureString

# Convert the SecureString password to plain text for the certutil command
$plainPassword = [System.Net.NetworkCredential]::new('', $password).Password

# Path to the cert.pfx file (no need for full path as it's in the same directory as the script)
$pfxPath = ".\cert.pfx"

# Run the certutil command to import the .pfx file with the comma between NoChain and NoRoot
$command = "certutil -user -p $plainPassword -importpfx $pfxPath NoChain,NoRoot"
Write-Host "Running command: $command"

# Execute the certutil command
Invoke-Expression $command
