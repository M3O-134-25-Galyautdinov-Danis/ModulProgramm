import matplotlib.pyplot as plt
import pandas as pd

def plot_graph(x, y, func_name):
    plt.figure(figsize=(6,4))
    plt.plot(x, y, label=func_name, color="blue")
    plt.title(f"График функции {func_name}")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.legend()
    plt.grid(True)
    plt.show()

def print_table(x, y):
    df = pd.DataFrame({"X": x, "Y": y})
    print(df.to_string(index=False))
