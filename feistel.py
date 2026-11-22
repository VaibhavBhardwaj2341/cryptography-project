
# ==================================================
# PROJECT 2: CUSTOMIZABLE FEISTEL CIPHER
# XOR Based Encryption and Decryption
# ==================================================

import hashlib


# STEP 1: Generate round keys
def generate_round_keys(master_key, rounds, half_bits):

    if not master_key.strip():
        raise ValueError("Encryption key cannot be empty.")

    round_keys = []

    # Number of bytes required for one half
    half_bytes = half_bits // 8

    for round_number in range(rounds):

        # Create a different key for every round
        key_data = (
            master_key.encode("utf-8")
            + round_number.to_bytes(4, "big")
        )

        digest = hashlib.sha256(key_data).digest()

        # Convert hash bytes into an integer
        round_key = int.from_bytes(
            digest[:half_bytes], "big"
        )

        # Keep only the required number of bits
        round_key = round_key & ((1 << half_bits) - 1)

        round_keys.append(round_key)

    return round_keys


# STEP 2: Round function F(R, K) = R XOR K
def round_function(right, round_key):

    return right ^ round_key


# STEP 3: Process one block
def process_block(block, block_size, round_keys, mode):

    half_bits = block_size // 2

    mask = (1 << half_bits) - 1

    # Divide block into left and right halves
    left = block >> half_bits
    right = block & mask

    if mode == "encrypt":

        # Apply round keys in forward order
        keys = round_keys

    else:

        # Apply round keys in reverse order
        keys = reversed(round_keys)

    # Perform Feistel rounds
    for key in keys:

        if mode == "encrypt":

            # Encryption equations
            new_left = right

            new_right = (
                left ^ round_function(right, key)
            )

        else:

            # Reverse Feistel equations
            new_left = (
                right ^ round_function(left, key)
            )

            new_right = left

        left = new_left
        right = new_right

    # Combine both halves into one block
    encrypted_block = (left << half_bits) | right

    return encrypted_block


# STEP 4: Add padding to plaintext
def add_padding(data, block_bytes):

    padding_length = block_bytes - (
        len(data) % block_bytes
    )

    padding = bytes([padding_length]) * padding_length

    return data + padding


# STEP 5: Remove padding after decryption
def remove_padding(data, block_bytes):

    if not data:
        raise ValueError("Decrypted data is empty.")

    padding_length = data[-1]

    if padding_length < 1 or padding_length > block_bytes:
        raise ValueError("Invalid padding detected.")

    if data[-padding_length:] != bytes([padding_length]) * padding_length:
        raise ValueError("Invalid padding detected.")

    return data[:-padding_length]


# STEP 6: Encrypt plaintext
def encrypt(plaintext, master_key, block_size, rounds):

    block_bytes = block_size // 8
    half_bits = block_size // 2

    # Convert text into bytes
    data = plaintext.encode("utf-8")

    # Add padding so data fits complete blocks
    data = add_padding(data, block_bytes)

    # Generate round keys
    round_keys = generate_round_keys(
        master_key, rounds, half_bits
    )

    ciphertext = bytearray()

    # Process each block separately
    for i in range(0, len(data), block_bytes):

        block_data = data[i:i + block_bytes]

        block = int.from_bytes(block_data, "big")

        encrypted_block = process_block(
            block, block_size, round_keys, "encrypt"
        )

        encrypted_bytes = encrypted_block.to_bytes(
            block_bytes, "big"
        )

        ciphertext.extend(encrypted_bytes)

    return ciphertext.hex().upper()


# STEP 7: Decrypt ciphertext
def decrypt(ciphertext, master_key, block_size, rounds):

    block_bytes = block_size // 8
    half_bits = block_size // 2

    try:
        data = bytes.fromhex(ciphertext)
    except ValueError:
        raise ValueError("Ciphertext must be valid hexadecimal.")

    if not data:
        raise ValueError("Ciphertext cannot be empty.")

    if len(data) % block_bytes != 0:
        raise ValueError("Invalid ciphertext block length.")

    # Generate the same round keys
    round_keys = generate_round_keys(
        master_key, rounds, half_bits
    )

    plaintext = bytearray()

    # Process every encrypted block
    for i in range(0, len(data), block_bytes):

        block_data = data[i:i + block_bytes]

        block = int.from_bytes(block_data, "big")

        decrypted_block = process_block(
            block, block_size, round_keys, "decrypt"
        )

        decrypted_bytes = decrypted_block.to_bytes(
            block_bytes, "big"
        )

        plaintext.extend(decrypted_bytes)

    # Remove padding
    plaintext = remove_padding(plaintext, block_bytes)

    try:
        return plaintext.decode("utf-8")
    except UnicodeDecodeError:
        raise ValueError(
            "Decryption failed. Check the key and settings."
        )


# STEP 8: Validate user configuration
def get_configuration():

    block_size = int(input("Enter block size in bits: "))

    rounds = int(input("Enter number of rounds: "))

    if block_size < 16 or block_size % 16 != 0:
        raise ValueError(
            "Block size must be a positive multiple of 16 "
            "and at least 16 bits."
        )

    if rounds < 1:
        raise ValueError("Number of rounds must be at least 1.")

    return block_size, rounds


# STEP 9: Main menu
def main():

    while True:

        print("\n======================================")
        print("       CUSTOMIZABLE FEISTEL CIPHER")
        print("======================================")
        print("1. Encrypt Message")
        print("2. Decrypt Message")
        print("3. Exit")
        print("======================================")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == "1":

            try:

                key = input("Enter secret key: ")

                block_size, rounds = get_configuration()

                message = input("Enter plaintext: ")

                encrypted = encrypt(
                    message, key, block_size, rounds
                )

                print("\n========== ENCRYPTION RESULT ==========")
                print("Block Size      :", block_size, "bits")
                print("Number of Rounds:", rounds)
                print("Round Function  : F(R,K) = R XOR K")
                print("Ciphertext      :", encrypted)

            except ValueError as error:

                print("\nError:", error)

        elif choice == "2":

            try:

                key = input("Enter secret key: ")

                block_size, rounds = get_configuration()

                ciphertext = input("Enter ciphertext (HEX): ")

                decrypted = decrypt(
                    ciphertext, key, block_size, rounds
                )

                print("\n========== DECRYPTION RESULT ==========")
                print("Block Size      :", block_size, "bits")
                print("Number of Rounds:", rounds)
                print("Decrypted Text  :", decrypted)

            except ValueError as error:

                print("\nError:", error)

        elif choice == "3":

            print("\nThank you for using Feistel Cipher!")
            print("Exiting program...")
            break

        else:

            print("\nInvalid choice! Select 1, 2 or 3.")


# STEP 10: Execute program
if __name__ == "__main__":
    main()
