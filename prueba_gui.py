import tkinter as tk
import requests
import csv  
import json

def convertir():
    try:
        monto = float(campo_monto.get())
        moneda_origen = campo_moneda_origen.get().lower()
        moneda_destino = campo_moneda_destino.get().lower()

        try:
            respuesta = requests.get(f"https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/{moneda_origen}.json")
            if respuesta.status_code != 200:
                etiqueta_resultado.config(text="Esa moneda no existe")
                return
            datos = respuesta.json()
            with open("ultima_tasa.json", "w") as archivo:
                json.dump(datos, archivo)
        except requests.exceptions.ConnectionError:
            with open("ultima_tasa.json", "r") as archivo:
                datos = json.load(archivo)

        tasa = datos[moneda_origen][moneda_destino]
        resultado = monto * tasa
        etiqueta_resultado.config(text=f"{monto} {moneda_origen} son {resultado} {moneda_destino}")
        with open("historial.csv", "a", newline="") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow([monto, moneda_origen, moneda_destino, resultado])
    except ValueError:
        etiqueta_resultado.config(text="Ingresa un monto númerico válido")
    except KeyError:
        etiqueta_resultado.config(text="Esa modena no existe")


ventana = tk.Tk()
ventana.title("Currency App")

etiqueta_monto = tk.Label(ventana, text="Monto:")
etiqueta_monto.pack()

campo_monto = tk.Entry(ventana)
campo_monto.pack()

etiqueta_moneda_origen = tk.Label(ventana, text="Moneda de Origen:")
etiqueta_moneda_origen.pack()

campo_moneda_origen = tk.Entry(ventana)
campo_moneda_origen.pack()

etiqueta_moneda_destino = tk.Label(ventana, text="Moneda de Destino:")
etiqueta_moneda_destino.pack()

campo_moneda_destino = tk.Entry(ventana)
campo_moneda_destino.pack()

etiqueta_resultado = tk.Label(ventana, text="")
etiqueta_resultado.pack()

boton_convertir = tk.Button(ventana, text="Convertir", command=convertir)
boton_convertir.pack()
ventana.mainloop()