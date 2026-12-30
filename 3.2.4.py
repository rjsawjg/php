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
learning_rate = 0.00001
checkpoints = [10, 100, 500, 1000, 2000, 5000]
num_epochs = max(checkpoints)

rng = np.random.default_rng(100)
weights_hid = rng.uniform(-1, 1, (inp.shape[1], layer_hid_1_size))
weights_out = rng.uniform(-1, 1, (layer_hid_1_size, true_prediction.shape[1]))

print("Эпоха    RMSE     Прогнозы для ответов", true_prediction.ravel())
for epoch in range(1, num_epochs + 1):
    for i in range(len(inp)):
        layer_in = inp[i:i + 1]
        layer_hid = relu(layer_in.dot(weights_hid))
        layer_out = layer_hid.dot(weights_out)

        layer_out_delta = true_prediction[i:i + 1] - layer_out
        layer_hid_delta = layer_out_delta.dot(weights_out.T) * reluderiv(layer_hid)

        weights_out += learning_rate * layer_hid.T.dot(layer_out_delta)
        weights_hid += learning_rate * layer_in.T.dot(layer_hid_delta)

    if epoch in checkpoints:
        prediction = relu(inp.dot(weights_hid)).dot(weights_out)
        rmse = np.sqrt(np.mean((prediction - true_prediction) ** 2))
        print(f"{epoch:5}    {rmse:.3f}    {prediction.ravel().round(2)}")

# С 10 до 1000 эпох RMSE снизилась с 3,720 до 3,227.
# После 2000 эпох выигрыш небольшой. За следующие 3000 эпох ошибка
# уменьшилась всего на 0,029. Для второго примера вместо 20 получил 14,91.
# Все прогнозы проверял на обучающих данных.
