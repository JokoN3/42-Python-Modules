import os
from dotenv import load_dotenv

CONFIG_KEYS: tuple[str, ...] = (
    "MATRIX_MODE",
    "DATABASE_URL",
    "API_KEY",
    "LOG_LEVEL",
    "ZION_ENDPOINT"
)


def get_dir() -> str:
    return os.path.dirname(os.path.abspath(__file__))


def load_config(base_dir: str) -> tuple[dict[str, str], list[str]]:
    env_path: str = os.path.join(base_dir, ".env")
    load_dotenv(dotenv_path=env_path, override=False)

    missing: list[str] = [
        key for key in CONFIG_KEYS if not os.getenv(key)
    ]

    base_mode: str = (os.getenv("MATRIX_MODE") or "development").lower()
    if base_mode not in ("development", "production"):
        print("Invalid MATRIX_MODE")
        mode: str = "development"
    else:
        mode = base_mode

    default_log: str = "WARNING" if mode == "production" else "DEBUG"
    config: dict[str, str] = {
        "mode": mode,
        "database_url": os.getenv("DATABASE_URL") or "",
        "api_key": os.getenv("API_KEY") or "",
        "log_level": os.getenv("LOG_LEVEL") or default_log,
        "zion_endpoint": os.getenv("ZION_ENDPOINT") or ""
    }
    return config, missing


def display_config(config: dict[str, str],
                   missing: list[str]) -> None:
    mode: str = config["mode"]
    is_production: bool = (mode == "production")

    if missing:
        print("Missing config variables: " + ", ".join(missing))
        print("Using defaults\n")

    if config["database_url"]:
        if is_production:
            database_status: str = "Connected to production cluster"
        else:
            database_status = "Connected to local instance"
    else:
        if is_production:
            database_status = "Disconnected"
        else:
            database_status = "Using default local instance"

    if config["api_key"]:
        api_status: str = (
            "Authenticated (production key)"
            if is_production else "Authenticated"
        )
    else:
        api_status = (
            "Denied (missing API_KEY in production)"
            if is_production else "Unauthenticated"
        )

    if config["zion_endpoint"]:
        network_status: str = "Online"
    else:
        network_status = "Offline"

    print("Configuration loaded:\n"
          f"Mode: {mode}\n"
          f"Database: {database_status}\n"
          f"API Access: {api_status}\n"
          f"Log Level: {config['log_level']}\n"
          f"Remote Network: {network_status}"
          )


def check_gitignore(base_dir: str) -> bool:
    gitignore_path: str = os.path.join(base_dir, ".gitignore")
    try:
        with open(gitignore_path, "r") as file:
            lines: list[str] = [line.strip() for line in file]
    except Exception:
        return False
    return ".env" in lines


def no_hardcoded_secrets(base_dir: str) -> bool:
    path: str = os.path.join(base_dir, "oracle.py")
    try:
        with open(path, "r") as file:
            for line in file:
                stripped_line: str = line.strip()
                if stripped_line.startswith("#"):
                    continue
                if stripped_line.startswith(("API_KEY=", "API_KEY =")):
                    return False
    except Exception:
        return False
    return True


def display_security_check(base_dir: str,
                           config: dict[str, str]) -> None:
    print("\nConfiguration security check:")

    if no_hardcoded_secrets(base_dir):
        print("[OK] No hardcoded secrets detected")
    else:
        print("[KO] Hard coded secrets detected")

    if check_gitignore(base_dir):
        print("[OK] .env file properly ignored by git")
    else:
        print("[KO] .env file not ignored by git")

    if config["mode"] == "production" and not config["api_key"]:
        print("[KO] Production mode without active API_KEY")
    else:
        print("[OK] Production overrides available")


def main() -> None:
    print("\nORACLE STATUS: Consulting the configuration...\n")
    base_dir: str = get_dir()
    config, missing = load_config(base_dir)
    display_config(config, missing)
    display_security_check(base_dir, config)
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
