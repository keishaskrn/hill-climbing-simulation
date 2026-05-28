from flask import Flask, render_template, request
import matplotlib.pyplot as plt
import numpy as np
import os

app = Flask(__name__)

# Fungsi matematika
def objective_function(x):
    return -(x**2) + 10*x


# Algoritma Hill Climbing
def hill_climbing(start, step_size=0.5, max_iter=100):
    current = start
    history = []

    for _ in range(max_iter):

        current_value = objective_function(current)

        history.append((current, current_value))

        # cek kiri dan kanan
        left = current - step_size
        right = current + step_size

        left_value = objective_function(left)
        right_value = objective_function(right)

        # pilih yang lebih bagus
        if left_value > current_value:
            current = left

        elif right_value > current_value:
            current = right

        else:
            break

    return current, history


@app.route("/", methods=["GET", "POST"])
def index():

    result = None

    if request.method == "POST":

        start = float(request.form["start"])

        best, history = hill_climbing(start)

        x_vals = [h[0] for h in history]
        y_vals = [h[1] for h in history]

        # Buat grafik
        plt.figure(figsize=(8,5))

        # Grafik fungsi utama
        x = np.linspace(-10, 15, 400)
        y = objective_function(x)

        plt.plot(x, y, label="Function f(x)")

        # Jalur Hill Climbing
        plt.plot(
            x_vals,
            y_vals,
            marker='o',
            linestyle='--',
            label="Hill Climbing Path"
        )

        plt.title("Hill Climbing Simulation")
        plt.xlabel("X")
        plt.ylabel("f(x)")
        plt.legend()
        plt.grid(True)

        # Simpan gambar
        os.makedirs("static", exist_ok=True)

        graph_path = "static/graph.png"

        plt.savefig(graph_path)
        plt.close()

        result = {
            "best": round(best, 2),
            "value": round(objective_function(best), 2),
            "graph": graph_path
        }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)