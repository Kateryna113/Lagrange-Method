import numpy as np
from scipy.optimize import minimize

def objective(x):
    x1, x2 = x
    return 60*x1 + 0.25*x1**2 + 20*x2 + x2**2

def constraint_eq(x):
    x1, x2 = x
    return x1 + x2 - 100


x0 = np.array([50, 50])

constraints = {'type': 'eq', 'fun': constraint_eq}

solution = minimize(objective, x0, constraints=constraints)

print("Solution:")
print("x1 =", solution.x[0])
print("x2 =", solution.x[1])
print("min =", solution.fun)