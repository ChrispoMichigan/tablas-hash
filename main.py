class TablaHash:
    def __init__(self, size: int) -> None:
        self.table = [None] * size
        self.size = size

    def hashing(self, value):
        return value % self.size

    def add_element(self, value):
        indice = self.hashing(value)
        # exploración lineal
        while self.table[indice] is not None:
            indice = self.hashing(indice + 1)
        self.table[indice] = value
        return indice

# Ejemplo
table = TablaHash(12)
keys = [29, 41, 22, 31, 50, 19, 42, 38]

for k in keys:
    print(f"Insertando {k} en índice {table.add_element(k)}")

print(table.table)
