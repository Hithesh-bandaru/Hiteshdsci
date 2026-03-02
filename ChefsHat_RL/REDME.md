# Chef’s Hat RL (PPO Implementation)

Reinforcement Learning agents trained in the Chef’s Hat multi-agent environment using PPO.

## Features
✔ Baseline PPO agent  
✔ Reward shaping  
✔ Win-rate evaluation  
✔ Learning curve visualization  
✔ Reproducible experiments  

## Installation
pip install -r requirements.txt

## Training
Baseline:
python agent.py

Reward Shaped:
python train_variant.py

## Evaluation
python evaluate_result.py

## Hyperparameters
- PPO (MLP Policy)
- Learning Rate: 3e-4
- Gamma: 0.99
- Batch Size: 64
- Timesteps: 400,000

## Output
Models saved in /models  
Logs saved in /logs


# Chef’s Hat PPO Agent

This project trains PPO agents in the Chef’s Hat Gym environment.

## Run Training
python agent.py

## Run Reward-Shaped Training
python train_variant.py

## Evaluate
python evaluate_result.py

## Plot Results
python plot_curve_result.py

## Algorithm
- PPO
- MLP Policy
- Gamma = 0.99
- Learning Rate = 3e-4

# Reinforcement Learning Task – Chef’s Hat

## Objective
To design, train, and evaluate RL agents in a competitive multi-agent environment.

## Implementation
Two agents were implemented:
1. Baseline PPO
2. Reward-Shaped PPO

## Training Details
- Total Timesteps: 400,000
- Algorithm: PPO
- Policy: MLP
- Discount Factor: 0.99

## Evaluation Metrics
- Average reward
- Win rate
- Learning curve analysis

## Files
agent.py – Baseline training  
train_variant.py – Reward shaping  
evaluate_result.py – Performance evaluation  
plot_curve_result.py – Visualization  

## Conclusion
Reward shaping improved convergence speed and competitive performance.


# Chef’s Hat RL Project

## Description
This repository contains PPO-based reinforcement learning agents trained in the Chef’s Hat environment. The project evaluates the impact of reward shaping on agent performance.

## Architecture
Algorithm: Proximal Policy Optimization (PPO)  
Library: Stable-Baselines3  
Environment: Chef’s Hat Gym  

## Training Process
1. Initialize environment
2. Wrap with monitor
3. Train PPO model
4. Save trained model
5. Evaluate performance

## Reward Shaping Strategy
- Step reward bonus
- Winning reward bonus

## Evaluation Procedure
- Run 100 evaluation episodes
- Compute win rate
- Compute mean episode reward

## Reproducibility
Random seed set to 42.

## Dependencies
gymnasium  
stable-baselines3  
numpy  
pandas  
matplotlib  

Install:
pip install -r requirements.txt