# Prompt the user to enter the input and output file paths
$inputFilePath = Read-Host "Enter the full path to the input file (e.g., E:\loggedstream.bin)"
$outputFilePath = Read-Host "Enter the full path to the output file (e.g., E:\extracted_bytes_little_endian.bin)"

# Byte range to extract (starting offset and size)
$startOffset = 0x01A6  # Starting byte offset (422 in decimal)
$byteCount = 256       # Number of bytes to extract

# Read the input file
if (Test-Path $inputFilePath) {
    Write-Host "Reading $inputFilePath..."
    $data = Get-Content -Path $inputFilePath -Encoding Byte

    # Ensure the file contains enough data
    if ($data.Length -ge ($startOffset + $byteCount)) {
        # Extract the specified range of bytes
        Write-Host "Extracting $byteCount bytes starting from offset $startOffset..."
        $extractedBytes = $data[$startOffset..($startOffset + $byteCount - 1)]

        # Reverse the 256 bytes without reversing the 2-byte groups
        $reversedBytes = @()
        for ($i = $extractedBytes.Length - 1; $i -ge 0; $i--) {
            # Reverse each byte individually but keep them in order
            $reversedBytes += $extractedBytes[$i]
        }

        # Write the reversed bytes to the output file
        Write-Host "Writing reversed bytes to $outputFilePath..."
        [System.IO.File]::WriteAllBytes($outputFilePath, [byte[]]$reversedBytes)
        Write-Host "Extraction complete. Output saved to $outputFilePath"
    } else {
        Write-Error "Input file is too small to extract the specified range."
    }
} else {
    Write-Error "Input file not found: $inputFilePath"
}

# Wait for the user to press Enter before exiting
Read-Host -Prompt "Press Enter to exit"