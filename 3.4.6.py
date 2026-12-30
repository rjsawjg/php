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

learning_rate = 0.3
num_epochs = 400


def train(hidden_size, seed):
    rng = np.random.default_rng(seed)
    weights_hid = rng.uniform(-0.1, 0.1, (784, hidden_size)).astype(np.float32)
    weights_out = rng.uniform(-0.1, 0.1, (hidden_size, 10)).astype(np.float32)

    for epoch in range(1, num_epochs + 1):
        layer_hid = relu(train_images.dot(weights_hid))
        layer_out = layer_hid.dot(weights_out)

        # Усредняю градиент по всем картинкам и меняю веса один раз за эпоху.
        layer_out_delta = (layer_out - one_hot_labels) / len(train_images)
        layer_hid_delta = layer_out_delta.dot(weights_out.T) * reluderiv(layer_hid)

        weights_out -= learning_rate * layer_hid.T.dot(layer_out_delta)
        weights_hid -= learning_rate * train_images.T.dot(layer_hid_delta)

    return weights_hid, weights_out


# Для каждого размера слоя сравниваю среднюю точность трёх запусков.
print("Нейронов    Обучение   Проверка")
best_acc = -1
for size in [10, 25, 50, 100, 150, 200]:
    models = [train(size, seed) for seed in [2, 3, 4]]
    train_acc = np.mean([accuracy(train_images, train_labels, *w) for w in models])
    val_acc = np.mean([accuracy(val_images, val_labels, *w) for w in models])
    print(f"{size:8}    {train_acc:6.2f}%    {val_acc:6.2f}%")
    if val_acc > best_acc:
        best_acc = val_acc
        best_size = size
        best_models = models

test_acc = np.mean([accuracy(test_images, test_labels, *w) for w in best_models])
print(f"Нейронов: {best_size}, средняя точность на тесте: {test_acc:.2f}%")

# С 10 нейронами на проверке получил в среднем 82,52%, со 100 уже 89,20%.
# Дальше точность немного снизилась. При шаге 0,3 и 400 эпохах
# из проверенных вариантов выбрал 100 нейронов.
