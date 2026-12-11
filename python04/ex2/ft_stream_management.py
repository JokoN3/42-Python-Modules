import sys
from typing import IO


def transform_data(content: str) -> str:
    lines: list[str] = content.splitlines()
    transformed: list[str] = []
    for line in lines:
        transformed.append(f"{line}#\n")
    return "".join(transformed)


def get_name(content: str) -> None:
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    new_file_name: str = sys.stdin.readline()
    new_file: IO[str] | None = None
    if new_file_name == "":
        print("\nNot saving data.")
        return
    new_file_name = new_file_name.rstrip("\r\n")
    if new_file_name == "":
        print("Not saving data.")
        return
    else:
        try:
            print(f"Saving data to '{new_file_name}'")
            new_file = open(new_file_name, "w")
            new_file.write(content)
            print(f"Data saved in file '{new_file_name}'.")
        except Exception as e:
            print("[STDERR] Error opening "
                  f"file {new_file_name}: {e}", file=sys.stderr)
        finally:
            if new_file is not None:
                new_file.close()


def archive_creation(file_name: str) -> None:
    file: IO[str] | None = None
    try:
        file = open(file_name, "r")
        content: str = file.read()
        print("---\n")
        print(content)
        print("\n---")
    except FileNotFoundError as e:
        print("[STDERR] Error opening "
              f"file '{file_name}': {e}", file=sys.stderr)
        return
    except PermissionError as e:
        print("[STDERR] Error opening"
              f" file '{file_name}': {e}", file=sys.stderr)
        return
    except Exception as e:
        print(f"[STDERR] Error: {e}", file=sys.stderr)
        return
    finally:
        if file is not None:
            file.close()
            print(f"File '{file_name}' closed.")

    print("\nTransform data:")
    transformed: str = transform_data(content)
    print("---\n")
    print(transformed)
    print("\n---")
    get_name(transformed)


def main() -> None:
    if len(sys.argv) == 1 or len(sys.argv) > 2:
        print("Usage: ft_stream_management.py <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{sys.argv[1]}'")
    archive_creation(sys.argv[1])


if __name__ == "__main__":
    main()
