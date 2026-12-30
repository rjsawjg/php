import numpy as np


def sigmoid(x):
    return 1 / (1 + np.exp(-x))


def sigmoid_deriv(y):
    return y * (1 - y)


# Таблица истинности XOR
x = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y = np.array([[0], [1], [1], [0]])

learning_rate = 0.1
num_epochs = 10000


def train(hidden_size, seed):
    rng = np.random.default_rng(seed)
    weights_hid = rng.uniform(-1, 1, (2, hidden_size))
    weights_out = rng.uniform(-1, 1, (hidden_size, 1))
    bias_hid = np.zeros(hidden_size)
    bias_out = np.zeros(1)
    first_epoch = None

    for epoch in range(num_epochs + 1):
        layer_hid = sigmoid(x.dot(weights_hid) + bias_hid)
        layer_out = sigmoid(layer_hid.dot(weights_out) + bias_out)
        mse = np.mean((layer_out - y) ** 2)

        if first_epoch is None and mse < 0.01:
            first_epoch = epoch
        if epoch == num_epochs:
            break

        layer_out_delta = (layer_out - y) * sigmoid_deriv(layer_out)
        layer_hid_delta = layer_out_delta.dot(weights_out.T) * sigmoid_deriv(layer_hid)

        weights_out -= learning_rate * layer_hid.T.dot(layer_out_delta)
        weights_hid -= learning_rate * x.T.dot(layer_hid_delta)
        bias_out -= learning_rate * layer_out_delta.sum(axis=0)
        bias_hid -= learning_rate * layer_hid_delta.sum(axis=0)

    accuracy = np.mean((layer_out >= 0.5) == y) * 100
    return accuracy, mse, first_epoch


print("Средние результаты за 10 запусков на четырёх парах XOR")
print("Нейроны    Точность      MSE     MSE < 0,01    Эпох до порога")
for size in [1, 2, 4, 8, 16]:
    results = [train(size, seed) for seed in range(1, 11)]
    accuracy = np.mean([r[0] for r in results])
    mse = np.mean([r[1] for r in results])

    # Число эпох усредняю только по запускам, где MSE опустилась ниже 0,01.
    epochs = [r[2] for r in results if r[2] is not None]
    avg_epoch = round(np.mean(epochs)) if epochs else "-"
    print(f"{size:<8}   {accuracy:6.2f}%    {mse:.5f}     {len(epochs):2}/10          {avg_epoch}")

# С одним нейроном получил в среднем 67,5% правильных ответов, с двумя 92,5%.
# С 4, 8 и 16 нейронами точность составила 100% во всех запусках.
# Для XOR мне хватило 4 нейронов. С 16 ошибка стала ниже 0,01 за меньшее
# число эпох (3915 вместо 5574), но точность уже не изменилась.
