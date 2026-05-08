import os
def verificarFloat(cadena):
    cadena = cadena.replace(",", ".")
    try:
        float(cadena)
        return True
    except ValueError:
        return False
cant = []
descrip = []
precio = []
importe = []
i = 0
subtotal = 0
total = 0
band = 1
while True:
    os.system("cls")
    print("SISTEMA DE COMPRAS")
    print("Ingrese al menos 3 productos para la realización de su ticket")
    
    descripStr = input("Ingrese el producto (F termina la carga): ").upper()
    # if descripStr.isalpha():
    if not descripStr.isnumeric():
        if descripStr == "F":
            if i >= 3:
                break
            else:
                print("Deben ingresarse al menos 3 productos.")
                os.system("pause")
                continue
        descrip.append(descripStr) 
        cantInt = input("¿Cuántas unidades del producto?: ")
        if cantInt.isnumeric():
            cantInt = int(cantInt)
            if cantInt <= 0:
                print("La cantInt debe ser un número positivo.")
                os.system("pause")
                continue
            cant.append(cantInt)
            precioFloat = input("¿A qué precio la unidad?: ")
            if verificarFloat(precioFloat):
                precioFloat = float(precioFloat.replace(",", "."))
                if precioFloat>0:
                    precio.append(precioFloat)
                    importe.append(precio[i] * cant[i])
                    subtotal += importe[i]
                    i += 1
                    print("Carga exitosa!")
                    os.system("pause")
                else:
                    print("Error. Por favor ingrese un dato de precio válido.")
                    os.system("pause")
                    continue  
            else:
                print("Error. Por favor ingrese un dato de precio válido.")
                os.system("pause")
                continue  
        else:
            print("Error. Por favor ingrese una cantInt válida.")
            os.system("pause")
            continue      
    else:
        print("Error. Por favor ingrese un nombre de producto válido.")
        os.system("pause")
        continue

os.system("cls")
print("""
CANT        DESCRIPCION             PRECIO      IMPORTE
---------------------------------------------------------""")
for j in range(i):
    print("{:<11} {:<23} {:<11.2f} {:<15.2f}".format(cant[j], descrip[j], precio[j], importe[j]))

print("---------------------------------------------------------")
iva = subtotal * 0.21
total = subtotal + iva

print("{:>40} {:>12.2f}".format("Subtotal", subtotal))
print("{:>40} {:>12.2f}".format("I.V.A", iva))
print("{:>50} {:>5.2f}".format("\033[1mTotal Neto     $", total, "\033[0m"))
print("                                             ============")
print("                                   Importe en pesos")
