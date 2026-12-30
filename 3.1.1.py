import numpy as np


def relu(x):
    return np.maximum(0, x)


inp = np.array([
    [15, 10],
    [15, 15],
    [15, 20],
    [25, 10]
])
true_prediction = np.array([[10, 20, 15, 20]]).T

layer_in_size = len(inp[0])
layer_hid_size = 3
layer_out_size = len(true_prediction[0])

rng = np.random.default_rng(42)
weights_hid = rng.uniform(-1, 1, (layer_in_size, layer_hid_size))
weights_out = rng.uniform(-1, 1, (layer_hid_size, layer_out_size))

prediction_hid = relu(inp[0].dot(weights_hid))
prediction = prediction_hid.dot(weights_out)

print("Скрытый слой:", prediction_hid.round(2))
print(f"Прогноз: {prediction[0]:.2f}")
print("Правильный ответ:", true_prediction[0, 0])
