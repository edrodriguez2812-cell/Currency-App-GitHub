import requests
import csv
import json

while True:
    try:
        # codigo que puede fallar
        monto = float (input("¿Cuánto dinero quieres convertir? "))
        break
    except ValueError:
        # paso a seguir si fallar
        print("Eso no es un número válido. Debes ingresar solo dígitos")
while True:
    moneda_origen = input(" ¿De que moneda? ").lower()
    respuesta = requests.get(f"https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/{moneda_origen}.json")
    if respuesta.status_code == 200:
        datos = respuesta.json()
        if moneda_origen in datos:
            with open("ultima_tasa.json", "w") as archivo:
                json.dump(datos, archivo)
            break
        else:
            print("Esa moneda no existe. Intenta de nuevo")
    else:
        print("Esa moneda no existe. Intenta de nuevo")
while True:
    moneda_destino = input("¿A que moneda?").lower()
    if moneda_destino in datos[moneda_origen]:
        break
    else:
        print("Esa moneda no existe. Intenta de nuevo")

tasa = datos[moneda_origen][moneda_destino]
resultado = monto*tasa

with open("historial.csv","a", newline="") as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow([monto, moneda_origen, moneda_destino, resultado])

print(f"{monto} {moneda_origen} son {resultado} {moneda_destino}")

