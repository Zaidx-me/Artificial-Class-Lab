import csv

# ---------- 1. Settings ----------
filename = "student_study_habits_ai_impact.csv"
x_name = ""     # column name for input x. Leave "" to auto-pick
y_name = ""     # column name for output y. Leave "" to auto-pick

# ---------- 2. Read the CSV ----------
f = open(filename, newline="", encoding="utf-8-sig")
rows = list(csv.reader(f))
f.close()

header = rows[0]
data = rows[1:]
print("Columns found:", header)
print("Total rows:", len(data))


def is_number(text):
    try:
        float(text)
        return True
    except ValueError:
        return False


# find columns where the first 20 rows are all numbers
numeric_cols = []
for c in range(len(header)):
    ok = True
    for row in data[:20]:
        if c >= len(row) or not is_number(row[c]):
            ok = False
            break
    if ok:
        numeric_cols.append(c)

print("Numeric columns:", [header[c] for c in numeric_cols])

if len(numeric_cols) < 2:
    print("ERROR: need at least 2 numeric columns. Check the file.")
    raise SystemExit

if x_name in header:
    x_col = header.index(x_name)
else:
    x_col = numeric_cols[0]
if y_name in header:
    y_col = header.index(y_name)
else:
    y_col = numeric_cols[1]

print("Using x =", header[x_col], "| y =", header[y_col])

# ---------- 3. Load numbers ----------
x_all = []
y_all = []
for row in data:
    if x_col < len(row) and y_col < len(row):
        if is_number(row[x_col]) and is_number(row[y_col]):
            x_all.append(float(row[x_col]))
            y_all.append(float(row[y_col]))

print("Rows used:", len(x_all))
if len(x_all) < 10:
    print("ERROR: too few valid rows. Pick different columns.")
    raise SystemExit

# ---------- 4. Train/test split (every 5th row is test) ----------
x_train, y_train, x_test, y_test = [], [], [], []
for i in range(len(x_all)):
    if i % 5 == 0:
        x_test.append(x_all[i])
        y_test.append(y_all[i])
    else:
        x_train.append(x_all[i])
        y_train.append(y_all[i])

# ---------- 5. Scale (train data only) ----------
x_max = max(x_train)
y_max = max(y_train)
if x_max == 0 or y_max == 0:
    print("ERROR: a column is all zeros. Pick different columns.")
    raise SystemExit

x_scaled = [v / x_max for v in x_train]
y_scaled = [v / y_max for v in y_train]


# ---------- 6. Cost and gradient ----------
def compute_cost(x, y, w, b):
    m = len(x)
    total = 0
    for i in range(m):
        error = (w * x[i] + b) - y[i]
        total = total + error * error
    return total / (2 * m)


def compute_gradient(x, y, w, b):
    m = len(x)
    dj_dw = 0
    dj_db = 0
    for i in range(m):
        error = (w * x[i] + b) - y[i]
        dj_db = dj_db + error
        dj_dw = dj_dw + error * x[i]
    return dj_dw / m, dj_db / m


# ---------- 7. Train ----------
w = 0
b = 0
alpha = 0.1
iterations = 3000

for i in range(iterations):
    dj_dw, dj_db = compute_gradient(x_scaled, y_scaled, w, b)
    w = w - alpha * dj_dw
    b = b - alpha * dj_db
    if i % 500 == 0:
        print("Step", i, "Cost:", compute_cost(x_scaled, y_scaled, w, b))


def predict(x_real):
    return (w * (x_real / x_max) + b) * y_max


# ---------- 8. Test on unseen rows ----------
total_error = 0
for i in range(len(x_test)):
    total_error = total_error + abs(predict(x_test[i]) - y_test[i])
avg_error = total_error / len(x_test)

print("\nAverage error on test data:", round(avg_error, 3))
print("That is", round(avg_error / y_max * 100, 2), "% of max y")

print("\nFirst test rows:")
for i in range(min(5, len(x_test))):
    print("x =", x_test[i], "| actual =", y_test[i], "| predicted =", round(predict(x_test[i]), 2))

# ---------- 9. NEW DATA TEST (for the teacher) ----------
print("\n===== NEW DATA TEST =====")
print("1 = type one value")
print("2 = type several values")
print("3 = load a new CSV file")
choice = input("Choose 1, 2 or 3: ")

if choice == "1":
    v = float(input("Enter x value: "))
    print("Predicted y =", round(predict(v), 2))

elif choice == "2":
    text = input("Enter x values separated by commas: ")
    for part in text.split(","):
        v = float(part)
        print("x =", v, "-> predicted y =", round(predict(v), 2))

elif choice == "3":
    new_file = input("New CSV file name: ")
    f = open(new_file, newline="", encoding="utf-8-sig")
    new_rows = list(csv.reader(f))
    f.close()

    new_header = new_rows[0]
    xi = new_header.index(header[x_col])
    has_y = header[y_col] in new_header
    yi = new_header.index(header[y_col]) if has_y else -1

    total_error = 0
    count = 0
    for row in new_rows[1:]:
        if xi < len(row) and is_number(row[xi]):
            x_val = float(row[xi])
            pred = round(predict(x_val), 2)
            if has_y and yi < len(row) and is_number(row[yi]):
                actual = float(row[yi])
                total_error = total_error + abs(pred - actual)
                count = count + 1
                print("x =", x_val, "| actual =", actual, "| predicted =", pred)
            else:
                print("x =", x_val, "| predicted =", pred)

    if count > 0:
        print("\nAverage error on new data:", round(total_error / count, 3))
else:
    print("Invalid choice. Run again and type 1, 2 or 3.")