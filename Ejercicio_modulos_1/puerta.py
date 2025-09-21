estado = False
clave = 1234

def estado_puerta ()->bool:
    global estado
    if estado: #DEBE IR SIN EL NOT, Tiene que estar en TRUE PARA INGRESAR AL IF. INDEPENDIENTEMENTE DE COMO FIGURE EL ESTADO ACTUAL EN LA VARIABLE GLOBAL.
        return ("La puerta está abierta")
    else:
        return ("La puerta está cerrada")


def abrir_puerta ():
    global clave
    global estado
    if estado:
        print("La puerta ya se encuentra abierta")
    else:
        clave_ingreso = int(input("Ingrese clave: "))
        if clave == clave_ingreso: #---> VER
            estado =True
            return ("La clave es correcta. Se abre la puerta! 🔑🚪")
        else:
           return ("Clave erronea")


def cerrar_puerta():
    global estado
    if estado:
        estado = False
        print("Cerraste la puerta.")
        return estado
    else:
        print("La puerta está cerrada")
    return estado

def cambiar_clave():
    global clave
    clave_anterior = int(input("Ingrese clave anterior: "))
    if clave_anterior == clave:
        clave_nueva = int(input("Ingrese clave nueva: (debe ser numerica)"))
        clave = clave_nueva
        print("Se guardo la nueva clave")
    else:
        print("Debe ingresar correctamente la clave anterior, para realizar un cambio de clave")
    return clave