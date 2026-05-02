# EFS Key Extraction and File Decryption (EFSParser)

This repository contains a suite of tools, scripts, and a GUI application to extract File Encryption Keys (FEK) and Private Keys for Encrypting File System (EFS) files on Windows, allowing for both live and static acquisition and decryption of EFS-encrypted files.

> **Note**: *EFSParser.zip Password:* `efs12345678`
> **Important**: Disable any antivirus before extracting and running the files, as `mimikatz` is used for DPAPI and certificate extraction.

## Project Structure

The project is divided into a C# graphical interface and two main operational pipelines (Part A and Part B).

- **EfsParser (GUI)**: A Windows Forms application that serves as a frontend to run the scripts asynchronously.
- **Part A**: Scripts designed to parse NTFS metadata, extract the File Encryption Key (FEK), decrypt it with a given private key, and ultimately decrypt the EFS encrypted file using AES-CBC.
- **Part B**: Scripts leveraging `mimikatz` and `DPAPI` to export user certificates, master keys, and private keys from the Windows certificate store to create a `.pfx` certificate that can be re-imported.

## Prerequisites

Before running the tools, ensure your environment meets the following requirements:
1. **Antivirus / Windows Defender**: Must be disabled before running. Key extraction uses `mimikatz`, which will be flagged.
2. **OpenSSL**: Must be installed and accessible in the system `PATH`.
3. **SleuthKit**: Requires `fls`, `istat`, and `icat`. (Ensure `C:\Program Files (x86)\sleuthkit-4.12.1-win32\bin\` exists or update the path in `PartA/2.ps1`). *For Part A, you must export the clusters assigned to the encrypted file because SleuthKit only exports the encrypted data, but the entire clusters are needed.*
4. **PowerShell**: Script execution policies must be set to `Bypass` or allowed to run.
5. **Mimikatz**: Already provided in the repository (`PartB\mimikatz.exe`). Try not to change the directories of the files.
6. **Python 3.x**: Required for the `.py` scripts.
   - Dependencies: `psutil`, `pycryptodome` (`pip install psutil pycryptodome`)
7. **Forensic Image**: Needed if you are performing a Static Acquisition.

## How to Run

1. **Disable Antivirus**: Ensure Windows Defender or any other AV is completely turned off.
2. **Run EFSParser GUI**:
   - Open `EFSParser/EfsParser/EfsParser.sln` in Visual Studio and build the project, or run the pre-built executable.
   - Run `EfsParser.exe` as Administrator.
   - Click the button corresponding to your desired workflow (**Part A** or **Part B**).

### Part A Workflow (Live Acquisition / Direct Decryption)
This workflow decrypts an EFS file by manually extracting the `$LOGGED_UTILITY_STREAM` from the NTFS MFT.
1. **1.ps1**: Lists encrypted files using `cipher /u /n`.
2. **2.ps1**: Asks for a drive and filename, uses `fls` and `istat` to find the MFT entry, and uses `icat` to extract the `$LOGGED_UTILITY_STREAM` to `loggedstream.bin`.
3. **3.ps1**: Extracts the encrypted File Encryption Key (FEK) from the extracted binary stream and reverses its bytes.
4. **4.ps1**: Uses OpenSSL to extract the private key from a `.pfx` file into `efs_private_key.pem`.
5. **5.ps1**: Decrypts the encrypted FEK using the private key.
6. **6.ps1**: Strips the metadata from the decrypted FEK, leaving the raw AES key in hex format.
7. **7.py**: Prompts for the raw FEK and the encrypted file, and uses AES-CBC to decrypt the file's contents.

### Part B Workflow (Static Acquisition / Certificate Extraction)
This workflow extracts the required certificate and private keys using Mimikatz and DPAPI.
1. **script1.ps1**: Gets the certificate thumbprint of the encrypted file using `cipher /c`.
2. **script2.py**: Uses Mimikatz to export the user's certificate (`.der`) based on the thumbprint.
3. **script3.py**: Enumerates user SIDs and uses `dpapi::capi` to find the master key required for the certificate.
4. **script4.py**: Once the master key is obtained, decrypts the private key (`.pvk`).
5. **script5.py**: Converts the `.der` and `.pvk` files to `.pem` and packages them into a `cert.pfx` file (prompts for a password).
6. **script6.ps1**: Imports the newly created `cert.pfx` file into the user's personal certificate store, enabling native EFS decryption by Windows.

---
**Disclaimer**: This tool is strictly for educational and forensic purposes. Do not use this tool on systems or files you do not own or have explicit permission to audit.
