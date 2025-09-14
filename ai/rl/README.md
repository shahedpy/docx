# 🎯 Reinforcement Learning

> A type of machine learning where agents learn optimal behavior through interaction with an environment by receiving rewards or penalties for their actions.

## 📋 Table of Contents

- [Introduction](#introduction)
- [Core Concepts](#core-concepts)
- [RL Framework](#rl-framework)
- [Types of RL](#types-of-rl)
- [Algorithms](#algorithms)
- [Deep Reinforcement Learning](#deep-reinforcement-learning)
- [Implementation](#implementation)
- [Applications](#applications)
- [Best Practices](#best-practices)
- [Resources](#resources)

## Introduction

Reinforcement Learning (RL) is a computational approach to learning from interaction. An RL agent learns to achieve goals in an uncertain, potentially complex environment by taking actions and receiving feedback in the form of rewards or penalties.

### Key Characteristics

- **Trial and Error Learning**: Learn through experimentation
- **Delayed Feedback**: Actions may have long-term consequences
- **Sequential Decision Making**: Decisions affect future states
- **Exploration vs Exploitation**: Balance between trying new actions and using known good actions
- **Goal-Oriented**: Maximize cumulative reward over time

## Core Concepts

### Agent-Environment Interaction

```
┌─────────┐    action     ┌─────────────┐
│  Agent  │──────────────►│ Environment │
│         │               │             │
│         │◄──────────────│             │
└─────────┘ state, reward └─────────────┘
```

### Fundamental Elements

- **Agent**: The learner and decision maker
- **Environment**: Everything the agent interacts with
- **State (s)**: Current situation of the agent
- **Action (a)**: What the agent can do
- **Reward (r)**: Feedback from the environment
- **Policy (π)**: Agent's strategy for choosing actions
- **Value Function**: Expected future reward from a state
- **Model**: Agent's representation of the environment

### The RL Problem

The agent's goal is to learn a policy π that maximizes the expected cumulative reward:

$$G_t = R_{t+1} + \gamma R_{t+2} + \gamma^2 R_{t+3} + ... = \sum_{k=0}^{\infty} \gamma^k R_{t+k+1}$$

Where γ (gamma) is the discount factor (0 ≤ γ ≤ 1).

## RL Framework

### Markov Decision Process (MDP)

An MDP is defined by:
- **S**: Set of states
- **A**: Set of actions
- **P**: Transition probabilities P(s'|s,a)
- **R**: Reward function R(s,a,s')
- **γ**: Discount factor

### Value Functions

**State Value Function:**
$$V^\pi(s) = E_\pi[G_t | S_t = s]$$

**Action Value Function (Q-function):**
$$Q^\pi(s,a) = E_\pi[G_t | S_t = s, A_t = a]$$

### Bellman Equations

**State Value:**
$$V^\pi(s) = \sum_a \pi(a|s) \sum_{s',r} p(s',r|s,a)[r + \gamma V^\pi(s')]$$

**Action Value:**
$$Q^\pi(s,a) = \sum_{s',r} p(s',r|s,a)[r + \gamma \sum_{a'} \pi(a'|s') Q^\pi(s',a')]$$

## Types of RL

### Model-Based vs Model-Free

**Model-Based RL:**
- Learns a model of the environment
- Uses the model for planning
- Examples: Dynamic Programming, Monte Carlo Tree Search

**Model-Free RL:**
- Learns directly from experience
- No explicit environment model
- Examples: Q-Learning, Policy Gradient

### On-Policy vs Off-Policy

**On-Policy:**
- Learns about the policy being used
- Examples: SARSA, Policy Gradient

**Off-Policy:**
- Learns about a different policy than the one being used
- Examples: Q-Learning, DQN

### Value-Based vs Policy-Based

**Value-Based:**
- Learn value functions
- Derive policy from values
- Examples: Q-Learning, DQN

**Policy-Based:**
- Learn policy directly
- Examples: REINFORCE, Actor-Critic

## Algorithms

### Temporal Difference Learning

**Q-Learning (Off-Policy):**
```python
def q_learning(env, episodes, alpha=0.1, gamma=0.99, epsilon=0.1):
    Q = defaultdict(lambda: defaultdict(float))
    
    for episode in range(episodes):
        state = env.reset()
        
        while not done:
            # Epsilon-greedy action selection
            if random.random() < epsilon:
                action = env.action_space.sample()
            else:
                action = max(Q[state], key=Q[state].get)
            
            next_state, reward, done, _ = env.step(action)
            
            # Q-Learning update
            best_next_action = max(Q[next_state], key=Q[next_state].get)
            Q[state][action] += alpha * (
                reward + gamma * Q[next_state][best_next_action] - Q[state][action]
            )
            
            state = next_state
    
    return Q
```

**SARSA (On-Policy):**
```python
def sarsa(env, episodes, alpha=0.1, gamma=0.99, epsilon=0.1):
    Q = defaultdict(lambda: defaultdict(float))
    
    for episode in range(episodes):
        state = env.reset()
        action = epsilon_greedy_action(Q, state, epsilon)
        
        while not done:
            next_state, reward, done, _ = env.step(action)
            next_action = epsilon_greedy_action(Q, next_state, epsilon)
            
            # SARSA update
            Q[state][action] += alpha * (
                reward + gamma * Q[next_state][next_action] - Q[state][action]
            )
            
            state, action = next_state, next_action
    
    return Q
```

### Policy Gradient Methods

**REINFORCE:**
```python
def reinforce(env, policy_network, episodes, gamma=0.99):
    optimizer = torch.optim.Adam(policy_network.parameters())
    
    for episode in range(episodes):
        states, actions, rewards = [], [], []
        state = env.reset()
        
        # Collect episode
        while not done:
            action_probs = policy_network(state)
            action = torch.multinomial(action_probs, 1)
            next_state, reward, done, _ = env.step(action.item())
            
            states.append(state)
            actions.append(action)
            rewards.append(reward)
            state = next_state
        
        # Calculate returns
        returns = calculate_returns(rewards, gamma)
        
        # Policy gradient update
        policy_loss = []
        for log_prob, G in zip(log_probs, returns):
            policy_loss.append(-log_prob * G)
        
        optimizer.zero_grad()
        policy_loss = torch.cat(policy_loss).sum()
        policy_loss.backward()
        optimizer.step()
```

### Actor-Critic Methods

**A3C (Asynchronous Advantage Actor-Critic):**
- Combines value-based and policy-based methods
- Actor learns policy, Critic learns value function
- Uses advantage function: A(s,a) = Q(s,a) - V(s)

## Deep Reinforcement Learning

### Deep Q-Networks (DQN)

**Key Innovations:**
- Neural networks for Q-function approximation
- Experience replay buffer
- Target network for stability
- Double DQN, Dueling DQN improvements

```python
class DQN(nn.Module):
    def __init__(self, state_size, action_size, hidden_size=64):
        super(DQN, self).__init__()
        self.fc1 = nn.Linear(state_size, hidden_size)
        self.fc2 = nn.Linear(hidden_size, hidden_size)
        self.fc3 = nn.Linear(hidden_size, action_size)
    
    def forward(self, x):
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        return self.fc3(x)

def train_dqn(env, episodes, batch_size=32, gamma=0.99):
    state_size = env.observation_space.shape[0]
    action_size = env.action_space.n
    
    q_network = DQN(state_size, action_size)
    target_network = DQN(state_size, action_size)
    optimizer = torch.optim.Adam(q_network.parameters())
    
    replay_buffer = ReplayBuffer(10000)
    
    for episode in range(episodes):
        state = env.reset()
        total_reward = 0
        
        while not done:
            # Epsilon-greedy action selection
            if random.random() < epsilon:
                action = env.action_space.sample()
            else:
                with torch.no_grad():
                    q_values = q_network(torch.FloatTensor(state))
                    action = q_values.argmax().item()
            
            next_state, reward, done, _ = env.step(action)
            replay_buffer.add(state, action, reward, next_state, done)
            
            # Training
            if len(replay_buffer) > batch_size:
                batch = replay_buffer.sample(batch_size)
                train_step(q_network, target_network, optimizer, batch, gamma)
            
            state = next_state
            total_reward += reward
        
        # Update target network
        if episode % 100 == 0:
            target_network.load_state_dict(q_network.state_dict())
```

### Advanced Algorithms

**Proximal Policy Optimization (PPO):**
- Stable policy optimization
- Clipped surrogate objective
- Popular for continuous control

**Soft Actor-Critic (SAC):**
- Off-policy algorithm
- Maximum entropy framework
- Good sample efficiency

**Deep Deterministic Policy Gradient (DDPG):**
- For continuous action spaces
- Actor-critic architecture
- Deterministic policy

## Implementation

### Environment Setup

```python
import gym
import torch
import numpy as np
from collections import deque, defaultdict

# Create environment
env = gym.make('CartPole-v1')
state_size = env.observation_space.shape[0]
action_size = env.action_space.n

# Initialize agent
agent = DQNAgent(state_size, action_size)
```

### Training Loop

```python
def train_agent(env, agent, episodes=1000):
    scores = deque(maxlen=100)
    
    for episode in range(episodes):
        state = env.reset()
        total_reward = 0
        
        while True:
            action = agent.act(state)
            next_state, reward, done, _ = env.step(action)
            agent.step(state, action, reward, next_state, done)
            
            state = next_state
            total_reward += reward
            
            if done:
                break
        
        scores.append(total_reward)
        
        if episode % 100 == 0:
            avg_score = np.mean(scores)
            print(f'Episode {episode}, Average Score: {avg_score}')
            
            if avg_score >= 195.0:
                print('Environment solved!')
                break
    
    return agent
```

### Hyperparameter Tuning

```python
hyperparams = {
    'learning_rate': [0.001, 0.0005, 0.0001],
    'gamma': [0.95, 0.99, 0.999],
    'epsilon_decay': [0.995, 0.99, 0.985],
    'batch_size': [32, 64, 128],
    'memory_size': [10000, 50000, 100000]
}

best_params = grid_search(hyperparams, train_agent, env)
```

## Applications

### Game Playing

- **Atari Games**: DQN achieving human-level performance
- **Go**: AlphaGo and AlphaZero
- **StarCraft II**: AlphaStar
- **Poker**: Pluribus

### Robotics

- **Manipulation**: Object grasping and manipulation
- **Navigation**: Autonomous robot navigation
- **Locomotion**: Walking and running robots
- **Assembly**: Industrial automation

### Autonomous Systems

- **Self-Driving Cars**: Path planning and control
- **Drones**: Flight control and navigation
- **Trading**: Algorithmic trading strategies
- **Resource Management**: Cloud computing resource allocation

### Healthcare

- **Drug Discovery**: Molecular design optimization
- **Treatment Planning**: Personalized treatment strategies
- **Medical Imaging**: Automated diagnosis
- **Surgery**: Robotic surgery assistance

## Best Practices

### Algorithm Selection

- **Discrete Actions**: DQN, Rainbow, A3C
- **Continuous Actions**: DDPG, PPO, SAC
- **Sample Efficiency**: Model-based methods, SAC
- **Stability**: PPO, TRPO
- **Exploration**: Curiosity-driven methods

### Training Tips

- **Start Simple**: Begin with simple environments
- **Hyperparameter Tuning**: Use systematic search
- **Monitor Training**: Track multiple metrics
- **Stable Training**: Use techniques like gradient clipping
- **Reproducibility**: Set random seeds

### Common Challenges

- **Sample Efficiency**: RL requires many samples
- **Exploration**: Effective exploration strategies
- **Stability**: Training can be unstable
- **Generalization**: Transferring to new environments
- **Reward Engineering**: Designing good reward functions

### Debugging RL

- **Sanity Checks**: Test on simple environments
- **Learning Curves**: Monitor training progress
- **Action Distribution**: Analyze agent behavior
- **Reward Engineering**: Ensure rewards align with goals
- **Hyperparameter Sensitivity**: Test parameter ranges

## Resources

### Books
- "Reinforcement Learning: An Introduction" by Sutton & Barto
- "Deep Reinforcement Learning Hands-On" by Maxim Lapan
- "Algorithms for Reinforcement Learning" by Csaba Szepesvári

### Online Courses
- CS285: Deep Reinforcement Learning (UC Berkeley)
- Reinforcement Learning Specialization (Coursera)
- Deep RL Bootcamp (Berkeley)

### Frameworks and Libraries
- **OpenAI Gym**: Standard RL environment interface
- **Stable Baselines3**: High-quality RL implementations
- **Ray RLlib**: Scalable RL library
- **TensorFlow Agents**: TensorFlow-based RL library
- **PyTorch Lightning**: Lightning-based RL implementations

### Research Resources
- [OpenAI](https://openai.com/research/)
- [DeepMind](https://deepmind.com/research/)
- [Reinforcement Learning: An Introduction](http://incompleteideas.net/book/the-book.html)
- [arXiv RL papers](https://arxiv.org/list/cs.LG/recent)

---

*See also: [Machine Learning](../../programming/languages/python/machine-learning/), [Agentic AI](../agents/), [Deep Learning](../deep-learning/)*