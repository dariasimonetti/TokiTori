# Toki Tori AI



A university Artificial Intelligence project investigating hierarchical reinforcement learning in a simplified Toki Tori-inspired puzzle environment.



## Project overview



The project combines Proximal Policy Optimization (PPO) with a Small Language Model (SLM) to investigate whether high-level strategic guidance can improve an agent's performance in puzzle-solving tasks.



## Architecture



- **Environment:** a custom discrete 2D grid-based environment inspired by Toki Tori.

- **Low-level agent:** PPO, responsible for primitive action selection.

- **High-level agent:** a pretrained SLM, responsible for strategic subgoal generation.

- **Integration layer:** converts structured subgoals into numerical representations for the PPO agent.



The SLM does not directly select primitive actions or define rewards.



## Experimental objectives



- Develop a simplified puzzle environment with progressively increasing difficulty.

- Implement a random agent and a standalone PPO baseline.

- Integrate an SLM for high-level subgoal generation.

- Compare standalone PPO with the hierarchical PPO-SLM architecture.

- Evaluate performance and generalization on training and unseen level configurations.



## Technologies



- Python 3.11

- Conda

- PyTorch

- Gymnasium

- Stable-Baselines3

- Git and GitHub



## Development environment



The project is currently developed and tested on Windows using the following hardware:



- CPU: Intel Core i7-12700H

- RAM: 16 GB

- GPU: NVIDIA GeForce RTX 3060 Laptop GPU (6 GB VRAM)



### Environment setup



Run the following commands from the project root:



```

conda env create -f environment.yml

conda activate toki-tori-ai

```



The environment uses Python 3.11 and PyTorch with CUDA 12.8 support.



The current dependency configuration targets Windows systems with a compatible NVIDIA GPU.



### Environment verification



To verify the installed libraries, CPU and GPU computation, and Gymnasium integration:



```

python scripts/check\_environment.py

```



To verify that PPO training and evaluation work correctly:



```

python scripts/smoke\_test\_ppo.py

```



The PPO smoke test uses CartPole-v1 and is intended to validate the development environment, not to evaluate the performance of the final Toki Tori agent.



## Project status

- Phase 0 — Development environment and repository setup: Completed.
- Phase 1 — Environment design and implementation: Next.



## Author



Daria Simonetti

