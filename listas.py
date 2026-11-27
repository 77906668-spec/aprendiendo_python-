numeros = [ 10, 5, 7, 2, 1]

numero1 = 10
numero2 = 5
numero3 = 7
numero4 = 2
numero5 = 1

# Indexacion de listas
numeros = [ 10, 5, 7, 2, 1]
print("contenido de la lista:",numeros)
print(numeros[2])

numeros = [10, 5, 7, 2, 1]
print("Contenido de la lista original:", numeros) 
 
numeros[0] = 111
print("contenido de la lista:", numeros)  
 
numeros[1] = numeros[4]  
print("Nuevo contenido de la lista:", numeros)  

print("\nLongitud de la lista:", len(numeros))

#eliminando elementos de una lista
del numeros[1]
print(len(numeros))
print(numeros)
print(numeros[1])

# No puedes acceder a un elemento que no existe
print(numeros[4])
numeros[4] = 1
pass
# los indices negativos son legales
print(numeros)
print(numeros[-1])

hat_list = [1, 2, 3, 4, 5]  # Esta es una lista existente de números ocultos en el sombrero.

# Paso 1: reemplazar el número de en medio con un entero ingresado por el usuario.
hat_list[2] = int(input("Ingresa un número entero: "))

# Paso 2: eliminar el último elemento de la lista.
del hat_list[-1]

# Paso 3: imprimir la longitud de la lista existente.
print(len(hat_list))

print(hat_list)
   
