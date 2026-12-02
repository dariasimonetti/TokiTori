
import sys
import platform
from importlib.metadata import version

import torch
import numpy as np
import gymnasium
import stable_baselines3
import pygame
import pandas
import matplotlib
import tensorboard
import pytest


def main():
    print("=" * 60)
    print("TOKI TORI AI - ENVIRONMENT CHECK")
    print("=" * 60)

    print("\n[1] System information")
    print(f"OS: {platform.platform()}")
    print(f"Python: {platform.python_version()}")
    print(f"Python executable: {sys.executable}")

    print("\n[2] Installed libraries")

    packages = [
        "torch",
        "numpy",
        "gymnasium",
        "stable-baselines3",
        "pygame",
        "pandas",
        "matplotlib",
        "tensorboard",
        "pytest",
    ]

    for package in packages:
        print(f"{package}: {version(package)}")

    print("\n[3] CPU and NumPy test")

    array = np.array([1.0, 2.0, 3.0])
    tensor = torch.from_numpy(array)

    assert tensor.sum().item() == 6.0

    print("NumPy - PyTorch interoperability: OK")

    print("\n[4] GPU information")
    print(f"CUDA available: {torch.cuda.is_available()}")
    print(f"PyTorch CUDA version: {torch.version.cuda}")

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA is not available")

    print(f"GPU: {torch.cuda.get_device_name(0)}")
    print(
        f"Compute capability: "
        f"{torch.cuda.get_device_capability(0)}"
    )

    properties = torch.cuda.get_device_properties(0)
    vram = properties.total_memory / (1024 ** 3)

    print(f"Total VRAM: {vram:.2f} GiB")

    print("\n[5] GPU computation test")

    x = torch.rand((1000, 1000), device="cuda")
    y = x @ x

    torch.cuda.synchronize()

    assert y.is_cuda
    assert y.shape == (1000, 1000)
    assert torch.isfinite(y).all().item()

    print(f"Result device: {y.device}")
    print("GPU computation: OK")

    print("\n[6] Gymnasium test")

    env = gymnasium.make("CartPole-v1")

    try:
        observation, info = env.reset(seed=42)
        action = env.action_space.sample()

        observation, reward, terminated, truncated, info = (
            env.step(action)
        )

        print(f"Observation shape: {observation.shape}")
        print(f"Action space: {env.action_space}")
        print("Gymnasium interaction: OK")

    finally:
        env.close()

    print("\n" + "=" * 60)
    print("ALL ENVIRONMENT CHECKS PASSED")
    print("=" * 60)


if __name__ == "__main__":
    main()
