# Nombre del estudiante: Camilo Andrés Herrerca Fernández
# Grupo : [213022_772]
#programa: Ingenieria de sistemas
# Codigo fuente: Aurtorio propia

# Matriz de inventario
# [Código, Nombre, Stock actual, Stock mínimo]

inventario = [
    [101, "Arroz", 10, 20],
    [102, "Azucar", 25, 15],
    [103, "Aceite", 5, 12],
    [104, "Leche", 8, 10],
    [105, "Cafe", 30, 20]
]

# Funcion para calcular la cantidad que se debe pedir
def calcular_reabastecimiento(inventario):

    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        if stock_actual < stock_minimo:
            cantidad_pedir = stock_minimo - stock_actual
        else:
            cantidad_pedir = 0

        print(nombre, "- Cantidad a solicitar:", cantidad_pedir)


# Mostrar resultados
print("LISTA DE REABASTECIMIENTO")
print("-------------------------")

calcular_reabastecimiento(inventario)