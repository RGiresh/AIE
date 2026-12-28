target = 4.0
w = 0.0
lr = 0.1

for step in range(20):
    # Calculate the prediction
    pred = w

    # Calculate the loss (mean squared error)
    loss = (pred - target) ** 2

    # Calculate the gradient of the loss with respect to w
    grad = 2 * (pred - target)

    # Update the weight using gradient descent
    w -= lr * grad

    print(f"Step {step}: w={w:.4f}, loss={loss:.4f}")