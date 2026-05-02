# Prompt the user for the .bin file path and destination .txt file path
$binFilePath = Read-Host "Enter the path to the .bin file"
$txtFilePath = Read-Host "Enter the destination path for the .txt file"

# Check if the .bin file exists
if (-Not (Test-Path $binFilePath)) {
    Write-Host "The specified .bin file does not exist."
    exit
}

# Read the .bin file into a byte array, skipping the first 16 bytes
$binContent = [System.IO.File]::ReadAllBytes($binFilePath)
$binContent = $binContent[16..($binContent.Length - 1)]

# Convert the bytes to a hexadecimal string with no spaces
$hexString = -join ($binContent | ForEach-Object { $_.ToString("X2") })

# Write the hexadecimal string to the .txt file
Set-Content -Path $txtFilePath -Value $hexString

Write-Host "The remaining bytes have been written to $txtFilePath"


# Wait for the user to press Enter before exiting
Read-Host -Prompt "Press Enter to exit"