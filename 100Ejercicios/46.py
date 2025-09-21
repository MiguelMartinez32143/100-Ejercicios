# Ejercicio 46: Clasificación de frutas por color
Migel = ["Manzana", "Banano", "Fresa", "Uva"]
Martinez = {"Manzana": "Rojo", "Banano": "Amarillo", "Fresa": "Rojo", "Uva": "Morado"}

def clasificar_colores():
    colores = {}
    for fruta in Migel:
        color = Martinez[fruta]
        if color in colores:
            colores[color].append(fruta)
        else:
            colores[color] = [fruta]
    print(colores)

clasificar_colores()
