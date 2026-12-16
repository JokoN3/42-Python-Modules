import importlib

REAGENTS: list[tuple[str, str]] = [
    ("pandas", "Data manipulation"),
    ("numpy", "Numerical computation")
]

def load_reagent(name: str) -> str | None:
    try:
        module = importlib.import_module(name)
    except ImportError:
        return None
    version: object = getattr(module, "__version__", "unknown")
    # double check
    
    
    return str(version) 


def show_help() -> None:
    print("\nTo install with pip:")
    print("  pip install -r ex0/requirements.txt")
    print("To install with Poetry:")
    print("  cd ex0 && poetry install")
    print("  poetry -C ex0 run python ex0/loading.py")




def pip_vs_poetry_diff() -> None:
    print("\npip vs Poetry:\n"
          "  requirements.txt declares what to install;"
          " pip resolves it at install time.")
    print("  pyproject.toml declares the "
          "  same constraints, and Poetry pins the resolved")
    print("  versions in poetry.lock so every install is identical.")
    


def main() -> None:
    print("REAGENT STATUS: Loading reagents..."
          "\n\nChecking dependencies")

    missing: list[str] = []
    for name, description in REAGENTS:
        version: str | None = load_reagent(name)
        if version is None:
            print(f"[KO] {name} - '{description}' missing")
            missing.append(name)
        else:
            print(f"[OK] {name} ({version}) - {description}")
    if missing:
        show_help()
    else:
        pip_vs_poetry_diff()
        print("\nAll reagents present and accounted for.")



if __name__ == "__main__":
    main()
