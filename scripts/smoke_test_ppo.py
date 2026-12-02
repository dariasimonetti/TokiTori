
import gymnasium as gym

from stable_baselines3 import PPO
from stable_baselines3.common.evaluation import evaluate_policy
from stable_baselines3.common.monitor import Monitor


def main():
    print("=" * 60)
    print("TOKI TORI AI - PPO SMOKE TEST")
    print("=" * 60)

    train_env = Monitor(gym.make("CartPole-v1"))
    eval_env = Monitor(gym.make("CartPole-v1"))

    try:
        model = PPO(
            policy="MlpPolicy",
            env=train_env,
            device="cpu",
            n_steps=256,
            batch_size=64,
            seed=42,
            verbose=1,
        )

        print("\nStarting PPO training...")

        model.learn(total_timesteps=1024)

        print("\nTraining completed successfully.")

        print("\nEvaluating the agent...")

        mean_reward, std_reward = evaluate_policy(
            model,
            eval_env,
            n_eval_episodes=5,
            deterministic=True,
        )

        print(f"Mean reward: {mean_reward:.2f}")
        print(f"Reward standard deviation: {std_reward:.2f}")

        print("\n" + "=" * 60)
        print("PPO SMOKE TEST PASSED")
        print("=" * 60)

    finally:
        train_env.close()
        eval_env.close()


if __name__ == "__main__":
    main()
