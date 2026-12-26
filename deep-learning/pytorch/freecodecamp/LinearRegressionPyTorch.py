import numpy as np
import torch


class LinearRegression():

    def __init__(self, n_in, n_out):
        self.w = torch.randn(n_in, n_out, requires_grad = True)
        self.b = torch.randn(n_out, requires_grad=True)
        pass

    def __call__(self, x, *args, **kwargs):
        return x @ self.w + self.b

    def train(self, inputs, targets, n_epochs=100, lr=1e-5,  verbose=False):
        for i in range(n_epochs):
            preds = self(inputs)
            loss = MSE(preds, targets)
            if verbose:
                print(f"Epoch [{i+1}/{n_epochs}]: loss = {loss}")
            loss.backward()
            with torch.no_grad():
                self.w -= self.w.grad * lr
                self.b -= self.b.grad * lr
                self.w.grad.zero_()
                self.b.grad.zero_()

MSE = lambda t1, t2: torch.sum((t1-t2)**2)/t1.numel()


if __name__ == '__main__':
    # Input (temp, rainfall, humidity)
    inputs = np.array([[73, 67, 43],
                       [91, 88, 64],
                       [87, 134, 58],
                       [102, 43, 37],
                       [69, 96, 70]], dtype='float32')

    # Targets (apples, oranges)
    targets = np.array([[56, 70],
                        [81, 101],
                        [119, 133],
                        [22, 37],
                        [103, 119]], dtype='float32')

    inputs = torch.from_numpy(inputs)
    targets = torch.from_numpy(targets)

    model = LinearRegression(3, 2)
    model.train(inputs, targets, verbose=True, lr=1e-4)
