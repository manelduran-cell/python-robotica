
cerca = 5
media = 20
lejos = 50

# Primera distancia
print("Distancia:", cerca, "cm")

if cerca < 10:
    print("atrás")
elif cerca < 30:
    print("lento")
else:
    print("adelante")

# Segunda distancia
print("Distancia:", media, "cm")

if media < 10:
    print("atrás")
elif media < 30:
    print("lento")
else:
    print("adelante")

# Tercera distancia
print("Distancia:", lejos, "cm")

if lejos < 10:
    print("atrás")
elif lejos < 30:
    print("lento")
else:
    print("adelante")
