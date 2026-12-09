Text Encryption and Decryption Tool

1. Project Description

This project is a Python command-line application that allows users to encrypt and decrypt text messages using password-based encryption.

The application uses the Python Cryptography library to protect messages. Users can enter a message, provide a password, and save the encrypted message to a file. They can later open the encrypted file and decrypt it using the same password.

2. Features

Encrypt text messages using a password.

Decrypt previously encrypted messages.

Save encrypted messages to a user-selected file.

Read encrypted messages from an existing file.

Generate random salt values for key derivation.

Detect incorrect passwords and corrupted encrypted files.

Handle file-related errors.

Provide command-line arguments for encryption and decryption.

3. Imported Modules

Module

Purpose

argparse

Creates the command-line interface and processes arguments.

getpass

Allows users to enter passwords without displaying them.

os

Generates random salt values and handles operating-system functions.

base64

Encodes and decodes the encryption key and salt.

cryptography.fernet

Provides encryption and decryption functionality.

hashes

Provides the SHA-256 hashing algorithm.

PBKDF2HMAC

Derives a secure encryption key from the user's password.

4. Installation

Python must be installed before running the application.

Install the required dependency using:

python -m pip install -r requirements.txt

5. How to Use

Encrypt a message

Run the following command:

python main.py encrypt --message "Hello World" --output encrypted.txt

Enter an encryption password when prompted.

The encrypted message and its salt will be saved in the specified output file.

Decrypt a message

Run:

python main.py decrypt --input encrypted.txt

Enter the same password used during encryption.

The original message will be displayed if the password is correct.

View available commands

Run:

python main.py --help

6. Error Handling

The application handles errors like:

FileNotFoundError: When an input file cannot be found.

PermissionError: When the program does not have permission to access a file.

InvalidToken: When the password is incorrect or encrypted data has been modified.


7. Security

The application uses Fernet authenticated encryption and PBKDF2HMAC for password-based key derivation.

A randomly generated salt is stored with the encrypted message so that the same encryption key can be recreated during decryption.

Passwords are entered using getpass and are not stored in the encrypted output file.

 AI Assistance

I used ChatGPT as a learning and support tool while working on this project. It helped me understand Python concepts, troubleshoot errors, and improve parts of my code. I also used it for guidance when working with encryption, decryption, file handling, and command-line arguments. I reviewed the suggestions, made adjustments, and tested the program to understand how the different parts work.

8. Reflection

Working on this project helped me improve my understanding of Python and how it can be used to solve real-world problems. One of the most interesting parts was learning how to encrypt and decrypt messages using the Cryptography module. I also learned how to use functions, imported modules, command-line arguments, and file input/output to make the program work. One challenge I faced was getting the encryption and decryption functions working correctly and fixing errors related to imports and incorrect passwords. Troubleshooting these issues helped me understand my code better and become more comfortable debugging Python programs. Overall, this project gave me a better understanding of how encryption works.

