import numpy as np


def sigmoid(x):
    return 1 / (1 + np.exp(-x))


def sigmoid_deriv(y):
    return y * (1 - y)


def softmax(x):
    # Вычитаю максимум каждой строки, чтобы экспонента не переполнялась.
    exp = np.exp(x - np.max(x, axis=1, keepdims=True))
    return exp / np.sum(exp, axis=1, keepdims=True)


def predict(inp):
    layer_hid = sigmoid(inp.dot(weights_hid))
    return softmax(layer_hid.dot(weights_out))


x = np.array([
    [0, 0, 0, 0],  # 0
    [0, 0, 0, 1],  # 1
    [0, 0, 1, 0],  # 2
    [0, 0, 1, 1],  # 3
    [0, 1, 0, 0],  # 4
    [0, 1, 0, 1],  # 5
    [0, 1, 1, 0],  # 6
    [0, 1, 1, 1],  # 7
    [1, 0, 0, 0],  # 8
    [1, 0, 0, 1],  # 9
])
new_inputs = np.array([
    [1, 0, 1, 0],  # 10
    [1, 0, 1, 1],  # 11
    [1, 1, 0, 0],  # 12
    [1, 1, 0, 1],  # 13
    [1, 1, 1, 0],  # 14
    [1, 1, 1, 1],  # 15
])
all_inputs = np.vstack((x, new_inputs))

# Пока у сети 10 выходов, обучаю её на числах от 0 до 9.
y = np.eye(10)

hidden_size = 15
learning_rate = 0.1
num_epochs = 10000

rng = np.random.default_rng(1)
weights_hid = rng.uniform(-1, 1, (x.shape[1], hidden_size))
weights_out = rng.uniform(-1, 1, (hidden_size, y.shape[1]))

for epoch in range(num_epochs):
    layer_hid = sigmoid(x.dot(weights_hid))
    layer_out = softmax(layer_hid.dot(weights_out))

    # Градиент средней кросс-энтропии для выхода с softmax.
    layer_out_delta = (layer_out - y) / len(x)
    layer_hid_delta = layer_out_delta.dot(weights_out.T) * sigmoid_deriv(layer_hid)

    weights_out -= learning_rate * layer_hid.T.dot(layer_out_delta)
    weights_hid -= learning_rate * x.T.dot(layer_hid_delta)

predictions = predict(all_inputs).argmax(axis=1)
print("Двоичный код    Число    Прогноз")
for number, bits in enumerate(all_inputs):
    print(f"{bits}       {number:2}       {predictions[number]:2}")

# Добавил шесть входов, но сеть всё ещё выбирает только из 10 классов.
# Чтобы получить ответы от 10 до 15, нужно расширить выходной слой.
