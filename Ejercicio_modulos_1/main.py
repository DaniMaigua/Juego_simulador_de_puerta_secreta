from puerta import estado_puerta, abrir_puerta, cerrar_puerta, cambiar_clave

bandera = False

while not bandera:
    
    print ('''
    ---SIMULADOR DE PUERTA SECRETA---
    1. Ver estado de la puerta
    2. Abrir la puerta
    3. Cerrar la puerta
    4. Cambiar la clave
    5. Salir
    ''')
    opcion=int(input("Ingrese una opción: "))
    match opcion:
        case 1:
            print(estado_puerta())
        case 2:
            print(abrir_puerta ())
        case 3:
            print(cerrar_puerta())
        case 4:
             print(cambiar_clave())
        case 5:
            print("Gracias por jugar!")
            bandera = True
        case _:
            print("Opción inválida. Ver opciones en menú principal")
            
            