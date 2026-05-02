# Prompt the user for the drive path
$drivePath = Read-Host "Enter the drive path (e.g., \\.\E:)"

# Prompt the user for the file name to search
$targetFile = Read-Host "Enter the filename you want to search for (e.g., enc1.txt)"

# Output file for fls results
$outputFile = "E:\fls_output.txt"
New-Item -ItemType Directory -Path "E:\fls_output" -Force

# Step 1: Run fls and capture output
Write-Host "Running fls on $drivePath to find $targetFile..."
fls "$drivePath" | Out-File -FilePath $outputFile

# Step 2: Search for the target file in fls output
Write-Host "Searching for $targetFile in fls output..."
$mftEntry = Select-String -Path $outputFile -Pattern "$targetFile" |
            ForEach-Object {
                # Extracting MFT entry number (e.g., "44" from "r/r 44-128-7: enc.txt")
                $line = $_.Line
                if ($line -match '(\d+)-') {
                    $matches[1] # Return the first matched number (MFT entry)
                }
            }

if ($mftEntry) {
    Write-Host "$targetFile found. MFT entry: $mftEntry"

    # Step 3: Run istat with the MFT entry and append the output to the fls_output.txt file
    Write-Host "Running istat on MFT entry $mftEntry..."
    try {
        $istatOutput = istat "$drivePath" $mftEntry
        $istatOutput | Out-File -FilePath $outputFile -Append
        Write-Host "istat output has been appended to $outputFile"

        # Step 4: Extract the correct attribute number from istat output for $LOGGED_UTILITY_STREAM
        $attributeMatch = $istatOutput | Select-String -Pattern 'Type: \$LOGGED_UTILITY_STREAM' |
                          ForEach-Object {
                              if ($_ -match '(\d+-\d+)') {
                                  return $matches[1]  # Attribute reference, e.g., 256-6
                              }
                          }

        if ($attributeMatch) {
            Write-Host "Attribute found: $attributeMatch"

            # Step 5: Run icat with the MFT entry and attribute reference (e.g., 44-256-6)
            $icatCommand = "icat"
            $icatArgs = "$drivePath $mftEntry-$attributeMatch"
            Write-Host "Running icat with command: $icatCommand $icatArgs"

            $icatPath = "C:\Program Files (x86)\sleuthkit-4.12.1-win32\bin\icat.exe"  # Update path if needed
            if (Test-Path $icatPath) {
                try {
                    $cmd = "`"$icatPath`" $drivePath $mftEntry-$attributeMatch"
                    Write-Host "Running icat with command: $cmd"

                    cmd.exe /c "$cmd > E:\loggedstream.bin"
                    Write-Host "icat output has been written to E:\loggedstream.bin"
                } catch {
                    Write-Error "An error occurred while running icat: $_"
                }
            } else {
                Write-Error "'icat' executable not found at the specified path: $icatPath"
            }
        } else {
            Write-Error "Could not find the \$LOGGED_UTILITY_STREAM attribute in istat output."
        }
    } catch {
        Write-Error "An error occurred while running istat or icat: $_"
    }
} else {
    Write-Error "$targetFile not found in fls output."
}

# Wait for the user to press Enter before exiting
Read-Host -Prompt "Press Enter to exit"
