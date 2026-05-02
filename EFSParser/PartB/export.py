import os
import shutil
import subprocess
from pathlib import Path
import stat
import psutil

# Define the folders you want to extract
folders_to_extract = ['Crypto', 'SystemCertificates', 'Protect']

def extract_forensic_image(image_path, extracted_folder_path):
    """
    Extracts the contents of a forensic image using 7z or other compatible tools.
    Supports .001, .dd, and similar raw image formats.
    """
    print("Starting extraction...")
    command = f'7z x "{image_path}" -o"{extracted_folder_path}"'
    result = subprocess.run(command, shell=True, capture_output=True, text=True)

    if result.returncode != 0:
        print(f"Error extracting the image: {result.stderr}")
        return False
    print("Image extracted successfully.")
    return True

def search_and_copy_folders(base_path, folders_to_extract, output_directory):
    """
    Searches and copies the specified folders from the extracted data.
    """
    for folder_name in folders_to_extract:
        folder_found = False
        for root, dirs, files in os.walk(base_path):
            if folder_name in dirs:
                folder_found = True
                source_folder = os.path.join(root, folder_name)
                destination = os.path.join(output_directory, folder_name)
                
                # Custom logic to handle existing directories
                if os.path.exists(destination):
                    print(f"Directory {destination} already exists, merging...")
                else:
                    print(f"Creating directory {destination}...")

                # Copy the directory and its contents
                shutil.copytree(source_folder, destination)
                print(f"Copied: {folder_name} from {source_folder}")
                break
        
        if not folder_found:
            print(f"Folder {folder_name} not found in the image.")

def release_file_locks(folder_path):
    """
    Releases file locks in the folder to avoid PermissionError during cleanup.
    """
    for proc in psutil.process_iter(['pid', 'name', 'open_files']):
        try:
            if proc.info['open_files']:
                for open_file in proc.info['open_files']:
                    if folder_path in open_file.path:
                        print(f"Releasing lock from process {proc.info['name']} (PID: {proc.info['pid']})")
                        proc.terminate()
                        proc.wait()
        except (psutil.AccessDenied, psutil.NoSuchProcess):
            pass

def force_remove_readonly(func, path, excinfo):
    """
    Clears the readonly attribute and retries deletion.
    """
    os.chmod(path, stat.S_IWRITE)
    func(path)

def cleanup_folder(folder_path):
    """
    Safely removes the folder, releasing locks and clearing readonly attributes.
    """
    release_file_locks(folder_path)
    shutil.rmtree(folder_path, onerror=force_remove_readonly)

def main():
    """
    Main function to handle user input and process the forensic image.
    """
    # Get user input for the forensic image path
    image_path = input("Enter the path to the forensic image (e.g., .001, .dd): ").strip()
    destination_path = input("Enter the destination folder path: ").strip()

    # Validate paths
    if not os.path.exists(image_path):
        print("The forensic image path does not exist. Please check the path.")
        return
    
    if not os.path.isdir(destination_path):
        print("The destination folder path does not exist. Please check the path.")
        return

    # Create a temporary folder to extract the image
    extracted_folder_path = os.path.join(destination_path, "ExtractedImage")
    os.makedirs(extracted_folder_path, exist_ok=True)

    try:
        # Extract the forensic image
        if extract_forensic_image(image_path, extracted_folder_path):
            # Search and copy the specified folders
            search_and_copy_folders(extracted_folder_path, folders_to_extract, destination_path)
        else:
            print("Failed to extract the forensic image.")
    finally:
        # Comment out cleanup to avoid errors
        # if os.path.exists(extracted_folder_path):
        #     cleanup_folder(extracted_folder_path)
        print("Temporary files not cleaned up to avoid errors.")

if __name__ == "__main__":
    main()