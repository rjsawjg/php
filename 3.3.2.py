from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlretrieve

import numpy as np


def relu(x):
    return np.maximum(0, x)


def reluderiv(x):
    return x > 0


def load_mnist():
    # Скачиваю архив Keras только при первом запуске.
    path = Path.home() / ".keras" / "datasets" / "mnist.npz"
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        url = "https://storage.googleapis.com/tensorflow/tf-keras-datasets/mnist.npz"
        with TemporaryDirectory(dir=path.parent) as folder:
            temp = Path(folder) / "mnist.npz"
            urlretrieve(url, temp)
            temp.replace(path)

    with np.load(path) as data:
        train_images = data["x_train"][:1000].reshape(-1, 784).astype(np.float32) / 255
        train_labels = data["y_train"][:1000]
        test_images = data["x_test"].reshape(-1, 784).astype(np.float32) / 255
        test_labels = data["y_test"]
    return train_images, train_labels, test_images, test_labels


def accuracy(images, labels, weights_hid, weights_out):
    layer_hid = relu(images.dot(weights_hid))
    prediction = layer_hid.dot(weights_out).argmax(axis=1)
    return np.mean(prediction == labels) * 100


train_images, train_labels, test_images, test_labels = load_mnist()
one_hot_labels = np.eye(10, dtype=np.float32)[train_labels]

learning_rate = 0.01
num_epochs = 100


def train(hidden_size, seed):
    rng = np.random.default_rng(seed)
    weights_hid = rng.uniform(-0.1, 0.1, (784, hidden_size)).astype(np.float32)
    weights_out = rng.uniform(-0.1, 0.1, (hidden_size, 10)).astype(np.float32)

    for epoch in range(1, num_epochs + 1):
        for i in range(len(train_images)):
            layer_in = train_images[i:i + 1]
            layer_hid = relu(layer_in.dot(weights_hid))
            layer_out = layer_hid.dot(weights_out)

            layer_out_delta = layer_out - one_hot_labels[i:i + 1]
            layer_hid_delta = layer_out_delta.dot(weights_out.T) * reluderiv(layer_hid)

            weights_out -= learning_rate * layer_hid.T.dot(layer_out_delta)
            weights_hid -= learning_rate * layer_in.T.dot(layer_hid_delta)

    train_acc = accuracy(train_images, train_labels, weights_hid, weights_out)
    test_acc = accuracy(test_images, test_labels, weights_hid, weights_out)
    return train_acc, test_acc


# Для каждого размера слоя усредняю точность по трём запускам.
print("Нейронов    Обучение      Тест")
for hidden_size in [5, 10, 25, 50, 100]:
    results = [train(hidden_size, seed) for seed in [2, 3, 4]]
    train_acc, test_acc = np.mean(results, axis=0)
    print(f"{hidden_size:8}    {train_acc:7.2f}%   {test_acc:6.2f}%")

# С 5 нейронами на тесте получил в среднем 47,32%, с 25 уже 82,73%.
# При увеличении слоя с 50 до 100 нейронов на обучении точность выросла
# всего с 99,90% до 100%, а на тесте с 84,78% до 87,33%.
# Из проверенных вариантов лучше всего сработал слой из 100 нейронов.
