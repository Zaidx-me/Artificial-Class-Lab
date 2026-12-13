import numpy as np


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


# ---------------------------------------------------------------
# Exercise 1: TensorFlow model (UNQ_C1)
# Paste the part between START/END into the graded cell.
# ---------------------------------------------------------------
def build_model():
    import tensorflow as tf
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import Dense

    model = Sequential(
        [
            tf.keras.Input(shape=(400,)),  # specify input size
            ### START CODE HERE ###
            Dense(25, activation='sigmoid', name='layer1'),
            Dense(15, activation='sigmoid', name='layer2'),
            Dense(1, activation='sigmoid', name='layer3'),
            ### END CODE HERE ###
        ],
        name="my_model",
    )
    return model


# ---------------------------------------------------------------
# Exercise 2: dense layer with a loop (UNQ_C2)
# ---------------------------------------------------------------
def my_dense(a_in, W, b, g):
    """
    a_in: (n,)   one example
    W:    (n, j) weights, j units
    b:    (j,)   biases
    g:    activation function
    returns a_out: (j,)
    """
    units = W.shape[1]
    a_out = np.zeros(units)
    ### START CODE HERE ###
    for j in range(units):
        z = np.dot(W[:, j], a_in) + b[j]
        a_out[j] = g(z)
    ### END CODE HERE ###
    return a_out


def my_sequential(x, W1, b1, W2, b2, W3, b3):
    a1 = my_dense(x, W1, b1, sigmoid)
    a2 = my_dense(a1, W2, b2, sigmoid)
    a3 = my_dense(a2, W3, b3, sigmoid)
    return a3


# ---------------------------------------------------------------
# Exercise 3: vectorized dense layer (UNQ_C3, ungraded)
# ---------------------------------------------------------------
def my_dense_v(A_in, W, b, g):
    """
    A_in: (m, n) m examples
    W:    (n, j)
    b:    (1, j)
    returns A_out: (m, j)
    """
    ### START CODE HERE ###
    Z = np.matmul(A_in, W) + b
    A_out = g(Z)
    ### END CODE HERE ###
    return A_out


def my_sequential_v(X, W1, b1, W2, b2, W3, b3):
    A1 = my_dense_v(X, W1, b1, sigmoid)
    A2 = my_dense_v(A1, W2, b2, sigmoid)
    A3 = my_dense_v(A2, W3, b3, sigmoid)
    return A3


# ---------------------------------------------------------------
# Quick checks (match the lab's expected output)
# ---------------------------------------------------------------
if __name__ == "__main__":
    x_tst = 0.1 * np.arange(1, 3, 1).reshape(2,)
    W_tst = 0.1 * np.arange(1, 7, 1).reshape(2, 3)
    b_tst = 0.1 * np.arange(1, 4, 1).reshape(3,)
    print(my_dense(x_tst, W_tst, b_tst, sigmoid))
    # [0.54735762 0.57932425 0.61063923]

    X_tst = 0.1 * np.arange(1, 9, 1).reshape(4, 2)
    b_tst_v = 0.1 * np.arange(1, 4, 1).reshape(1, 3)
    print(my_dense_v(X_tst, W_tst, b_tst_v, sigmoid))
    # [[0.54735762 0.57932425 0.61063923]
    #  [0.57199613 0.61301418 0.65248946]
    #  [0.5962827  0.64565631 0.6921095 ]
    #  [0.62010643 0.67699586 0.72908792]]