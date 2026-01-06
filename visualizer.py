import matplotlib.pyplot as plt
import seaborn as sns

class SalesVisualizer:
    @staticmethod
    def set_style():
        sns.set_theme(style="whitegrid")
        plt.rcParams["figure.figsize"] = (10, 6)

    @staticmethod
    def plot_bar(data, title, xlabel, ylabel, color='skyblue'):
        ax = data.plot(kind='bar', color=color)
        plt.title(title, fontsize=14, pad=15)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()

    @staticmethod
    def plot_line(data, title, xlabel, ylabel):
        plt.plot(data.index, data.values, marker='o', linestyle='-', color='teal')
        plt.title(title, fontsize=14, pad=15)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()