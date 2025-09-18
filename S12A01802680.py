edad
valida = False
while  not valida:
    edad = int(input("cuantos años tienes? "))
    if edad < 100 and edad > 0 :
        print("YA ESTAS MAS CERCA DE LA MUERTE PA")
        valida = True



pwd= "Avilin123"
bloqueado = True

while bloqueado:
    intento = input ("Ingresa tu contraseña: ")
if intento == pwd:
    print("contraseña correcta")
    bloqueado = False
else: print ("contraseña incorrecta")
