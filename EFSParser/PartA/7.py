import struct
from Crypto.Cipher import AES
from binascii import hexlify, unhexlify

# Function to get the Initialization Vector (IV) used by EFS for AES encrypted files. 
def get_iv_for_block(inp_block_num):
    block_offset = efs_block_size * (inp_block_num - 1)

    # NTFS EFS uses a hard-coded IV. 
    iv_part1 = 0x5816657be9161312 + int(block_offset)
    iv_part2 = 0x1989adbe44918961 + int(block_offset)

    # To swap endianness in Python it's easy to use the struct module. 
    le_iv_part1 = hex(struct.unpack('>Q', struct.pack("<Q", iv_part1))[0])
    le_iv_part2 = hex(struct.unpack('>Q', struct.pack("<Q", iv_part2))[0])

    s = (le_iv_part1 + le_iv_part2).replace('0x', '').replace('L', '')
    return s

# Ask the user to input the paths for the encrypted file and the FEK (key file)
filename = input("Enter the path to the encrypted file (e.g., 'DATA3.bin'): ")
fek_file = input("Enter the path to the FEK file (e.g., 'fek.txt'): ")

# EFS performs encryption in 512 byte blocks at a time. 
efs_block_size = 512

# Setting the output encoding to utf-8.
output_encoding = 'utf-8'

# Read the AES key from the FEK file
try:
    with open(fek_file, 'r') as key_file:
        aes_key_str = key_file.read().strip()  # Read and remove any extra whitespace/newlines
except FileNotFoundError:
    print(f"Error: The file {fek_file} was not found.")
    exit(1)

# Convert the hex key string to a byte stream
aes_key_bytes = unhexlify(aes_key_str)

# Variable to keep track of the number of EFS blocks read.
block_counter = 1

# String to hold the output of the decryption encoded as per the output_encoding specified.
decryption_output = ''

# Open the encrypted file for processing.
try:
    with open(filename, 'rb') as f:
        print(f'\nFile: {filename}\n\n-----------------------------------\nPrinting decryption status...\n-----------------------------------')
        
        # Infinite while loop that breaks when there are no more bytes to read from the input file
        while True:
            cipher_text = f.read(efs_block_size)

            if not cipher_text:
                break

            # AES Decryption logic.
            iv = unhexlify(get_iv_for_block(block_counter))

            # Initialize the AES cipher
            cipher = AES.new(aes_key_bytes, AES.MODE_CBC, iv)

            # Decrypt the encrypted text using the AES cipher
            plain_text = cipher.decrypt(cipher_text)
            try:
                print(f"Decryption successful for block {block_counter}.")
                decryption_output += plain_text.decode(output_encoding)
            except ValueError:
                print("Key incorrect or message corrupted")

            # Increment block_counter to keep track of the number of blocks processed
            block_counter += 1

except FileNotFoundError:
    print(f"Error: The file {filename} was not found.")
    exit(1)

print('\n------------------------------\nResult of the decryption is:\n------------------------------')
print(decryption_output)
