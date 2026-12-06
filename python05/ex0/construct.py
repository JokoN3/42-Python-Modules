import sys
import os
import site


def is_virt() -> bool:
    return sys.prefix != sys.base_prefix


def main() -> None:
    if is_virt():
        print("\nLABORATORY STATUS: The laboratory is sealed\n")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
        print(f"Environment Path: {sys.prefix}")
        print("\nSUCCESS: You are working in an isolated environment!",
              "\nSafe to install reagents without affecting",
              "\nthe global system.")
        print(f"\nReagent installation path:\n{site.getsitepackages()[0]}")
    else:
        print("\nLABORATORY STATUS: You are working in the open\n")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected\n",
              "WARNING: You are in the global environment!\n",
              "Every reagent you install here leaks into the whole system.",
              "\n\nTo seal the laboratory, run:",
              "\npython3 -m venv lab_env",
              "\nsource lab_env/bin/activate # On Unix",
              "\nlab_env\\Scripts\\activate # On Windows",
              "\n\nThen run this program again.")


if __name__ == "__main__":
    main()
