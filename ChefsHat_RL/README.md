
# Task 2 – Reinforcement Learning (Chef's Hat Gym)

## Assignment Variant
Sparse / Delayed Reward Variant (Student ID mod 7 = 2)

## Overview
This project investigates sparse and delayed rewards in the Chef’s Hat Gym environment.
A PPO agent is trained using terminal rewards and compared against a reward-shaped variant.

## Requirements
- Python 3.9+
- Install Chef's Hat Gym from official GitHub repository

## Installation
```bash
git clone https://github.com/pablovin/ChefsHatGYM.git
cd ChefsHatGYM
pip install -e .
pip install stable-baselines3 gymnasium matplotlib
```

## Running Experiments
```bash
python baseline.py
python train_shaped.py
python evaluate_result.py
```

## Experiments Conducted
- Baseline PPO with terminal rewards only
- Reward-shaped PPO with intermediate survival rewards

## Results Interpretation
Compare learning curves and mean episodic rewards to assess the impact of reward shaping.
