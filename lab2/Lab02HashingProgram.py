import os
import hashlib
import json

# This is the file where the hash table will be stored
HASH_TABLE_FILE = 'hash_table.json'



# This hashes a single file using SHA-256
def hash_file(filepath):
    sha256 = hashlib.sha256()
    try:
        with open(filepath, "rb") as file:
            while True:
                chunk = file.read(4096)
                if not chunk:
                    break
                sha256.update(chunk)
        return sha256.hexdigest()
    except IOError:
        print(f"Error: Could not read file {filepath}")
        return None




# This is the Traverse directory and hash all files
def traverse_directory(directory):
    hash_table = {}
    for root, _, files in os.walk(directory):
        for file in files:
            filepath = os.path.join(root, file)
            file_hash = hash_file(filepath)
            if file_hash is not None:
                hash_table[filepath] = file_hash
    return hash_table





# This generates and saves the hash table
def generate_table(directory):
    hash_table = traverse_directory(directory)
    with open(HASH_TABLE_FILE, "w") as json_file:
        json.dump(hash_table, json_file, indent=4)
    print("Hash table generated")





# This validates the current files against stored hashes 
def validate_hash(directory):
    if not os.path.exists(HASH_TABLE_FILE):
        print("Hash table not found. Generate one first.")
        return

    with open(HASH_TABLE_FILE, "r") as json_file:
        stored_hashes = json.load(json_file)

    current_hashes = traverse_directory(directory)

    for filepath, stored_hash in stored_hashes.items():
        if filepath not in current_hashes:
            print(f"{filepath} has been deleted.")
        elif stored_hash == current_hashes[filepath]:
            print(f"{filepath} hash is valid.")
        else:
            print(f"{filepath} hash is invalid.")

    for filepath in current_hashes:
        if filepath not in stored_hashes:
            print(f"{filepath} is a new file.")






# This is the main menu and program loop
def main():
    while True:
        print("\n1 - Generate new hash table")
        print("2 - Verify hashes")
        print("3 - Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "3":
            print("Exiting program.")
            break

        if choice not in {"1", "2"}:
            print("Invalid choice.")
            continue

        directory = input("Enter directory path: ").strip()

        if not os.path.isdir(directory):
            print("Invalid directory path.")
            continue

        if choice == "1":
            generate_table(directory)
        else:
            validate_hash(directory)


# This is the program entry point
if __name__ == "__main__":
    main()