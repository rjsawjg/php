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


x = np.array([[int(bit) for bit in f"{n:04b}"] for n in range(16)])
y = np.eye(16)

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

# Проверяю все комбинации в другом порядке.
inputs = rng.permutation(x)
expected = inputs.dot([8, 4, 2, 1])
probabilities = predict(inputs)
predictions = probabilities.argmax(axis=1)

print("Двоичный код    Ответ    Прогноз")
for bits, answer, number in zip(inputs, expected, predictions):
    print(f"{bits}       {answer:2}       {number:2}")

correct = np.sum(predictions == expected)
print(f"Правильных ответов: {correct} из {len(inputs)}")
print(f"Точность: {correct / len(inputs):.2%}")

np.testing.assert_allclose(probabilities.sum(axis=1), 1)
np.testing.assert_array_equal(predictions, expected)

# Получил 16 правильных ответов из 16. Оставил 15 скрытых нейронов,
# sigmoid, шаг 0,1 и 10 000 эпох. Все варианты входа участвовали в обучении.
