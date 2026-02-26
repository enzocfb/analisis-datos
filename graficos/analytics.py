import pandas as pd

def load_series(csv_path, column):
    df = pd.read_csv(csv_path)
    series = pd.to_numeric(df[column], errors="coerce").dropna()

    if len(series) == 0:
        raise ValueError("No hay datos numéricos válidos")

    return series

def remove_outliers_percentile(series, lower_pct=0.01, upper_pct=0.99):
    """
    Elimina outliers usando recorte por percentiles.
    lower_pct y upper_pct deben estar entre 0 y 1.
    """

    if not 0 <= lower_pct < upper_pct <= 1:
        raise ValueError("Percentiles deben cumplir: 0 <= lower < upper <= 1")

    q_low = series.quantile(lower_pct)
    q_high = series.quantile(upper_pct)

    filtered = series[(series >= q_low) & (series <= q_high)]

    print(f"🔎 Outliers removidos usando percentiles {lower_pct*100:.1f}% - {upper_pct*100:.1f}%")
    print(f"   Antes: {len(series)} | Después: {len(filtered)}")

    return filtered