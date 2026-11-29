import csv
from pathlib import Path

import numpy as np

# ---------- 1. Settings ----------
folder = Path(__file__).resolve().parent
filename = folder / "student_study_habits_ai_impact.csv"
x_names = ["Study_Hours_Per_Day", "Attendance_Percentage"]
score_name = "Final_Exam_Score"
pass_score = 70  # Example cutoff: change this to your teacher's required value.

use_regularization = False  # False: basic model. True: Lab 11's second part.
degree = 6                 # Two inputs become 27 polynomial features.
lambda_ = 1.0              # Strength of regularization; b is never penalized.
alpha = 0.5
iterations = 3000
make_plots = True          # Set False to run without matplotlib.


# ---------- 2. Read the same CSV ----------
def load_data():
    X = []
    y = []
    skipped = 0
    with open(filename, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for name in x_names + [score_name]:
            if name not in (reader.fieldnames or []):
                raise ValueError("Missing column: " + name)
        for row in reader:
            try:
                values = [float(row[name]) for name in x_names]
                score = float(row[score_name])
                if not np.all(np.isfinite(values + [score])):
                    raise ValueError("Non-finite number")
            except (ValueError, TypeError):
                skipped += 1
                continue
            X.append(values)
            y.append(1 if score >= pass_score else 0)
    print("Rows used:", len(X), "| Rows skipped:", skipped)
    return np.array(X), np.array(y)


# ---------- 3. Sigmoid: turn a score into a probability ----------
def sigmoid(z):
    z = np.clip(z, -500, 500)  # Avoid overflow in exp for extreme inputs.
    return 1 / (1 + np.exp(-z))


# ---------- 4. Logistic cost and gradient ----------
def compute_cost(X, y, w, b):
    p = sigmoid(np.dot(X, w) + b)
    p = np.clip(p, 1e-15, 1 - 1e-15)  # Prevent log(0).
    loss = -y * np.log(p) - (1 - y) * np.log(1 - p)
    return np.mean(loss)


def compute_gradient(X, y, w, b):
    m, n = X.shape
    error = sigmoid(np.dot(X, w) + b) - y
    dj_dw = np.zeros(n)
    for j in range(n):
        dj_dw[j] = np.sum(error * X[:, j]) / m
    dj_db = np.sum(error) / m
    return dj_dw, dj_db  # Same order as your Lab 10 code.


# ---------- 5. Optional regularized model (Lab 11, part 3) ----------
def map_feature(X):
    features = []
    for total_power in range(1, degree + 1):
        for power2 in range(total_power + 1):
            power1 = total_power - power2
            features.append(X[:, 0] ** power1 * X[:, 1] ** power2)
    return np.column_stack(features)


def compute_cost_reg(X, y, w, b, lambda_):
    m = len(y)
    penalty = lambda_ * np.sum(w ** 2) / (2 * m)
    return compute_cost(X, y, w, b) + penalty


def compute_gradient_reg(X, y, w, b, lambda_):
    m = len(y)
    dj_dw, dj_db = compute_gradient(X, y, w, b)
    dj_dw = dj_dw + (lambda_ / m) * w
    return dj_dw, dj_db


def prepare_features(X, x_max):
    X_scaled = X / x_max
    if use_regularization:
        return map_feature(X_scaled)
    return X_scaled


# ---------- 6. Train: the same gradient-descent updates ----------
def gradient_descent(X, y):
    w = np.zeros(X.shape[1])
    b = 0.0
    history = []
    for step in range(iterations):
        if use_regularization:
            dj_dw, dj_db = compute_gradient_reg(X, y, w, b, lambda_)
        else:
            dj_dw, dj_db = compute_gradient(X, y, w, b)

        w = w - alpha * dj_dw
        b = b - alpha * dj_db

        if step % 500 == 0 or step == iterations - 1:
            if use_regularization:
                cost = compute_cost_reg(X, y, w, b, lambda_)
            else:
                cost = compute_cost(X, y, w, b)
            history.append((step, cost))
            print("Step", step, "Cost:", round(float(cost), 6))
    return w, b, history


# ---------- 7. Predict a class and measure accuracy ----------
def predict(X, w, b):
    probabilities = sigmoid(np.dot(X, w) + b)
    return (probabilities >= 0.5).astype(int)


# ---------- 8. Plot the decision boundary and training cost ----------
def plot_results(X, y, x_max, w, b, history):
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Graphs skipped. To enable them: python -m pip install matplotlib")
        return

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    for label, marker, color in [(0, "x", "tab:red"), (1, "o", "tab:blue")]:
        points = X[y == label]
        axes[0].scatter(points[:, 0], points[:, 1], s=12, alpha=0.35,
                        marker=marker, color=color, label="Class " + str(label))

    # Try many pairs of input values, then draw where probability = 0.5.
    x1 = np.linspace(X[:, 0].min(), X[:, 0].max(), 150)
    x2 = np.linspace(X[:, 1].min(), X[:, 1].max(), 150)
    grid1, grid2 = np.meshgrid(x1, x2)
    pairs = np.column_stack([grid1.ravel(), grid2.ravel()])
    grid_X = prepare_features(pairs, x_max)
    probabilities = sigmoid(np.dot(grid_X, w) + b).reshape(grid1.shape)
    if probabilities.min() < 0.5 < probabilities.max():
        axes[0].contour(grid1, grid2, probabilities, levels=[0.5], colors="black")
    else:
        axes[0].text(0.03, 0.95, "No 0.5 boundary in this input range",
                     transform=axes[0].transAxes, va="top")
    axes[0].set_xlabel(x_names[0])
    axes[0].set_ylabel(x_names[1])
    axes[0].set_title("Decision boundary (probability = 0.5)")
    axes[0].legend()

    axes[1].plot([item[0] for item in history], [item[1] for item in history])
    axes[1].set_xlabel("Training step")
    axes[1].set_ylabel("Cost")
    axes[1].set_title("Training cost")
    fig.suptitle("Regularized logistic regression" if use_regularization
                 else "Basic logistic regression")
    fig.tight_layout()
    plot_file = folder / ("lab11_regularized.png" if use_regularization
                          else "lab11_basic.png")
    fig.savefig(plot_file, dpi=150)
    print("Graph saved to:", plot_file)
    plt.show()
    plt.close(fig)


# ---------- 9. New data test: keep the original three choices ----------
def new_data_test(x_max, w, b):
    def show_prediction(values, actual_score=None):
        if not np.all(np.isfinite(values)):
            raise ValueError("Inputs must be finite numbers.")
        X = prepare_features(np.array([values]), x_max)
        probability = float(sigmoid(np.dot(X, w) + b)[0])
        label = int(predict(X, w, b)[0])
        print("Inputs:", values, "| Probability of class 1:", round(probability, 3),
              "| Predicted class:", label)
        if actual_score is not None:
            print("Actual class:", int(actual_score >= pass_score))
        return label

    print("\n===== NEW DATA TEST =====")
    print("Input order:", ", ".join(x_names))
    print("1 = type one pair (example: 5, 80)")
    print("2 = type several pairs (example: 5, 80; 3, 60)")
    print("3 = load a new CSV file")
    print("0 = finish")
    try:
        choice = input("Choose 0, 1, 2 or 3: ").strip()
        if choice in ("1", "2"):
            text = input("Enter two values: " if choice == "1" else "Enter pairs: ")
            for pair in text.split(";"):
                values = [float(part) for part in pair.split(",")]
                if len(values) != 2:
                    raise ValueError("Each pair needs exactly two values.")
                show_prediction(values)
        elif choice == "3":
            new_file = Path(input("New CSV file path: ").strip().strip('"'))
            if not new_file.is_absolute():
                new_file = folder / new_file
            correct = 0
            count = 0
            skipped = 0
            with open(new_file, newline="", encoding="utf-8-sig") as f:
                reader = csv.DictReader(f)
                for name in x_names:
                    if name not in (reader.fieldnames or []):
                        raise ValueError("Missing column: " + name)
                for row in reader:
                    try:
                        values = [float(row[name]) for name in x_names]
                        if not np.all(np.isfinite(values)):
                            raise ValueError("Non-finite input")
                    except (ValueError, TypeError):
                        skipped += 1
                        continue
                    score = None
                    try:
                        value = float(row.get(score_name, ""))
                        if np.isfinite(value):
                            score = value
                    except (ValueError, TypeError):
                        pass
                    label = show_prediction(values, score)
                    if score is not None:
                        correct += int(label == int(score >= pass_score))
                        count += 1
            if count:
                print("Accuracy on labeled new rows:", round(correct / count * 100, 2), "%")
            print("Rows skipped:", skipped)
        elif choice != "0":
            print("Invalid choice. Run again and choose 0, 1, 2 or 3.")
    except EOFError:
        pass  # Also allow non-interactive runs.
    except (ValueError, OSError) as error:
        print("Input error:", error)


def main():
    X_all, y_all = load_data()
    if len(y_all) < 10:
        raise ValueError("Need at least 10 valid rows.")
    print("Inputs:", x_names)
    print("Class 1: final score >=", pass_score, "| Class 0: final score <", pass_score)

    # Same split as Lab 10: every fifth valid row is test data.
    train_rows = []
    test_rows = []
    for i in range(len(y_all)):
        if i % 5 == 0:
            test_rows.append(i)
        else:
            train_rows.append(i)
    X_train, y_train = X_all[train_rows], y_all[train_rows]
    X_test, y_test = X_all[test_rows], y_all[test_rows]
    if len(np.unique(y_train)) != 2:
        raise ValueError("Training data needs both classes. Check pass_score.")

    # Scale inputs using training data only. Labels stay 0 or 1.
    x_max = np.max(np.abs(X_train), axis=0)
    x_max[x_max == 0] = 1
    train_X = prepare_features(X_train, x_max)
    test_X = prepare_features(X_test, x_max)
    print("Train rows:", len(y_train), "| Test rows:", len(y_test))
    print("Features used:", train_X.shape[1])
    w, b, history = gradient_descent(train_X, y_train)

    train_accuracy = np.mean(predict(train_X, w, b) == y_train) * 100
    test_accuracy = np.mean(predict(test_X, w, b) == y_test) * 100
    print("\nTrain accuracy:", round(float(train_accuracy), 2), "%")
    print("Test accuracy:", round(float(test_accuracy), 2), "%")
    majority_accuracy = max(np.mean(y_test == 0), np.mean(y_test == 1)) * 100
    print("Test majority-class baseline:", round(float(majority_accuracy), 2), "%")
    print("\nFirst test rows:")
    labels = predict(test_X[:5], w, b)
    for i in range(min(5, len(y_test))):
        print("Inputs:", X_test[i], "| Actual:", y_test[i], "| Predicted:", labels[i])

    if make_plots:
        plot_results(X_train, y_train, x_max, w, b, history)
    new_data_test(x_max, w, b)


if __name__ == "__main__":
    main()
