# EFSParser — EFS Key Extraction and File Decryption

A comprehensive suite of tools, scripts, and a GUI application to extract File Encryption Keys (FEK) and Private Keys for Encrypting File System (EFS) files on Windows, enabling both live and static acquisition and decryption of EFS-encrypted files.

## Table of Contents

- [Project Overview](#project-overview)
- [Key Features](#key-features)
- [Tech Stack](#tech-stack)
- [Folder Structure](#folder-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Part A Workflow](#part-a-workflow-live-acquisition)
- [Part B Workflow](#part-b-workflow-static-acquisition)
- [GUI Application](#gui-application)
- [Important Notes](#important-notes)
- [Author](#author)

## Project Overview

EFSParser is a forensic acquisition and decryption toolkit for Windows Encrypting File System (EFS) protected files. The platform combines NTFS metadata parsing, DPAPI integration, certificate extraction, and cryptographic operations to enable authorized decryption workflows.

Capabilities:

- Extracts File Encryption Keys (FEK) from NTFS $LOGGED_UTILITY_STREAM metadata
- Decrypts FEKs using X.509 private keys and RSA cryptography
- Performs AES-CBC decryption of EFS-protected file contents
- Automates certificate and master key extraction via Mimikatz and DPAPI
- Provides both command-line and graphical interfaces for operational flexibility
- Supports both live system acquisition and static forensic image analysis

## Key Features

| Feature | Description |
|---------|-------------|
| **GUI Application** | Windows Forms EfsParser with asynchronous script execution for user-friendly workflows |
| **Part A Pipeline** | Direct decryption via NTFS metadata extraction, manual key recovery, and AES-CBC decryption |
| **Part B Pipeline** | Certificate-based decryption using Mimikatz, DPAPI, and native Windows certificate store integration |
| **NTFS Metadata Parsing** | Extracts $LOGGED_UTILITY_STREAM from MFT entries using SleuthKit (fls, istat, icat) |
| **DPAPI Integration** | Recovers master keys and decrypts private keys via DPAPI and Mimikatz automation |
| **OpenSSL Integration** | Extracts and converts cryptographic materials (.pfx → .pem, .der + .pvk → .pfx) |
| **Dual Acquisition Modes** | Supports live system acquisition and static forensic image analysis |
| **AES-CBC Decryption** | Native file decryption using recovered FEK with pycryptodome |

## Tech Stack

**Frontend**

- C# Windows Forms (EfsParser.exe)
- .NET Framework

**Backend & Scripts**

- PowerShell (NTFS metadata extraction, certificate management)
- Python 3.x (cryptographic operations, Mimikatz orchestration)
- Mimikatz (DPAPI & certificate extraction)
- OpenSSL (key conversion and extraction)
- SleuthKit (fls, istat, icat — NTFS parsing)

**Cryptography**

- pycryptodome (AES-CBC decryption)
- Windows DPAPI (key decryption)
- RSA (FEK decryption)

## Folder Structure

```
EFSParser/
├── EfsParser/
│   ├── EfsParser.sln          # Visual Studio solution
│   ├── EfsParser/
│   │   ├── EfsParser.exe      # GUI application (pre-built)
│   │   ├── Program.cs         # Windows Forms entrypoint
│   │   ├── MainForm.cs        # GUI logic
│   │   └── ...
│   └── ...
│
├── PartA/                      # Live acquisition / direct decryption pipeline
│   ├── 1.ps1                  # List encrypted files (cipher /u /n)
│   ├── 2.ps1                  # Extract $LOGGED_UTILITY_STREAM via SleuthKit
│   ├── 3.ps1                  # Extract encrypted FEK from binary stream
│   ├── 4.ps1                  # Extract private key from .pfx (OpenSSL)
│   ├── 5.ps1                  # Decrypt FEK with private key
│   ├── 6.ps1                  # Strip FEK metadata → raw AES key (hex)
│   └── 7.py                   # AES-CBC file decryption
│
├── PartB/                      # Static acquisition / certificate extraction pipeline
│   ├── script1.ps1            # Get certificate thumbprint (cipher /c)
│   ├── script2.py             # Export certificate (.der) via Mimikatz
│   ├── script3.py             # Enumerate SIDs, find DPAPI master key
│   ├── script4.py             # Decrypt private key (.pvk) using master key
│   ├── script5.py             # Convert to .pem and package as .pfx
│   ├── script6.ps1            # Import .pfx into Windows certificate store
│   ├── mimikatz.exe           # Mimikatz binary (DPAPI extraction)
│   └── ...
│
├── requirements.txt            # Python dependencies
├── README.md
└── .gitignore
```

## Prerequisites

- **Windows OS** — EFS is a Windows-exclusive filesystem feature
- **Administrator Access** — Required for certificate store access and DPAPI operations
- **Antivirus Disabled** — Must disable Windows Defender and all AV before running (Mimikatz will be flagged as malware)
- **OpenSSL** — Must be installed and accessible in system PATH
- **SleuthKit** — Requires `fls`, `istat`, `icat` binaries. Default path: `C:\Program Files (x86)\sleuthkit-4.12.1-win32\bin\` (update in PartA/2.ps1 if different)
- **Python 3.x** — Required for cryptographic operations
- **PowerShell Execution Policy** — Must be set to `Bypass` or allowed for script execution
- **Forensic Image** — Required for Part B static acquisition workflows

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/EFSParser.git
cd EFSParser
```

### 2. Install Python dependencies

```bash
pip install psutil pycryptodome
```

### 3. Verify prerequisite paths

Update the SleuthKit path in `PartA/2.ps1` if your installation differs:

```powershell
# Default path in script
$sleuthkit_path = "C:\Program Files (x86)\sleuthkit-4.12.1-win32\bin\"
```

### 4. Disable antivirus

Before running, disable Windows Defender and any third-party antivirus. Mimikatz will be flagged.

### 5. Build the GUI (optional)

Open `EfsParser/EfsParser.sln` in Visual Studio and build, or use the pre-built `EfsParser.exe`.

## GUI Application

Run `EfsParser.exe` as Administrator to access a graphical interface:

1. Launch the application
2. Select **Part A** (direct decryption) or **Part B** (certificate extraction)
3. Scripts execute asynchronously with real-time output logging
4. Results are displayed in the GUI console

## Part A Workflow (Live Acquisition / Direct Decryption)

Direct decryption by manually extracting and processing the $LOGGED_UTILITY_STREAM from NTFS MFT.

**Step 1 — List encrypted files:**

```powershell
powershell -ExecutionPolicy Bypass -File PartA/1.ps1
```

Lists all EFS-encrypted files on the system.

**Step 2 — Extract $LOGGED_UTILITY_STREAM:**

```powershell
powershell -ExecutionPolicy Bypass -File PartA/2.ps1
```

Prompts for drive letter and filename, uses SleuthKit to locate the MFT entry, and extracts the $LOGGED_UTILITY_STREAM to `loggedstream.bin`.

**Step 3 — Extract encrypted FEK:**

```powershell
powershell -ExecutionPolicy Bypass -File PartA/3.ps1
```

Parses the binary stream and extracts the encrypted File Encryption Key.

**Step 4 — Extract private key from certificate:**

```powershell
powershell -ExecutionPolicy Bypass -File PartA/4.ps1
```

Uses OpenSSL to extract the private key from a `.pfx` file into `efs_private_key.pem`.

**Step 5 — Decrypt FEK:**

```powershell
powershell -ExecutionPolicy Bypass -File PartA/5.ps1
```

Decrypts the encrypted FEK using the extracted private key.

**Step 6 — Strip FEK metadata:**

```powershell
powershell -ExecutionPolicy Bypass -File PartA/6.ps1
```

Extracts the raw AES key in hexadecimal format.

**Step 7 — Decrypt file:**

```bash
python PartA/7.py
```

Prompts for the raw FEK and encrypted file path, then decrypts using AES-CBC.

## Part B Workflow (Static Acquisition / Certificate Extraction)

Extract required certificates and private keys using Mimikatz and DPAPI, then import into Windows certificate store for native EFS decryption.

**Step 1 — Get certificate thumbprint:**

```powershell
powershell -ExecutionPolicy Bypass -File PartB/script1.ps1
```

Retrieves the certificate thumbprint of an EFS-encrypted file.

**Step 2 — Export certificate:**

```bash
python PartB/script2.py
```

Uses Mimikatz to export the user's certificate (`.der`) based on the thumbprint.

**Step 3 — Find DPAPI master key:**

```bash
python PartB/script3.py
```

Enumerates user SIDs and uses DPAPI to locate the master key required for certificate decryption.

**Step 4 — Decrypt private key:**

```bash
python PartB/script4.py
```

Decrypts the private key (`.pvk`) using the recovered master key.

**Step 5 — Convert and package certificate:**

```bash
python PartB/script5.py
```

Converts `.der` and `.pvk` to `.pem` format and packages into a `.pfx` file. Prompts for a password.

**Step 6 — Import certificate:**

```powershell
powershell -ExecutionPolicy Bypass -File PartB/script6.ps1
```

Imports the `.pfx` file into the user's personal certificate store, enabling native Windows EFS decryption.

## Important Notes

- **Antivirus**: Must be completely disabled before execution. Mimikatz is flagged as malware.
- **Administrator**: All scripts and the GUI require Administrator privileges.
- **SleuthKit Clusters**: For Part A, ensure SleuthKit exports the full clusters, not just encrypted data. The entire cluster contents are needed for proper parsing.
- **OpenSSL PATH**: Ensure OpenSSL is installed and accessible in system PATH.
- **Directory Structure**: Do not move scripts or binaries from their designated directories. Paths are relative to the project structure.
- **Certificate Passwords**: Part B prompts for a `.pfx` password during creation.

## Author

**Zaid Ahmed**

Email: zaidahmed78654@gmail.com

