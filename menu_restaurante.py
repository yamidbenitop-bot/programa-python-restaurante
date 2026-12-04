# Yamid Fabian Benito Parra 
# Grupo 213022_1058
# Programa Ingeniería de Sistemas 
# Código fuente: autoría propia

# definir variables 
categoria_objetivo = "Plato fuerte"
umbral = 50000

# crear una lista de listas para representar el menu del restaurante  
menu = [
    ["Bandeja paisa", "Plato fuerte", 55000],
    ["Lomo de res", "Plato fuerte", 62000],
    ["Arroz chino", "Plato fuerte", 50000],
    ["Camarones", "Plato fuerte", 48000],
    ["Vino blanco", "Bebidas", 70000],
    ["Agua mineral", "Bebidas", 25000],
    ["Jugos naturales", "Bebidas", 12000],
    ["Tarta de chocolate", "Postres", 60000],
    ["Tiramisú", "Postres", 18000],
]

# recibe la categoría y el precio base de un producto y devuelve su precio final (con 15 % de descuento si aplica)
def calcular_precio_final(categoria, precio_base):
    if categoria == categoria_objetivo and precio_base > umbral:
        return precio_base * 0.85
    else:
        return precio_base
    
# hace un bucle para recorrer cada fila del menu y calcula el precio final de cada plato.
for fila in menu:
    nombre = fila[0]
    categoria = fila[1]
    precio_base = fila[2]
    precio_final = calcular_precio_final(categoria, precio_base)
    print(nombre, "| Precio base:", precio_base, "| Precio final:", precio_final)