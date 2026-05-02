# Prompt the user to enter the file name
$fileName = Read-Host -Prompt "Enter the file path "

# Run the cipher command and capture its output
$cipherOutput = cipher /c $fileName

# Extract the certificate thumbprint line
$thumbprintLine = $cipherOutput | Select-String -Pattern "Certificate thumbprint"

# Extract the thumbprint value using regex and remove spaces
if ($thumbprintLine -match "Certificate thumbprint:\s+([A-F0-9\s]+)") {
    $thumbprint = $matches[1] -replace "\s", ""
    # Save the thumbprint to a .txt file
    $outputFile = "CertificateThumbprint.txt"
    $thumbprint | Out-File -FilePath $outputFile -Encoding UTF8
    Write-Output "Certificate thumbprint saved to $outputFile"
} else {
    Write-Output "Certificate thumbprint not found."
}
