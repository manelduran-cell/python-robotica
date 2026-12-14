
# Primer caso: robot encendido
encendido = True
distancia = 5

if encendido:
    if distancia < 10:
        print("atrás")
    else:
        print("adelante")
else:
    print("apagado")


# Segundo caso: robot apagado
otro_encendido = False
otra_distancia = 5

if otro_encendido:
    if otra_distancia < 10:
        print("atrás")
    else:
        print("adelante")
else:
    print("apagado")
