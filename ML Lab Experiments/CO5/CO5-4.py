import numpy as np

states = 5
actions = 2

Q = np.zeros((states, actions))

alpha = 0.1  
gamma = 0.9   

for episode in range(100):
    state = 0
    while state < states - 1:
        action = np.argmax(Q[state])

        next_state = state + 1

        reward = 1 if next_state == states - 1 else 0

        Q[state, action] += alpha * (
            reward + gamma * np.max(Q[next_state]) - Q[state, action]
        )

        state = next_state
print("Q-Table:\n", Q)
