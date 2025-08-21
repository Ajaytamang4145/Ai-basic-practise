def perceptron(x, w, b):
    """Simple perceptron model"""
    summation = sum(i*j for i, j in zip(x, w)) + b
    return 1 if summation > 0 else 0

# AND Gate
def AND_gate(x1, x2):
    return perceptron([x1, x2], w=[1, 1], b=-1.5)

# OR Gate
def OR_gate(x1, x2):
    return perceptron([x1, x2], w=[1, 1], b=-0.5)

# NOT Gate
def NOT_gate(x):
    return perceptron([x], w=[-1], b=0.5)

# Test all gates
print("AND Gate:")
for a in [0, 1]:
    for b in [0, 1]:
        print(f"{a} AND {b} = {AND_gate(a, b)}")

print("\nOR Gate:")
for a in [0, 1]:
    for b in [0, 1]:
        print(f"{a} OR {b} = {OR_gate(a, b)}")

print("\nNOT Gate:")
for a in [0, 1]:
    print(f"NOT {a} = {NOT_gate(a)}")
print("Name: Ajay Tamang, Roll no: 94") 


