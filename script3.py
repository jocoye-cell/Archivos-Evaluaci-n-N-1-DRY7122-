try:
    acl = int(input("Ingrese número de ACL IPv4: "))

    if 1 <= acl <= 99:
        print("Es una ACL Estándar")

    elif 100 <= acl <= 199:
        print("Es una ACL Extendida")

    else:
        print("El número no corresponde a una ACL IPv4")

except:
    print("Error: debe ingresar un número válido")
