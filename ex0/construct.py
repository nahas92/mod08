import sys
import os
import site


def is_virtual_environment() -> bool:
    prefix_changed: bool = sys.prefix != sys.base_prefix
    venv_set: bool = bool(os.environ.get("VIRTUAL_ENV"))
    return prefix_changed or venv_set


def display_outside_matrix() -> None:
    print("MATRIX STATUS: You're still plugged in")
    print(f"Current Python:      {sys.executable}")
    print("Virtual Environment: None detected")
    print()
    print("WARNING: You're in the global environment!")
    print("The machines can see everything you install.")
    print()
    print("To enter the construct, run:")
    print("    python -m venv matrix_env")
    print("    source matrix_env/bin/activate   # On Unix")
    print(r"    matrix_env\Scripts\activate      # On Windows")
    print()
    print("Then run this program again.")


def display_inside_matrix() -> None:
    venv_path: str = os.environ.get("VIRTUAL_ENV", sys.prefix)
    venv_name: str = os.path.basename(venv_path)
    site_packages: str = site.getsitepackages()[0]

    print("MATRIX STATUS: Welcome to the construct")
    print(f"Current Python:      {sys.executable}")
    print(f"Virtual Environment: {venv_name}")
    print(f"Environment Path:    {venv_path}")
    print()
    print("SUCCESS: You're in an isolated environment!")
    print("Safe to install packages without affecting the global system.")
    print()
    print(f"Package installation path: {site_packages}")


def main() -> None:
    in_venv: bool = is_virtual_environment()

    if in_venv:
        display_inside_matrix()
    else:
        display_outside_matrix()


if __name__ == "__main__":
    main()
