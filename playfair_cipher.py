
# ============================================
# PROJECT: PLAYFAIR CIPHER
# Encryption and Decryption using Python
# ============================================

import string


# STEP 1: Clean the input text
def clean_text(text):
    text = text.upper()

    # Keep only English alphabet letters
    text = ''.join(ch for ch in text if ch in string.ascii_uppercase)

    # In Playfair Cipher, I and J share one position
    text = text.replace('J', 'I')

    return text


# STEP 2: Generate the 5x5 key matrix
def generate_matrix(key):

    key = clean_text(key)

    if not key:
        raise ValueError("Encryption key must contain letters.")

    alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

    # Remove duplicate letters while preserving order
    combined = key + alphabet

    unique_letters = ""

    for char in combined:
        if char not in unique_letters:
            unique_letters += char

    # Divide letters into 5 rows and 5 columns
    matrix = []

    for i in range(0, 25, 5):
        matrix.append(list(unique_letters[i:i + 5]))

    return matrix


# STEP 3: Display the key matrix
def display_matrix(matrix):

    print("\nGenerated Playfair Key Matrix:")
    print("-------------------------------")

    for row in matrix:
        print("  ".join(row))

    print("-------------------------------")


# STEP 4: Prepare plaintext into letter pairs
def prepare_plaintext(text):

    text = clean_text(text)

    if not text:
        raise ValueError("Please enter a message containing letters.")

    pairs = []
    i = 0

    while i < len(text):

        first = text[i]

        # Select a filler different from the current letter
        filler = 'Q' if first == 'X' else 'X'

        if i + 1 >= len(text):
            # Odd number of letters: add filler
            second = filler
            i += 1

        elif text[i] == text[i + 1]:
            # Duplicate letters: insert filler
            second = filler
            i += 1

        else:
            second = text[i + 1]
            i += 2

        pairs.append(first + second)

    return ''.join(pairs)


# STEP 5: Find the position of every letter
def get_positions(matrix):

    positions = {}

    for row in range(5):
        for col in range(5):
            positions[matrix[row][col]] = (row, col)

    return positions


# STEP 6: Encrypt or decrypt letter pairs
def process_text(text, matrix, mode):

    positions = get_positions(matrix)

    result = ""

    # +1 for encryption, -1 for decryption
    direction = 1 if mode == "encrypt" else -1

    for i in range(0, len(text), 2):

        first = text[i]
        second = text[i + 1]

        row1, col1 = positions[first]
        row2, col2 = positions[second]

        # RULE 1: Both letters are in the same row
        if row1 == row2:

            new_col1 = (col1 + direction) % 5
            new_col2 = (col2 + direction) % 5

            result += matrix[row1][new_col1]
            result += matrix[row2][new_col2]

        # RULE 2: Both letters are in the same column
        elif col1 == col2:

            new_row1 = (row1 + direction) % 5
            new_row2 = (row2 + direction) % 5

            result += matrix[new_row1][col1]
            result += matrix[new_row2][col2]

        # RULE 3: Rectangle rule
        else:

            result += matrix[row1][col2]
            result += matrix[row2][col1]

    return result


# STEP 7: Encryption function
def encrypt(plaintext, matrix):

    prepared_text = prepare_plaintext(plaintext)

    ciphertext = process_text(
        prepared_text, matrix, "encrypt"
    )

    return prepared_text, ciphertext


# STEP 8: Decryption function
def decrypt(ciphertext, matrix):

    ciphertext = clean_text(ciphertext)

    if not ciphertext:
        raise ValueError("Please enter valid ciphertext.")

    if len(ciphertext) % 2 != 0:
        raise ValueError(
            "Ciphertext must contain an even number of letters."
        )

    plaintext = process_text(
        ciphertext, matrix, "decrypt"
    )

    return plaintext


# STEP 9: Main menu
def main():

    while True:

        print("\n================================")
        print("       PLAYFAIR CIPHER")
        print("================================")
        print("1. Encrypt Message")
        print("2. Decrypt Message")
        print("3. Exit")
        print("================================")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == '1':

            key = input("Enter encryption key: ")
            message = input("Enter message to encrypt: ")

            try:
                matrix = generate_matrix(key)

                display_matrix(matrix)

                prepared, encrypted = encrypt(message, matrix)

                print("\nPrepared Plaintext:", prepared)
                print("Encrypted Message :", encrypted)

            except ValueError as error:
                print("\nError:", error)

        elif choice == '2':

            key = input("Enter decryption key: ")
            ciphertext = input("Enter ciphertext: ")

            try:
                matrix = generate_matrix(key)

                display_matrix(matrix)

                decrypted = decrypt(ciphertext, matrix)

                print("\nDecrypted Message:", decrypted)
                print(
                    "\nNote: Remove padding X/Q characters "
                    "manually where appropriate."
                )

            except ValueError as error:
                print("\nError:", error)

        elif choice == '3':

            print("\nThank you for using Playfair Cipher!")
            print("Exiting program...")
            break

        else:

            print("\nInvalid choice! Please select 1, 2, or 3.")


# STEP 10: Run the application
if __name__ == "__main__":
    main()
