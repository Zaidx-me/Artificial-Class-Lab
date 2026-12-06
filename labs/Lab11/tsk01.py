
import csv
import math

# 1. Load Dataset

file = open("student_study_habits_ai_impact.csv",
            encoding="utf-8-sig")

data = csv.reader(file)
header = next(data)

x_col = -1
y_col = -1

for i in range(len(header)):
    if header[i] == "Study_Hours_Per_Day":
        x_col = i
    if header[i] == "Final_Exam_Score":
        y_col = i

if x_col == -1 or y_col == -1:
    file.close()
    raise ValueError("Required columns not found.")

X = []
Y = []

for row in data:
    try:
        hours = float(row[x_col])
        marks = float(row[y_col])

        if 0 <= hours <= 24 and 0 <= marks <= 100:
            X.append(hours)

            if marks > 70:
                Y.append(1)
            else:
                Y.append(0)

    except (ValueError, IndexError):
        continue

file.close()

print("Total Students:", len(X))


# 2. Train/Test Split

X_train, Y_train = [], []
X_test, Y_test = [], []

for i in range(len(X)):
    if i % 5 == 0:
        X_test.append(X[i])
        Y_test.append(Y[i])
    else:
        X_train.append(X[i])
        Y_train.append(Y[i])

if len(X_train) == 0 or len(X_test) == 0:
    raise ValueError("Not enough valid data.")


# 3. Feature Scaling

x_max = X_train[0]

for x in X_train:
    if x > x_max:
        x_max = x

if x_max == 0:
    x_max = 1

for i in range(len(X_train)):
    X_train[i] = X_train[i] / x_max

for i in range(len(X_test)):
    X_test[i] = X_test[i] / x_max


# 4. Sigmoid Function

def sigmoid(z):
    if z >= 0:
        return 1 / (1 + math.exp(-z))

    e = math.exp(z)
    return e / (1 + e)


# 5. Cost Function

def compute_cost(X, Y, w, b):
    m = len(X)
    cost = 0

    for i in range(m):
        f = sigmoid(w * X[i] + b)

        cost = cost - (
            Y[i] * math.log(f + 1e-12)
            + (1 - Y[i]) * math.log(1 - f + 1e-12)
        )

    return cost / m


# 6. Gradient Function

def compute_gradient(X, Y, w, b):
    m = len(X)
    dj_dw = 0
    dj_db = 0

    for i in range(m):
        f = sigmoid(w * X[i] + b)
        error = f - Y[i]

        dj_dw = dj_dw + error * X[i]
        dj_db = dj_db + error

    return dj_db / m, dj_dw / m


# 7. Gradient Descent

def gradient_descent(X, Y, w, b, alpha, iterations):

    for i in range(iterations):
        dj_db, dj_dw = compute_gradient(X, Y, w, b)

        w = w - alpha * dj_dw
        b = b - alpha * dj_db

        if i % 500 == 0:
            print("Iteration:", i,
                  "Cost:", compute_cost(X, Y, w, b))

    return w, b


# 8. Train Model

w = 0
b = 0
alpha = 0.5
iterations = 80000

w, b = gradient_descent(
    X_train, Y_train, w, b, alpha, iterations
)

print("Weight:", w)
print("Bias:", b)


# 9. Prediction Function

def predict(x, w, b):
    f = sigmoid(w * x + b)

    if f >= 0.5:
        return 1
    else:
        return 0


# 10. Accuracy Function

def accuracy(X, Y, w, b):
    correct = 0

    for i in range(len(X)):
        if predict(X[i], w, b) == Y[i]:
            correct = correct + 1

    return correct / len(X) * 100


print("Training Accuracy:",
      accuracy(X_train, Y_train, w, b), "%")

print("Testing Accuracy:",
      accuracy(X_test, Y_test, w, b), "%")


# 11. Predict New Student

while True:

    try:
        hours = float(input("\nEnter study hours (-1 to exit): "))
    except ValueError:
        print("Enter a valid number.")
        continue

    if hours == -1:
        break

    if not (0 <= hours <= 24):
        print("Invalid study hours.")
        continue

    if hours > x_max:
        print("Warning: Outside training data range.")

    x = hours / x_max

    probability = sigmoid(w * x + b)

    print("Pass Probability:", probability * 100, "%")

    if predict(x, w, b) == 1:
        print("Result: PASS")
    else:
        print("Result: FAIL")
