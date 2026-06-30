# 1. Prime and Fibonacci sets less than 100
def p(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

P = {x for x in range(2, 100) if p(x)}  # Primes
F = set()
a, b = 0, 1
while a < 100:
    F.add(a)
    a, b = b, a + b

C = P & F  # Both prime and Fibonacci
D = P - F  # Prime but not Fibonacci

print("1. Primes:", P)
print("   Fibonacci:", sorted(F))
print("   Both prime and Fibonacci:", C)
print("   Prime but not Fibonacci:", D)

# 2. Survey simulation
n = 150  # total people
A = set(range(1, 101))      # coffee
B = set(range(71, 151))     # tea
C = A & B                   # both

E = A - B                   # only coffee
F = B - A                  # only tea
G = set(range(1, 151)) - (A | B)  # neither

print("\n2. Only coffee:", len(E))
print("   Only tea:", len(F))
print("   Neither:", len(G))

# 3. Set operations
A1 = {1, 2, 3, 4}
B1 = {3, 4, 5, 6}

U = A1 | B1
I = A1 & B1
D1 = A1 - B1

print("\n3. Union:", U)
print("   Intersection:", I)
print("   Difference (A - B):", D1)

# 4. Subset check
C1 = {1, 2}
S = C1.issubset(A1)
print("\n4. C is subset of A:", S)

# 5. Disjoint check
A2 = {1, 2, 3}
B2 = {4, 5}
J = A2.isdisjoint(B2)
print("\n5. A and B are disjoint:", J)
