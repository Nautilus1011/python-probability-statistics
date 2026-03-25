import time

import torch


def main() -> None:
    print("PyTorch version:", torch.__version__)
    print("CUDA available:", torch.cuda.is_available())

    if torch.cuda.is_available():
        print("CUDA device count:", torch.cuda.device_count())
        print("CUDA device name:", torch.cuda.get_device_name(0))
        print("CUDA capability:", torch.cuda.get_device_capability(0))

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("Using device:", device)

    # ダミーデータでの簡単な線形回帰
    torch.manual_seed(0)
    x = torch.randn(100, 1, device=device)
    y = 3 * x + 2 + 0.1 * torch.randn(100, 1, device=device)

    model = torch.nn.Linear(1, 1).to(device)
    optimizer = torch.optim.SGD(model.parameters(), lr=0.1)
    loss_fn = torch.nn.MSELoss()

    start = time.time()
    for epoch in range(50):
        optimizer.zero_grad()
        pred = model(x)
        loss = loss_fn(pred, y)
        loss.backward()
        optimizer.step()

        if (epoch + 1) % 10 == 0:
            print(f"epoch={epoch+1:02d}, loss={loss.item():.6f}")

    elapsed = time.time() - start
    print("Training finished in {:.3f} sec".format(elapsed))
    print("Trained weight, bias:", list(model.parameters()))


if __name__ == "__main__":
    main()
