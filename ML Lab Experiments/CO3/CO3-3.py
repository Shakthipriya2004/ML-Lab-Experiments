import numpy as np
X = np.array([[1, 1],
              [1, 0],
              [0, 1],
              [0, 0]])
y = np.array(['Yes', 'Yes', 'No', 'No'])
classes = np.unique(y)
priors = {}
likelihood = {}

for c in classes:
    X_c = X[y == c]
    priors[c] = len(X_c) / len(X)
    likelihood[c] = np.mean(X_c, axis=0)
x_test = np.array([1, 1])
posteriors = {}
for c in classes:
    prob = 1.0
    for i in range(len(x_test)):
        if x_test[i] == 1:
            prob *= likelihood[c][i]
        else:
            prob *= (1 - likelihood[c][i])
    posteriors[c] = priors[c] * prob

prediction = max(posteriors, key=posteriors.get)

print("Posterior Probabilities:", posteriors)
print("Prediction:", prediction)
