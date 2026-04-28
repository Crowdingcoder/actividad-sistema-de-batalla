import os
os.system("cls")

#lista
nombre_casa = ["S","L","T","B"]
#constantes
BONO_STARK = 2
BONO_LANNISTER = -3
BONO_TARGARYEN = 5
BONO_BARATHEON = 0
PODER_MIN = 1
PODER_MAX = 20

#reglas
import random
poder_base = random.randint(PODER_MIN,PODER_MAX)

#valores a ingresar
try:
    print("Bienvenido a esta epica programiventura.")
    nombre = input("\nIngrese el nombre del jugador:\n").title()
    edad = int(input("Ingrese edad del jugador:\n"))
    casa = input("¿A cual casa pertenece? (S,L,T,B)\n").upper()
    while casa not in nombre_casa:
        casa = input("Valor ingresado no es valido.\n ¿A cual casa pertenece? (S,L,T,B)\n").upper()
    
    #sub proceso
    if casa == "S":
        poder_final = poder_base + BONO_STARK
        casa_elegida = "Casa Stark"
    elif casa == "L":
        poder_final = poder_base + BONO_LANNISTER
        casa_elegida = "Casa Lannister"
    elif casa == "T":
        poder_final = poder_base + BONO_TARGARYEN
        casa_elegida = "Casa Targaryen"
    else:
        poder_final = poder_base + BONO_BARATHEON
        casa_elegida = "Casa Baratheon"
    
    if poder_final >= 20:
        estado = "Victoria épica"
    elif poder_final <=19 and poder_final>= 10:
        estado = "Victoria ajustada"
    elif poder_final <10:
        estado = "Derrota"
    
    #prints
    os.system("cls")
    print("Resultado del combate:\n")
    print(f"Nombre jugador:{nombre}")
    print(f"Casa elegida:{casa_elegida}")
    print(f"Poder base: {poder_base}")
    print(f"Poder fina: {poder_final}")
    print(f"Resultado batalla: {estado}")
except:
    print("No es programivalido")



