from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression as LogisticClassification
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

DATA = Path(__file__).parent
digits = load_digits() # built into scikit-learn, no file needed
churn = pd.read_csv(DATA / "churn.csv")
apartments = pd.read_csv(DATA / "apartments.csv")

# Exercise 1
# Expected: Each image is 8 × 8 = 64 pixels, so every row has 64 features. (1797, 64) and [0 1 2 3
# 4 5 6 7 8 9].
print(digits.data.shape)
print(digits.target[:10])
# plt.imshow(digits.images[0], cmap="Greys") # 0
# plt.show()
# (1797, 64)
# [0 1 2 3 4 5 6 7 8 9]

# Exercise 2
# Expected: About 0.958.
X = digits.data
y = digits.target
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y,
)
model = LogisticClassification(max_iter=5000)
model.fit(X_train, y_train)
print(model.score(X_test, y_test))
# 0.9583333333333334

# Exercise 3
# Expected: About 0.983. Neural network results can differ a little between computers and
# versions.
X_train_scaled = X_train / 16 # divide by 16 to scale 0..16 pixels to 0..1.
X_test_scaled = X_test / 16
model = MLPClassifier(
    hidden_layer_sizes=(50,), # 1 hidden layer with 50 neurons
    max_iter=1000,
    random_state=42,
)
model.fit(X_train_scaled, y_train)
y_pred = model.predict(X_test_scaled)
print("Neural network accuracy:", accuracy_score(
    y_test, y_pred
))
# Neural network accuracy: 0.9833333333333333

# Exercise 4
# Expected: The big numbers are on the diagonal (correct). Look for numbers outside the diagonal:
# row = the real digit, column = the guess.
cm = confusion_matrix(y_test, y_pred)
print("Confusion matrix (rows = real digit, columns = predicted digit):")
print(cm)
# [[35  0  0  0  1  0  0  0  0  0]
#  [ 0 34  0  0  0  0  0  0  2  0]
#  [ 0  0 35  0  0  0  0  0  0  0]
#  [ 0  0  0 37  0  0  0  0  0  0]
#  [ 0  0  0  0 36  0  0  0  0  0]
#  [ 0  0  0  0  0 37  0  0  0  0]
#  [ 0  0  0  0  0  0 35  0  1  0]
#  [ 0  0  0  0  0  0  0 36  0  0]
#  [ 0  2  0  0  0  0  0  0 33  0]
#  [ 0  0  0  0  0  0  0  0  0 36]]
# total guesses: 360 (y_test is 20% of 1797 digits)
# real 0 predicted as 4 (1 time)
# real 1 predicted as 8 (2 times)
# real 6 predicted as 8 (1 time)
# real 8 predicted as 1 (2 times)
# accuracy: ~98,33% (6 * 100 / 360)

# Exercise 5
# Expected: (5,): 0.928, (20,): 0.981, (100,): 0.981, (100, 50): 0.981. A ConvergenceWarning for
# (5,) is normal.
for size in [(5,), (20,), (100,), (100, 50)]:
    size_model = MLPClassifier(
        hidden_layer_sizes=size,
        max_iter=1000,
        random_state=42,
    )
    size_model.fit(X_train_scaled, y_train)
    print(
        f"Hidden layers {size}: "
        f"accuracy = {size_model.score(X_test_scaled, y_test):.3f}"
    )
# Hidden layers (5,): accuracy = 0.928
# Hidden layers (20,): accuracy = 0.981
# Hidden layers (100,): accuracy = 0.981
# Hidden layers (100, 50): accuracy = 0.981
# A bigger network is not always better: from layer (20,) there is the same accuracy

# Exercise 6
# Expected: The loss drops fast at the start, then flattens out. Training stops when the loss doesn't
# improve any more. About 350 epochs.
plt.figure(figsize=(10, 5))
plt.plot(model.loss_curve_)
plt.xlabel("epoch")
plt.ylabel("loss")
plt.title("Neural network learning curve")
# plt.show()
print("The loss falls quickly and then flattens")
print("Training iterations:", model.n_iter_) # 353

# Exercise 7
# Expected: The first wrong one is a 6 that the network guesses is an 8
wrong_guesses = (y_pred != y_test).nonzero()[0]
if len(wrong_guesses) > 0:
    i = wrong_guesses[0]
    print("Real digit:", y_test[i])
    print("Predicted digit:", y_pred[i])
    # Real digit: 6
    # Predicted digit: 8
    plt.imshow(X_test[i].reshape(8, 8), cmap="Greys")
    plt.title(f"Real: {y_test[i]} / Guess: {y_pred[i]}")
    plt.axis("off")
    plt.show()
else:
    print("No mistakes")
# Would you have guessed right? Maybe :D
