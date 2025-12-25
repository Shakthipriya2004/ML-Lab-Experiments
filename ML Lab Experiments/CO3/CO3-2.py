import numpy as np

X = np.array([4, 5, 6, 5, 4, 6, 5])

mean_mle = np.mean(X)
var_mle = np.var(X) 
var_unbiased = np.var(X, ddof=1)  
print("Sample Data:", X)
print("MLE Estimated Mean:", mean_mle)
print("MLE Estimated Variance:", var_mle)
print("Unbiased Variance:", var_unbiased)
