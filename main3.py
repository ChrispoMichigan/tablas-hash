import math

class TablaHash:
    def __init__(self, size: int) -> None:
        self.table = [None] * size
        self.size = size
        self.A = (math.sqrt(5) - 1) / 2  # constante ~0.618

    def h1(self, key):
        return key % self.size

    def h2(self, key):
        frac = (key * self.A) % 1  # parte fraccionaria
        return int(self.size * frac) or 1  # evitar paso 0

    def add_element(self, key):
        h1_val = self.h1(key)
        h2_val = self.h2(key)
        i = 0
        indice = h1_val

        # doble hashing
        while self.table[indice] is not None:
            i += 1
            indice = (h1_val + i * h2_val) % self.size

        self.table[indice] = key
        return indice

    def isEmpty(self) -> bool:
        return self.table.count(None) == self.size

# Ejemplo
m = 17
keys = [14, 31, 62, 26, 39, 44, 45, 22, 15, 16]

tabla = TablaHash(m)

for k in keys:
    pos = tabla.add_element(k)
    print(f"Clave {k} → índice {pos}")

print("\nTabla final:")
for i, val in enumerate(tabla.table):
    print(f"{i}: {val}")
