# Sample range
n_min = -50
n_max = 50

# --- Energy signals ---
def x1(n):
    return (0.8) ** abs(n)

def x2(n):
    if abs(n) <= 5:
        return 1
    else:
        return 0

# --- Power signals ---
def x3(n):
    return 1 if n % 4 == 0 else -1 if n % 4 == 2 else 0

def x4(n):
    return 2

# --- Energy calculation ---
def energy(signal_func):
    total = 0
    for n in range(n_min, n_max + 1):
        total += abs(signal_func(n)) ** 2
    return total

# --- Power calculation ---
def power(signal_func):
    total = 0
    count = 0
    for n in range(n_min, n_max + 1):
        total += abs(signal_func(n)) ** 2
        count += 1
    return total / count

E1 = energy(x1)
E2 = energy(x2)
P3 = power(x3)
P4 = power(x4)

print("Energy signal 1: x1[n] = (0.8)^|n|  --> Energy =", E1)
print("Energy signal 2: pulse limited       --> Energy =", E2)
print("Power signal 1 : cos(0.2πn) approx  --> Power =", P3)
print("Power signal 2 : constant (2)        --> Power =", P4)
