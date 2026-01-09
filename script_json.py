import json
with open(r"/home/kali/Rodrigo_Contreras/clima.json", "r") as archivo:
    lista = json.load(archivo)

while True:
    i=0
    print("=== MENÚ CLIMA ===")
    print("1) Ver ciudades disponibles")
    print("2) Consultar clima por ciudad")
    print("3) Salir")
    opcion = input("Seleccione una opción (1-3): ")

    if opcion == "1":
        print("=== Ciudades Disponibles ===")
        for ciudad in lista:
            i=i+1
            print(f"{i}- {ciudad}")
        input("Enter Para Continuar...")
    elif opcion == "2":
        buscar = input("Ingrese Ciudad a Buscar: ")
        for ciudad in lista:
            if ciudad.lower() == buscar.lower():
                datos = lista[ciudad]
                actual = datos["actual"]
                f = float(actual["temp"])
                c = float((f - 32) * 5/9)
                print(f"Temperatura Actual: {c:.1f}°C")
                print(f"Condicion Climatica: {actual["condicion"]}")
                print(f"Humedad: {actual["humedad"]}%")
    elif opcion == "3":
        print("Saliendo...")
        break
    else:
        print("Error")    