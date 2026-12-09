# 14.8 Tabelka mnozenia kwaternionow
table = [
    [0, 1, 2, 3, 4, 5, 6, 7],
    [1, 4, 3, 6, 5, 0, 7, 2],
    [2, 7, 4, 1, 6, 3, 0, 5],
    [3, 2, 5, 4, 7, 6, 1, 0],
    [4, 5, 6, 7, 0, 1, 2, 3],
    [5, 0, 7, 2, 1, 4, 3, 6],
    [6, 3, 0, 5, 2, 7, 4, 1],
    [7, 6, 1, 0, 3, 2, 5, 4]
]

# Mnozenie permutacji
def multiply_perm(p, q):
    result = []

    for i in range(len(p)):
        result.append(p[q[i]])
    return result

# Generowanie grupy
def generate_group(generators):
    identity = list(range(8))
    group = [identity]
    i = 0

    while i < len(group):
        for generator in generators:
            new_perm = multiply_perm(group[i], generator)

            if new_perm not in group:
                group.append(new_perm)
        i += 1

    return group

generator_i = table[1]
generator_j = table[2]

group = generate_group([generator_i, generator_j])

# Testy
assert len(group) == 8
assert multiply_perm(generator_i, generator_j) == table[3]
assert multiply_perm(generator_j, generator_i) == table[7]

print("Wszystkie testy zakonczone sukcesem")
print("Liczba elementow grupy:", len(group))

print("Elementy grupy:")
for perm in group:
    print(perm)
