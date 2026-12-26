import torch
import torchvision
from torchvision import transforms, datasets
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim

class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(28 * 28, 64)
        self.fc2 = nn.Linear(64, 64)
        self.fc3 = nn.Linear(64, 64)
        self.fc4 = nn.Linear(64, 10)

    def forward(self, x):
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        x = F.relu(self.fc3(x))
        x = self.fc4(x)

        return F.log_softmax(x, dim=1)  # we want probability distribution
        # usually softmax best choice for multiclass
        # the output is a batch of tensors
        # dim=0 distribute across batches while
        # dim=1 distribute across classes


if __name__ == '__main__':
    train_transform = transforms.Compose([transforms.ToTensor()])
    train = datasets.MNIST("", train=True, download=True, transform=train_transform)

    test = datasets.MNIST("", train=False, download=True, transform=train_transform)

    trainset = torch.utils.data.DataLoader(train, batch_size=15, shuffle=True)
    testset = torch.utils.data.DataLoader(test, batch_size=15, shuffle=True)

    total = 0
    counter_dict = {k: 0 for k in range(10)}

    for data in trainset:
        Xs, ys = data
        for y in ys:
            counter_dict[int(y)] += 1

    print(counter_dict)
    total = sum(counter_dict.values())
    print([100 * x / total for x in counter_dict.values()])
    X = torch.rand((28, 28))


    net = Net()
    # Not all the parameters needs always to be optimized
    # for example we can think of freezing some layers (Transfer Learning)
    # For learning rate we can decay it considering a large initial learning rate that
    # decrease over time
    optimizer = optim.Adam(net.parameters(), lr=0.001)
    EPOCHS = 3  # 3 full -pass through data

    for epoch in range(EPOCHS):
        for data in trainset:
            # data is a batch of featuresets and labels
            X, y = data
            net.zero_grad()
            output = net(X.view(-1, 28 * 28))

            loss = F.nll_loss(output, y)
            loss.backward()
            optimizer.step()
        print(f"epoch {epoch}: loss = {loss}")

    correct = 0
    total = 0

    with torch.no_grad():
        for data in testset:
            X, y = data
            output = net(X.view(-1, 784))

            for idx, i in enumerate(output):
                if torch.argmax(i) == y[idx]:
                    correct += 1
                total += 1
    #             if total == 10:
    #                 break

    #         if total == 10:
    #             break

    print(f"Accuracy: {round(correct / total, 3)}")

    for idx in range(10):
        plt.imshow(X[idx].view([28, 28]))
        plt.show()
        print(f"actual {y[idx]}, predicted {torch.argmax(net(X[idx].view(-1, 28 * 28)))}")
