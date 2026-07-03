def mostrar_saldo(billetera):
    print(f"\n saldo disponible: ${billetera["pesos"]}")


def depoitar_dinero(billetera,monto):
    if monto <= 0:
        print("\nerror el monto debe ser mayor a $0")
    else:
        billetera["pesos"] += monto
        print(f"\n operacion exitosa. se han depositado ${monto}")
    return billetera

def pagar_cuentas(billetera,costo):
    if costo <= 0:
        print("\nerror el costo debe ser mayor a $0")
    elif costo > billetera["pesos"]:
        print("\n error exede maximo")

    else:
        billetera["pesos"] -= costo
        print(f"pago exitoso cuenta pagada. se descontaron${costo}pesos")
    return billetera


    


mi_billetera = {
    "pesos": 10000 
    }
opcion = 0

while opcion != 4:

    print("===MI BILLETERA VIRTUAL===")
    print ("1. consultarsaldo")
    print("2.depositar dinero")
    print("3.pagar cuentas / compras")
    print("4.apagar aplicacion")

    try:
        opcion= int(input("seleccione una opcion (1-4): "))
        match opcion:
            case 1:
                mostrar_saldo(mi_billetera)
            case 2:
                try:
                    cantidad = int(input("\ncuanto dinero desea depositar?:$ "))
                    mi_billetera = depoitar_dinero(mi_billetera, cantidad)
                except ValueError:
                    print("\n error debe ingresar un numero entero")
            case 3:
                try:
                    cantidad = int(input("caunto desea utilizar?:"))
                    mi_billetera = pagar_cuentas(mi_billetera,cantidad)
                except ValueError:
                    print("\n error debe ingresar un numero entero")
            case 4:
                print("\nsaliendo del siistema")
            case _:
                print("\nerror opcion no valida")

    except ValueError:
        print("\n error: opcion no valida. ingrese una opcion coorecta")

