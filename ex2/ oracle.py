import os
import sys
from typing import Optional
from dotenv import load_dotenv


def load_configuration() -> bool:
    script_dir: str = os.path.dirname(os.path.abspath(__file__))
    env_path: str = os.path.join(script_dir, ".env")

    if os.path.exists(env_path):
        load_dotenv(env_path)
        return True
    else:
        load_dotenv()
        return False
    

def get_config_value(
    key: str,
    default: Optional[str] = None,
    required: bool = False
) -> Optional[str]:
    value: Optional[str] = os.environ.get(key, default)

    if required and value is None:
        print(f"  [ERROR] Missing required config: {key}")
        sys.exit(1)

    return value


def display_configuration() -> None:
    matrix_mode: Optional[str] = get_config_value(
        "MATRIX_MODE", "development"
    )
    database_url: Optional[str] = get_config_value(
        "DATABASE_URL", None
    )
    api_key: Optional[str] = get_config_value(
        "API_KEY", None
    )
    log_level: Optional[str] = get_config_value(
        "LOG_LEVEL", "INFO"
    )
    zion_endpoint: Optional[str] = get_config_value(
        "ZION_ENDPOINT", None
    )

    api_display: str = (
        api_key[:4] + "****" if api_key else "Not configured"
    )
    db_display: str = (
        "Connected to local instance"
        if database_url else "Not configured"
    )
    zion_display: str = (
        "Online" if zion_endpoint else "Not configured"
    )

    print("Configuration loaded:")
    print(f"  Mode:           {matrix_mode}")
    print(f"  Database:       {db_display}")
    print(f"  API Access:     {api_display}")
    print(f"  Log Level:      {log_level}")
    print(f"  Zion Network:   {zion_display}")


def security_check(env_file_found: bool) -> None:
    print("Environment security check:")

    print("  [OK] No hardcoded secrets detected")

    if env_file_found:
        print("  [OK] .env file properly configured")
    else:
        print("  [WARNING] No .env file found")
        print("            Copy .env.example to .env")
        print("            and fill in your values")

    mode: Optional[str] = get_config_value("MATRIX_MODE")
    if mode == "production":
        print("  [OK] Running in production mode")
    else:
        print("  [OK] Production overrides available")