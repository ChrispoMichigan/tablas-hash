class TablaHash:
    def __init__(self, size: int) -> None:
        self.table = [None] * size
        self.size = size

    def hashing(self, value):
        return value % self.size

    def add_element(self, value):
        base = self.hashing(value)
        indice = base
        i = 0
        # exploración cuadrática
        while self.table[indice] is not None:
            i += 1
            indice = (base + i**2) % self.size
        self.table[indice] = value
        return indice

# Ejemplo
table = TablaHash(12)
keys = [29, 41, 22, 31, 50, 19, 42, 38]

for k in keys:
    print(f"Insertando {k} en índice {table.add_element(k)}")

print(table.table)
