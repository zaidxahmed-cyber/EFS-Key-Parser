import os
import subprocess

# Function to get the certificate and private key files from the current directory
def get_certificate_and_key():
    # List all files in the current directory
    current_dir = os.getcwd()
    files = os.listdir(current_dir)

    # Look for the certificate thumbprint file (it should end with '.der')
    cert_thumbprint_files = [f for f in files if f.endswith('.der')]
    if not cert_thumbprint_files:
        print("No certificate thumbprint file (.der) found.")
        return None, None
    cert_thumbprint_file = cert_thumbprint_files[0]

    # Look for the private key file (it should end with '.pvk')
    private_key_files = [f for f in files if f.endswith('.pvk')]
    if not private_key_files:
        print("No private key file (.pvk) found.")
        return None, None
    private_key_file = private_key_files[0]

    return cert_thumbprint_file, private_key_file

# Run OpenSSL commands
def run_openssl_commands(cert_thumbprint_file, private_key_file, password):
    # OpenSSL command to convert DER to PEM (certificate)
    cert_output = "public.pem"
    cert_command = [
        "openssl.exe", "x509", "-inform", "DER", "-outform", "PEM", "-in", cert_thumbprint_file, "-out", cert_output
    ]

    # OpenSSL command to convert PVK to PEM (private key)
    private_key_output = "private.pem"
    private_key_command = [
        "openssl.exe", "rsa", "-inform", "PVK", "-outform", "PEM", "-in", private_key_file, "-out", private_key_output
    ]

    # OpenSSL command to create a .pfx file
    pfx_output = "cert.pfx"
    pfx_command = [
        "openssl.exe", "pkcs12", "-in", cert_output, "-inkey", private_key_output,
        f"-password", f"pass:{password}", "-keyex",
        "-CSP", "Microsoft Enhanced Cryptographic Provider v1.0", "-export", "-out", pfx_output
    ]

    # Execute the commands
    print(f"Running command: {' '.join(cert_command)}")
    subprocess.run(cert_command)

    print(f"Running command: {' '.join(private_key_command)}")
    subprocess.run(private_key_command)

    print(f"Running command: {' '.join(pfx_command)}")
    subprocess.run(pfx_command)

# Main function to orchestrate the process
def main():
    cert_thumbprint_file, private_key_file = get_certificate_and_key()

    if cert_thumbprint_file and private_key_file:
        print(f"Found certificate file: {cert_thumbprint_file}")
        print(f"Found private key file: {private_key_file}")

        # Ask the user for the password for the .pfx file
        password = input("Please enter the password for the .pfx file: ")

        # Run OpenSSL commands with the retrieved certificate, private key, and password
        run_openssl_commands(cert_thumbprint_file, private_key_file, password)
    else:
        print("Required files not found. Ensure the certificate .der and private key .pvk files are in the same directory as this script.")

if __name__ == "__main__":
    main()
