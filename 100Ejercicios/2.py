# Variables requeridas
Migel = [("Manzanas", 10), ("Peras", 5), ("Naranjas", 8)]  # Lista de tuplas
martinez = {"Manzanas": 1000, "Peras": 800, "Naranjas": 1200}  # Diccionario de precios

def calcular_total(lista_productos):
    """Calcula el total de la compra."""
    total = 0
    for producto, cantidad in lista_productos:
        if producto in martinez:
            total += martinez[producto] * cantidad
    return total

print("Total de la compra:", calcular_total(Migel))
