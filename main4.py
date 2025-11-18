class TablaHashEnlazada:
    def __init__(self, size: int) -> None:
        # cada posición es una lista vacía
        self.table = [[] for _ in range(size)]
        self.size = size

    def hashing(self, key):
        return key % self.size

    def add_element(self, key):
        indice = self.hashing(key)
        self.table[indice].append(key)

    def estaVacia(self) -> bool:
        # la tabla está vacía si todas las listas están vacías
        return all(len(lista) == 0 for lista in self.table)

# Ejemplo
m = 17
keys = [14, 31, 62, 26, 39, 44, 45, 22, 15, 16]

tabla = TablaHashEnlazada(m)

for k in keys:
    pos = tabla.add_element(k)
    print(f"Clave {k} → índice {pos}")

print("\nTabla final:")
for i, val in enumerate(tabla.table):
    print(f"{i}: {val}")