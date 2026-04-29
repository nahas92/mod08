import sys
import importlib

try:
    import pandas as pd
    PANDAS_OK: bool = True
except ImportError:
    PANDAS_OK: bool = False

try:
    import numpy as np
    NUMPY_OK: bool = True
except ImportError:
    NUMPY_OK: bool = False

try:
    import matplotlib.pyplot as plt
    MATPLOTLIB_OK: bool = True
except ImportError:
    MATPLOTLIB_OK: bool = False


def get_version(package_name: str) -> str:
    module = importlib.import_module(package_name)
    return getattr(module, "__version__", "unknown")


def check_dependencies() -> bool:
    print("Checking dependencies:")

    all_ok: bool = True

    if PANDAS_OK:
        print(f"  [OK] pandas ({get_version('pandas')})"
              " - Data manipulation ready")
    else:
        print("  [MISSING] pandas")
        all_ok = False

    if NUMPY_OK:
        print(f"  [OK] numpy ({get_version('numpy')})"
              " - Numerical computation ready")
    else:
        print("  [MISSING] numpy")
        all_ok = False

    if MATPLOTLIB_OK:
        print(f"  [OK] matplotlib ({get_version('matplotlib')})"
              " - Visualization ready")
    else:
        print("  [MISSING] matplotlib")
        all_ok = False

    if not all_ok:
        print()
        print("Install missing packages using pip:")
        print("  pip install -r requirements.txt")
        print()
        print("Or using Poetry:")
        print("  poetry install")
        sys.exit(1)

    return all_ok


def generate_matrix_data():
    print("Analyzing Matrix data...")
    print("Processing 1000 data points...")

    np.random.seed(42)

    agent_ids = np.arange(1, 1001)
    signal_strength = np.random.rand(1000)
    anomaly_score = np.random.rand(1000)
    energy_level = np.random.randint(1, 101, 1000)

    df = pd.DataFrame({
        "agent_id": agent_ids,
        "signal_strength": signal_strength,
        "anomaly_score": anomaly_score,
        "energy_level": energy_level
    })

    return df


def analyze_data(df) -> None:
    avg_signal: float = df["signal_strength"].mean()
    avg_anomaly: float = df["anomaly_score"].mean()
    high_anomaly = df[df["anomaly_score"] > 0.8]

    print(f"  Average signal strength : {avg_signal:.2f}")
    print(f"  Average anomaly score   : {avg_anomaly:.2f}")
    print(f"  High anomaly agents     : {len(high_anomaly)}")


def create_visualization(df) -> None:
    print("Generating visualization...")

    plt.figure(figsize=(10, 6))

    plt.scatter(
        df["signal_strength"],
        df["anomaly_score"],
        c=df["energy_level"],
        cmap="plasma",
        alpha=0.6
    )

    plt.xlabel("Signal Strength")
    plt.ylabel("Anomaly Score")
    plt.title("Matrix Agent Analysis — Signal vs Anomaly")
    plt.colorbar(label="Energy Level")

    plt.savefig("matrix_analysis.png")
    plt.close()

    print("Analysis complete!")
    print("Results saved to: matrix_analysis.png")


def main() -> None:
    print("LOADING STATUS: Loading programs...")
    print()

    check_dependencies()
    print()

    df = generate_matrix_data()
    print()

    analyze_data(df)
    print()

    create_visualization(df)


if __name__ == "__main__":
    main()
