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
num_epochs = 100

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

    # После эпохи считаю ошибку на всех четырёх примерах с одними и теми же весами.
    prediction = relu(inp.dot(weights_hid)).dot(weights_out)
    layer_out_error = np.sum((prediction - true_prediction) ** 2)
    if epoch == 1 or epoch % 10 == 0:
        print(f"Эпоха {epoch}, сумма квадратов ошибок = {layer_out_error:.4f}")

for x, pred, target in zip(inp, prediction, true_prediction):
    print(f"{x}  Прогноз: {pred[0]:.2f}, ответ: {target[0]}")
