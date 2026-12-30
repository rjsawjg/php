import numpy as np


def relu(x):
    return np.maximum(0, x)


def reluderiv(x):
    return x > 0


inp = np.array([
    [15, 10],
    [15, 15],
    [15, 20],
    [25, 10]
])
true_prediction = np.array([[10, 20, 15, 20]]).T

layer_hid_1_size = 3
num_epochs = 100


def train(learning_rate):
    errors = []
    rng = np.random.default_rng(100)
    weights_hid = rng.uniform(-1, 1, (inp.shape[1], layer_hid_1_size))
    weights_out = rng.uniform(-1, 1, (layer_hid_1_size, true_prediction.shape[1]))

    for epoch in range(1, num_epochs + 1):
        for i in range(len(inp)):
            layer_in = inp[i:i + 1]
            layer_hid = relu(layer_in.dot(weights_hid))
            layer_out = layer_hid.dot(weights_out)

            layer_out_delta = true_prediction[i:i + 1] - layer_out
            layer_hid_delta = layer_out_delta.dot(weights_out.T) * reluderiv(layer_hid)

            weights_out += learning_rate * layer_hid.T.dot(layer_out_delta)
            weights_hid += learning_rate * layer_in.T.dot(layer_hid_delta)

        prediction = relu(inp.dot(weights_hid)).dot(weights_out)
        rmse = np.sqrt(np.mean((prediction - true_prediction) ** 2))
        errors.append(rmse)

    return errors


# Начальные веса для всех скоростей одинаковые.
print("Шаг         RMSE после 1, 10, 50 и 100 эпох")
for rate in [0.000001, 0.00001, 0.0001, 0.0005, 0.001]:
    errors = train(rate)
    print(f"{rate:.6f}    {errors[0]:.3f}    {errors[9]:.3f}    "
          f"{errors[49]:.3f}    {errors[-1]:.3f}")

# При шаге 0,000001 ошибка снижалась медленно. При 0,001 она сначала
# резко упала, но к 10-й эпохе выросла с 3,421 до 3,672.
# За 100 эпох наименьшую ошибку получил при шаге 0,0005 (RMSE = 3,108).
