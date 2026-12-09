from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.fernet import Fernet, InvalidToken
import argparse
import getpass
import os
import base64

def derive_key(password, salt):
    password_bytes = password.encode()

    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=600000,
    )

    key = base64.urlsafe_b64encode(kdf.derive(password_bytes))

    return key

def encrypt_message(message, password, output_file):
    salt = os.urandom(16)

    key = derive_key(password, salt)

    fernet = Fernet(key)

    encrypted_message = fernet.encrypt(message.encode())

    try:
        with open(output_file, "w") as file:
            file.write(base64.b64encode(salt).decode() + "\n")
            file.write(encrypted_message.decode())

        print(f"Message successfully encrypted and saved to {output_file}")

    except PermissionError:
        print("Error: You do not have permission to write to this file.")

    except OSError as error:
        print(f"File error: {error}")

def decrypt_message(input_file, password):
    try:
        with open(input_file, "r") as file:
            lines = file.readlines()

        if len(lines) != 2:
            print("Error: Invalid encrypted file format.")
            return

        salt = base64.b64decode(lines[0].strip(), validate=True)
        encrypted_message = lines[1].strip().encode()

        if len(salt) != 16 or not encrypted_message:
            print("Error: Invalid encrypted file.")
            return

        key = derive_key(password, salt)

        fernet = Fernet(key)

        decrypted_message = fernet.decrypt(encrypted_message)

        print("\nDecrypted message:")
        print(decrypted_message.decode())

    except FileNotFoundError:
        print("Error: The specified file does not exist.")

    except PermissionError:
        print("Error: You do not have permission to read this file.")

    except InvalidToken:
        print("Error: Incorrect password or corrupted encrypted message.")

    except (ValueError, UnicodeDecodeError):
        print("Error: Invalid encrypted file format.")

    except OSError as error:
        print(f"File error: {error}")

def main():
    parser = argparse.ArgumentParser(
        description="Text Encryption and Decryption Tool"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    encrypt_parser = subparsers.add_parser("encrypt")
    encrypt_parser.add_argument("--message", required=True)
    encrypt_parser.add_argument("--output", required=True)

    decrypt_parser = subparsers.add_parser("decrypt")
    decrypt_parser.add_argument("--input", required=True)

    args = parser.parse_args()

    if args.command == "encrypt":
        password = getpass.getpass("Enter encryption password: ")
        encrypt_message(args.message, password, args.output)

    elif args.command == "decrypt":
        password = getpass.getpass("Enter decryption password: ")
        decrypt_message(args.input, password)


if __name__ == "__main__":
    main()

