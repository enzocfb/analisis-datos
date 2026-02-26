import os
import yaml
import base64
from pathlib import Path
from analytics import load_series, remove_outliers_percentile
import plots


def load_config():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    config_path = os.path.join(base_dir, "charts.yaml")

    if not os.path.exists(config_path):
        raise FileNotFoundError(f"No se encontró charts.yaml en {base_dir}")

    with open(config_path, "r") as f:
        config = yaml.safe_load(f)

    config["input_csv"] = os.path.join(base_dir, config["input_csv"])
    config["output_dir"] = os.path.join(base_dir, config["output_dir"])

    return config


def ensure_output(dir_path):
    os.makedirs(dir_path, exist_ok=True)


def save_base64_image(b64_string, output_path):
    with open(output_path, "wb") as f:
        f.write(base64.b64decode(b64_string))


def main():

    print("🔹 Cargando configuración...")
    config = load_config()

    csv_path = config["input_csv"]
    column = config["column"]
    output_dir = config["output_dir"]

    ensure_output(output_dir)

    print("📂 CSV:", csv_path)

    # =========================
    # Cargar datos
    # =========================
    series = load_series(csv_path, column)

    print("📈 Registros originales:", len(series))

    # =========================
    # Filtro de outliers
    # =========================
    outlier_cfg = config.get("outlier_filter", {})

    if outlier_cfg.get("enabled", False):

        lower = outlier_cfg.get("lower_percentile", 0.01)
        upper = outlier_cfg.get("upper_percentile", 0.99)

        series = remove_outliers_percentile(series, lower, upper)

        print("📉 Registros luego de filtrar:", len(series))

        if len(series) == 0:
            raise ValueError("Todos los datos fueron eliminados por el filtro")

    # =========================
    # Generar gráficos
    # =========================
    charts = config["charts"]

    for chart in charts:

        print("🛠 Generando:", chart)

        if chart == "histogram":
            img = plots.plot_histogram(series)

        elif chart == "boxplot":
            img = plots.plot_boxplot(series)

        elif chart == "violin":
            img = plots.plot_violin(series)

        elif chart == "density":
            img = plots.plot_density(series)

        else:
            print(f"⚠️ Chart no soportado: {chart}")
            continue

        output_file = Path(output_dir) / f"{chart}.png"
        save_base64_image(img, output_file)

    print("\n✅ Gráficos generados en:", output_dir)


if __name__ == "__main__":
    main()