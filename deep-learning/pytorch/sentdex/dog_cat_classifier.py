import os
import cv2
import numpy as np
from tqdm import tqdm
import matplotlib.pyplot as plt
import pandas as pd
import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
from numpy.random import default_rng
import time
MODEL_NAME = f"model-{int(time.time())}"

REBUILD_DATA = False   # Preprocessing step, only one time
TEST_SIZE = 0.1
BATCH_SIZE = 100
EPOCHS = 6
LEARNING_RATE = 0.0001


class DogsVSCats():
    IMG_SIZE = 50
    CATS = "PetImages/Cat"
    DOGS = "PetImages/Dog"
    LABELS = {CATS: 0, DOGS: 1}

    training_data = []
    catcount = 0    # for balance reasons
    dogcount = 0

    def make_training_data(self):
        for label in self.LABELS:
            print(label)
            for f in tqdm(os.listdir(label)):
                try:
                    path = os.path.join(label, f)
                    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)    # color not useful
                    img = cv2.resize(img, (self.IMG_SIZE, self.IMG_SIZE))
                    self.training_data.append([np.array(img), np.eye(2)[self.LABELS[label]]])    # append image and label as one-hot vector

                    if label == self.CATS:
                        self.catcount += 1
                    if label == self.DOGS:
                        self.dogcount += 1
                except Exception as e:
                    print(str(e))

        np.random.shuffle(self.training_data)
        np.save("training_data.npy", self.training_data)
        print(f"CATS: {self.catcount}, DOGS: {self.dogcount}")



class Net(nn.Module):
    def __init__(self):
        super(Net, self).__init__()
        self.conv1 = nn.Conv2d(1, 32, 5)   # input 1, ooutput 32 convolutional features, kernel size of 5 (5x5 window)
        self.conv2 = nn.Conv2d(32, 64, 5)
        self.conv3 = nn.Conv2d(64, 128, 5)

        x = torch.randn(50, 50).view(-1, 1, 50, 50)
        self._to_linear = None
        self.convs(x)   # dumb forward pass to determine input of first fc layer

        self.fc1 = nn.Linear(self._to_linear, 512)
        self.fc2 = nn.Linear(512, 2)

    def convs(self, x):
        ''' sort of forward method, considering only conv layers '''
        x = F.max_pool2d(F.relu(self.conv1(x)), (2, 2))
        x = F.max_pool2d(F.relu(self.conv2(x)), (2, 2))
        x = F.max_pool2d(F.relu(self.conv3(x)), (2, 2))

        if self._to_linear is None:
            print(x[0].shape)
            self._to_linear = x[0].shape[0] * x[0].shape[1] * x[0].shape[2]     # x[0] since we consider view(-1... above in init method, so we can
                                                                                # pass batches of any size
        return x

    def forward(self, x):
        x = self.convs(x)
        x = x.view(-1, self._to_linear)
        x = F.relu(self.fc1(x))
        x = self.fc2(x)
        return F.softmax(x, dim=1)




def fwd_pass(X, y, train=False):
    if train:
        net.zero_grad()

    outputs = net(X)
    matches = [torch.argmax(i) == torch.argmax(j) for i,j in zip(outputs, y)]

    acc = matches.count(True)/len(matches)
    loss = loss_function(outputs, y)

    if train:
        loss.backward()
        optimizer.step()
    return acc, loss

def test(size=32):
    rng = default_rng()
    ind = rng.choice(len(X_test), size=size, replace=False)

    X, y = X_test[ind], y_test[ind]
    with torch.no_grad():
        val_acc, val_loss = fwd_pass(X.view(-1,1,50,50), y) # add to(device)

    return val_acc, val_loss

def train():

    with open("model.log", "a") as f:
        for epoch in range(EPOCHS):
            for i in tqdm(range(0, len(X_train), BATCH_SIZE)):
                X_batch = X_train[i:i+BATCH_SIZE].view(-1,1,50,50)#.to(device)
                y_batch = y_train[i:i + BATCH_SIZE]  # .to(device)

                acc, loss = fwd_pass(X_batch, y_batch, train=True)
                if i % 50 == 0:
                    val_acc, val_loss = test(size = 150)
                    f.write(f"{MODEL_NAME},{round(time.time(), 3)},{round(float(acc), 2)},{round(float(loss), 4)},{round(float(val_acc), 2)},{round(float(val_loss), 4)}\n")



