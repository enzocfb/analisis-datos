import matplotlib.pyplot as plt
import seaborn as sns
from io import BytesIO
import base64

def fig_to_base64():
    buf = BytesIO()
    plt.savefig(buf, format="png", bbox_inches="tight")
    plt.close()
    buf.seek(0)
    return base64.b64encode(buf.read()).decode("utf-8")


def plot_histogram(series):
    plt.figure()
    plt.hist(series, bins=20)
    plt.title("Histogram")
    return fig_to_base64()


def plot_boxplot(series):
    plt.figure()
    sns.boxplot(x=series)
    plt.title("Boxplot")
    return fig_to_base64()


def plot_violin(series):
    plt.figure()
    sns.violinplot(x=series)
    plt.title("Violin")
    return fig_to_base64()


def plot_density(series):
    plt.figure()
    sns.kdeplot(series)
    plt.title("Density")
    return fig_to_base64()