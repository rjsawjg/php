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
        images = data["x_train"][:3000].reshape(-1, 784).astype(np.float32) / 255
        labels = data["y_train"][:3000]
        test_images = data["x_test"].reshape(-1, 784).astype(np.float32) / 255
        test_labels = data["y_test"]
    return images, labels, test_images, test_labels


def accuracy(images, labels, weights_hid, weights_out):
    layer_hid = relu(images.dot(weights_hid))
    prediction = layer_hid.dot(weights_out).argmax(axis=1)
    return np.mean(prediction == labels) * 100


images, labels, test_images, test_labels = load_mnist()
# Первую тысячу оставил для обучения, следующие 2000 взял для проверки.
train_images, train_labels = images[:1000], labels[:1000]
val_images, val_labels = images[1000:], labels[1000:]
one_hot_labels = np.eye(10, dtype=np.float32)[train_labels]

learning_rate = 0.01
num_epochs = 100
hidden_size = 50


def train(dropout):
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

    return weights_hid, weights_out


# Точность считаю с включёнными нейронами на обеих выборках.
print("Отсев    Обучение   Проверка")
best_acc = -1
for dropout in [0, 0.1, 0.25, 0.5, 0.7]:
    weights = train(dropout)
    train_acc = accuracy(train_images, train_labels, *weights)
    val_acc = accuracy(val_images, val_labels, *weights)
    print(f"{dropout:5.0%}    {train_acc:6.2f}%    {val_acc:6.2f}%")
    if val_acc > best_acc:
        best_acc = val_acc
        best_dropout = dropout
        best_weights = weights

test_acc = accuracy(test_images, test_labels, *best_weights)
print(f"Отсев {best_dropout:.0%}, точность на тесте: {test_acc:.2f}%")

# Без отсева и при 50% на проверке получил одинаковые 84,90%.
# Лучший результат в этом запуске дал отсев 70%. На обучении точность
# снизилась с 99,90% до 98,20%, зато на проверке выросла до 87,20%.
