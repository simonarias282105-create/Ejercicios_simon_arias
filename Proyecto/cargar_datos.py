

import pandas as pd
from pathlib import Path

archivo = Path(__file__).parent / "datos" / "demanda_electrica.csv"


# Funcion para cargar los datos
def cargar_datos():
    datos = pd.read_csv(archivo)
    return datos


# Funcion para mostrar la informacion
def mostrar_datos(datos):

    print("\nCantidad de registros:")
    print(datos.shape)

    print("\nColumnas:")
    print(datos.columns)


# Funcion para filtrar los datos de un mes
def filtrar_mes(datos, mes):
    filtro = datos[datos["fechaHora"].str.contains("-" + mes + "-")]
    return filtro


# Funcion para calcular el promedio de un mes
def calcular_promedio(datos, mes):
    datos_mes = filtrar_mes(datos, mes)
    promedio = datos_mes["MW"].mean()
    return promedio


# Funcion para mostrar los promedios de todos los meses
def mostrar_promedios(datos):

    print("\nPROMEDIO DE DEMANDA ELECTRICA")

    print("Enero:", calcular_promedio(datos, "01"))
    print("Febrero:", calcular_promedio(datos, "02"))
    print("Marzo:", calcular_promedio(datos, "03"))
    print("Abril:", calcular_promedio(datos, "04"))
    print("Mayo:", calcular_promedio(datos, "05"))
    print("Junio:", calcular_promedio(datos, "06"))
    print("Julio:", calcular_promedio(datos, "07"))
    print("Agosto:", calcular_promedio(datos, "08"))
    print("Septiembre:", calcular_promedio(datos, "09"))
    print("Octubre:", calcular_promedio(datos, "10"))
    print("Noviembre:", calcular_promedio(datos, "11"))
    print("Diciembre:", calcular_promedio(datos, "12"))


# Programa principal
def main():

    datos = cargar_datos()

    mostrar_datos(datos)

    mostrar_promedios(datos)


if __name__ == "__main__":
    main()