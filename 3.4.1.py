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
hidden_size = 50
dropout = 0.5

rng = np.random.default_rng(2)
weights_hid = rng.uniform(-0.1, 0.1, (784, hidden_size)).astype(np.float32)
weights_out = rng.uniform(-0.1, 0.1, (hidden_size, 10)).astype(np.float32)

for epoch in range(1, num_epochs + 1):
    for i in range(len(train_images)):
        layer_in = train_images[i:i + 1]
        layer_hid = relu(layer_in.dot(weights_hid))
        # Одну и ту же маску использую в прямом и обратном проходах.
        mask = (rng.random(layer_hid.shape) >= dropout).astype(np.float32)
        mask /= 1 - dropout
        layer_hid *= mask
        layer_out = layer_hid.dot(weights_out)

        layer_out_delta = layer_out - one_hot_labels[i:i + 1]
        layer_hid_delta = layer_out_delta.dot(weights_out.T) * reluderiv(layer_hid) * mask

        weights_out -= learning_rate * layer_hid.T.dot(layer_out_delta)
        weights_hid -= learning_rate * layer_in.T.dot(layer_hid_delta)

    if epoch == 1 or epoch % 10 == 0:
        train_acc = accuracy(train_images, train_labels, weights_hid, weights_out)
        print(f"Эпоха {epoch}, точность на обучении: {train_acc:.2f}%")

test_acc = accuracy(test_images, test_labels, weights_hid, weights_out)
print(f"Точность на тесте: {test_acc:.2f}%")

# При отсеве 50% получил 98,90% на обучении и 82,64% на тесте.
# В прошлой работе с теми же начальными весами без отсева на тесте было 84,22%.