if __name__ == '__main__':
    if REBUILD_DATA:
        dogsvscat = DogsVSCats()
        dogsvscat.make_training_data()

    training_data = np.load("training_data.npy", allow_pickle=True)
    net = Net()
    optimizer = optim.Adam(net.parameters(), lr=LEARNING_RATE, weight_decay=0.9)
    # optimizer = optim.SGD(net.parameters(), lr=LEARNING_RATE, momentum = 0.9)

    loss_function = nn.MSELoss()


    X = torch.Tensor([i[0] for i in training_data]).view(-1, 50, 50)
    X = X/255.0 # scale 0-1
    y = torch.Tensor([i[1] for i in training_data])

    test_size = int(len(X)*TEST_SIZE)

    X_train = X[:-test_size]
    y_train = y[:-test_size]

    X_test = X[-test_size:]
    y_test = y[-test_size:]

    print(f"Dimension of dataset {len(X)}: TRAIN={len(X_train)}, TEST={len(X_test)}")

    # training loop
    # for epoch in range(EPOCHS):
    #     for i in tqdm(range(0, len(X_train), BATCH_SIZE)):
    #         X_batch = X_train[i: i+BATCH_SIZE].view(-1, 1, 50, 50)
    #         y_batch = y_train[i: i+BATCH_SIZE]
    #
    #         net.zero_grad()
    #         # same as optimizer.zero_grad() if optimizer work an all parameters of the network (like in our case)
    #         # otherwise, if we have network with branched structures (multiple optimizers) we need to consider
    #         # the specific optimizer we are working
    #
    #         outputs = net(X_batch)
    #         loss = loss_function(outputs, y_batch)
    #         loss.backward()
    #         optimizer.step()
    #     print(loss)

    # correct = 0
    # total = 0
    # with torch.no_grad():
    #     for i in tqdm(range(len(X_test))):
    #         real_class = torch.argmax(y_test[i])
    #         net_out = net(X_test[i].view(-1, 1, 50, 50))[0]
    #         predicted_class = torch.argmax(net_out)
    #         if predicted_class == real_class:
    #             correct += 1
    #         total += 1
    #
    # print(f"Accuracy = {round(correct/total, 3)}")
    #
    d = {0: 'cat', 1: 'dog'}
    for idx in range(5, 10):
        plt.imshow(X_test[idx].view(50, 50), cmap='gray')
        plt.show()
        print(
            f"actual {d[int(torch.argmax(y[idx]))]}, predicted {d[int(torch.argmax(net(X[idx].view(-1, 1, 50, 50))))]}")

    train()
    df = pd.read_csv("model.log")
    df.columns = ["model", "timestamp", "accuracy", "loss", "val_accuracy", "val_loss"]

    by = 50
    df.loc[df.index[np.arange(len(df)) % by == 1], 'moving_avg_loss'] = df.loss.rolling(window=50).mean()
    df.loc[df.index[np.arange(len(df)) % by == 1], 'moving_avg_val_loss'] = df.val_loss.rolling(window=50).mean()

    x = df["moving_avg_loss"].dropna()
    x2 = df["moving_avg_val_loss"].dropna()

    plt.plot(range(len(x)), x)
    plt.plot(range(len(x)), x2)
    plt.show()

    by = 100
    df.loc[df.index[np.arange(len(df)) % by == 1], 'moving_avg_accuracy'] = df.accuracy.rolling(window=100).mean()
    df.loc[df.index[np.arange(len(df)) % by == 1], 'moving_avg_val_accuracy'] = df.val_accuracy.rolling(window=100).mean()

    x = df["moving_avg_accuracy"].dropna()
    x2 = df["moving_avg_val_accuracy"].dropna()

    plt.plot(range(len(x)), x)
    plt.plot(range(len(x2)), x2)
    plt.show()