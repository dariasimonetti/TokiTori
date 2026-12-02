\# Toki Tori AI



A university Artificial Intelligence project investigating hierarchical reinforcement learning in a simplified Toki Tori-inspired puzzle environment.



\## Project overview



The project combines Proximal Policy Optimization (PPO) with a Small Language Model (SLM) to investigate whether high-level strategic guidance can improve an agent's performance in puzzle-solving tasks.



\## Architecture



\- \*\*Environment:\*\* a custom discrete 2D grid-based environment inspired by Toki Tori.

\- \*\*Low-level agent:\*\* PPO, responsible for primitive action selection.

\- \*\*High-level agent:\*\* a pretrained SLM, responsible for strategic subgoal generation.

\- \*\*Integration layer:\*\* converts structured subgoals into numerical representations for the PPO agent.



The SLM does not directly select primitive actions or define rewards.



\## Experimental objectives



\- Develop a simplified puzzle environment with progressively increasing difficulty.

\- Implement a random agent and a standalone PPO baseline.

\- Integrate an SLM for high-level subgoal generation.

\- Compare standalone PPO with the hierarchical PPO-SLM architecture.

\- Evaluate performance and generalization on training and unseen level configurations.



\## Technologies



\- Python 3.11

\- Conda

\- PyTorch

\- Gymnasium

\- Stable-Baselines3

\- Git and GitHub



\## Project status



Phase 0 — Development environment and repository setup.



\## Author



Daria Simonetti

