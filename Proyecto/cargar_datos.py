


import pandas as pd
from pathlib import Path

# Ubicacion del archivo CSV
archivo = Path(__file__).parent / "datos" / "demanda_electrica.csv"


# Funcion para cargar los datos
def cargar_datos():
    datos = pd.read_csv(archivo)
    return datos


# Funcion para mostrar la informacion
def mostrar_datos(datos):
    print("\nCANTIDAD DE REGISTROS:")
    print(datos.shape)

    print("\nCOLUMNAS:")
    print(datos.columns)

# Funcion para filtrar los datos desde el año 2020
def filtrar_años(datos):
    datos = datos[
        datos["fechaHora"].str.contains(
            "2020-|2021-|2022-|2023-|2024-|2025-|2026-"
        )
    ]
    return datos

# Funcion para calcular el promedio de un mes y año
def calcular_promedio(datos, año, mes):
    filtro = datos[
        datos["fechaHora"].str.contains(año + "-" + mes + "-")
    ]

    promedio = filtro["MW"].mean()
    return promedio

# Funcion para mostrar los promedios de todos los años
def mostrar_promedios(datos):
    datos = filtrar_años(datos)

    ultimo_año = 2026
    año = 2020

    meses = ["01", "02", "03", "04", "05", "06",
             "07", "08", "09", "10", "11", "12"]

    nombres = ["Enero", "Febrero", "Marzo", "Abril",
               "Mayo", "Junio", "Julio", "Agosto",
               "Septiembre", "Octubre", "Noviembre",
               "Diciembre"]

    while año <= ultimo_año:
        print("\n===================================")
        print("PROMEDIO DE DEMANDA ELECTRICA -", año)
        print("===================================")

        numero_mes = 0

        while numero_mes < 12:
            promedio = calcular_promedio(
                datos, str(año), meses[numero_mes]
            )

            print(nombres[numero_mes] + ":", promedio)

            numero_mes += 1

        año += 1


def main():
    datos = cargar_datos()
    mostrar_datos(datos)
    mostrar_promedios(datos)


if __name__ == "__main__":
    main()
