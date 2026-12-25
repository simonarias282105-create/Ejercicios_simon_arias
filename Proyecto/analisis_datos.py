
import pandas as pd
from cargar_datos import cargar_datos


# Funcion para filtrar los datos desde el año 2020
def filtrar_años(datos):
    datos = datos[
        datos["fechaHora"].str.contains(
            "2020-|2021-|2022-|2023-|2024-|2025-|2026-"
        )
    ]
    return datos


# Funcion para calcular el promedio general
def promedio_general(datos):
    promedio = datos["MW"].mean()
    return promedio


# Funcion para identificar la demanda maxima
def demanda_maxima(datos):
    maximo = datos["MW"].max()
    registro = datos[datos["MW"] == maximo]
    fecha = max(registro["fechaHora"])

    return maximo, fecha


# Funcion para identificar la demanda minima
def demanda_minima(datos):
    minimo = datos["MW"].min()
    registro = datos[datos["MW"] == minimo]
    fecha = max(registro["fechaHora"])

    return minimo, fecha


# Funcion para calcular el promedio de cada año
def promedio_anual(datos):
    años = ["2020", "2021", "2022", "2023",
            "2024", "2025", "2026"]

    promedios = {}

    for año in años:
        filtro = datos[
            datos["fechaHora"].str.contains(año + "-")
        ]

        if not filtro.empty:
            promedio = filtro["MW"].mean()
            promedios[año] = round(promedio, 2)

    return promedios



def main():
    datos = cargar_datos()

    datos = filtrar_años(datos)

    print("\nANALISIS DE DEMANDA ELECTRICA")
    print("-----------------------------------")

    promedio = promedio_general(datos)
    print("Promedio general:", round(promedio, 2), "MW")

    maximo, fecha_maxima = demanda_maxima(datos)
    print("Demanda maxima:", maximo, "MW")
    print("Fecha:", fecha_maxima)

    minimo, fecha_minima = demanda_minima(datos)
    print("Demanda minima:", minimo, "MW")
    print("Fecha:", fecha_minima)

    promedio_anual(datos)


if __name__ == "__main__":
    main()
