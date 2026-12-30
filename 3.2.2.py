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

learning_rate = 0.00001
num_epochs = 100


def train(layer_hid_1_size, seed):
    errors = []
    rng = np.random.default_rng(seed)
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


# Для каждого размера взял 10 наборов весов, чтобы результат не зависел от одного запуска.
print("Нейронов   Медиана RMSE на 100-й эпохе   Первая эпоха с медианой RMSE <= 4")
for size in [1, 3, 6, 8, 12, 16]:
    runs = [train(size, seed) for seed in range(100, 110)]
    median_rmse = np.median(runs, axis=0)
    epochs = np.flatnonzero(median_rmse <= 4)
    first_epoch = epochs[0] + 1 if len(epochs) else "нет"
    print(f"{size:8}   {median_rmse[-1]:26.3f}   {first_epoch}")

# Лучший результат получил с 8 нейронами. Медианная RMSE снизилась до 4
# на 51-й эпохе и до 3,374 на 100-й. С 16 нейронами порог прошёл только на 63-й.
# Увеличение слоя не всегда ускоряет обучение.
