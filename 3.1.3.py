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
layer_hid_size = 6
layer_out_size = len(true_prediction[0])

rng = np.random.default_rng(42)
weights_hid = rng.uniform(-1, 1, (layer_in_size, layer_hid_size))
weights_out = rng.uniform(-1, 1, (layer_hid_size, layer_out_size))

# Веса первого слоя и выхода оставил как во втором задании.
weights_hid_2 = rng.uniform(-1, 1, (layer_hid_size, layer_hid_size))

prediction_hid = relu(inp[0].dot(weights_hid))
prediction_hid_2 = relu(prediction_hid.dot(weights_hid_2))

prediction_1 = prediction_hid.dot(weights_out)
prediction_2 = prediction_hid_2.dot(weights_out)

print("Первый скрытый слой:", prediction_hid.round(2))
print("Второй скрытый слой:", prediction_hid_2.round(2))
print(f"Прогноз с одним слоем: {prediction_1[0]:.2f}")
print(f"Прогноз с двумя слоями: {prediction_2[0]:.2f}")
print("Правильный ответ:", true_prediction[0, 0])

# На втором слое ReLU обнулила три значения из шести.
# Прогноз стал ближе к 10, но остался отрицательным из-за весов на выходе.
# Веса случайные, поэтому по одному примеру судить о пользе второго слоя нельзя.
