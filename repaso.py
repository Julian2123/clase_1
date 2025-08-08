from metodos import insertar_numeros

lista_numeros = []

for i in range (3):
    numero = input("ingrese su numero: ")
    #lista_numeros.append(numero)
    insertar_numeros(lista_numeros, numero)
print(f"numeros ingresados: {lista_numeros}")
 