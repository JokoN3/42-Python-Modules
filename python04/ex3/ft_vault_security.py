def secure_archive(file_name: str, action: str,
                   content: str = "") -> tuple[bool, str]:
    try:
        if action == "r":
            with open(file_name, "r") as file:
                return (True, file.read())
        elif action == "w":
            with open(file_name, "w") as file:
                file.write(content)
                return (True, "Content successfully written to file")
        else:
            return (False, "Invalid action")
    except Exception as e:
        return (False, str(e))


def main() -> None:
    print("=== Cyber Archives Security ===\n")
    print("Using 'secure_archive' to read from a nonexistent file:")

    print(secure_archive("/not/existing/file", "r"))

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    print(secure_archive("no_perm", "r"))

    print("\nUsing 'secure_archive' to write previous content to a new file:")
    print(secure_archive("new_file", "w", "This is the content of the file"))

    print("\nUsing 'secure_archive' to read from a regular file:")
    print(secure_archive("new_file", "r"))


if __name__ == "__main__":
    main()
