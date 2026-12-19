import os
import sys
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


def load_config(dir: str) -> tuple[dict[str, str], list[str]]:
    env_path: str = os.path.join(dir, ".env")
    load_dotenv(dotenv_path=env_path, override=False)
    
    missing: list[str] = [
        key for key in CONFIG_KEYS if not os.getenv(key)
    ]

    base_mode: str = (os.getenv("MATRIX_MODE") or "development").lower()
    if base_mode not in ("development", "production"):
        print(f"Invalid MATRIX_MODE")
        mode: str = "development"
    else:
        mode = base_mode

    default_log: str = "WARNING" if mode == "production" else "DEBUG"
    config: dict[str, str] = {
        "mode": mode,
        "database_url": os.getenv("DATABASE_URL") or "",
        "api_key": os.getenv("API_KEY") or "",
        "log_level": os.getenv("ZION_ENDPOINT") or ""
    }
    return config, missing


def display_config(config:dict[str, str],
                   missing: list[str]) -> None:
    mode: str = config["mode"]
    is_production: bool = (mode == "production")

    if missing:
        print("Missing config variables: " + ", ".join(missing))
        print("Using defaults")
    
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
          f"Log Level: {config["log_level"]}\n"
          f"Remote Network: {network_status}"
          )


def display_security_check(base_dir: str,
                           config: dict[str, str]) -> None:
    print("\nConfiguration security check:")
    

def main() -> None:
    print("\nORACLE STATUS: Consulting the configuration...\n")
    base_dir: str = get_dir()
    config, missing = load_config(base_dir)
    display_config(config, missing)


if __name__ == "__main__":
    main()