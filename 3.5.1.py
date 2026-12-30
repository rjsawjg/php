import numpy as np


def sigmoid(x):
    return 1 / (1 + np.exp(-x))


def sigmoid_deriv(y):
    return y * (1 - y)


def relu(x):
    return np.maximum(0, x)


def relu_deriv(y):
    return y > 0


# Таблица истинности XOR
x = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y = np.array([[0], [1], [1], [0]])

learning_rate = 0.1
num_epochs = 10000
hidden_size = 4


def train(activation, derivative, seed):
    rng = np.random.default_rng(seed)
    weights_hid = rng.uniform(-1, 1, (2, hidden_size))
    weights_out = rng.uniform(-1, 1, (hidden_size, 1))
    bias_hid = np.zeros(hidden_size)
    bias_out = np.zeros(1)
    first_epoch = None

    for epoch in range(num_epochs + 1):
        layer_hid = activation(x.dot(weights_hid) + bias_hid)
        layer_out = sigmoid(layer_hid.dot(weights_out) + bias_out)
        mse = np.mean((layer_out - y) ** 2)

        if first_epoch is None and mse < 0.01:
            first_epoch = epoch
        if epoch == num_epochs:
            break

        layer_out_delta = (layer_out - y) * sigmoid_deriv(layer_out)
        layer_hid_delta = layer_out_delta.dot(weights_out.T) * derivative(layer_hid)

        weights_out -= learning_rate * layer_hid.T.dot(layer_out_delta)
        weights_hid -= learning_rate * x.T.dot(layer_hid_delta)
        bias_out -= learning_rate * layer_out_delta.sum(axis=0)
        bias_hid -= learning_rate * layer_hid_delta.sum(axis=0)

    accuracy = np.mean((layer_out >= 0.5) == y) * 100
    return accuracy, mse, first_epoch, layer_out


# Меняю только функцию скрытого слоя, на выходе оставляю sigmoid.
functions = [
    ("sigmoid", sigmoid, sigmoid_deriv),
    ("ReLU", relu, relu_deriv)
]

print("Средние результаты за 10 запусков на четырёх парах XOR")
print("Функция    Точность      MSE     MSE < 0,01    Эпох до порога")
predictions = {}
for name, activation, derivative in functions:
    results = [train(activation, derivative, seed) for seed in range(1, 11)]
    accuracy = np.mean([r[0] for r in results])
    mse = np.mean([r[1] for r in results])

    # Число эпох усредняю только по запускам, где MSE опустилась ниже 0,01.
    epochs = [r[2] for r in results if r[2] is not None]
    avg_epoch = round(np.mean(epochs)) if epochs else "-"
    print(f"{name:<8}   {accuracy:6.2f}%    {mse:.5f}     {len(epochs):2}/10          {avg_epoch}")

    predictions[name] = results[0][3].ravel()

print("\nПрогнозы при seed = 1")
print("Вход    Ответ   sigmoid    ReLU")
for i, pair in enumerate(x):
    print(f"{pair.astype(int)}     {y[i, 0]}     {predictions['sigmoid'][i]:.4f}   "
          f"{predictions['ReLU'][i]:.4f}")

# С ReLU ошибка опустилась ниже 0,01 за 798 эпох в среднем, но только в 6 запусках.
# С sigmoid понадобилось 5574 эпохи, зато все 10 раз сеть правильно решила XOR.
# Из этих двух функций я бы выбрал sigmoid.
