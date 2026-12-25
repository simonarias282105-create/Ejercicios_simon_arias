

from cargar_datos import cargar_datos
from analisis_datos import (
    filtrar_años,
    promedio_general,
    demanda_maxima,
    demanda_minima,
    promedio_anual
)


# Funcion para mostrar el encabezado
def mostrar_encabezado():
    print("\n==========================================")
    print("       REPORTE DE DEMANDA ELECTRICA")
    print("          COSTA RICA - ICE")
    print("==========================================")


# Funcion para mostrar el promedio general
def mostrar_promedio(datos):
    promedio = promedio_general(datos)

    print("\nPROMEDIO GENERAL DE DEMANDA")
    print("------------------------------------------")
    print("Demanda promedio:", round(promedio, 2), "MW")


# Funcion para mostrar la demanda maxima
def mostrar_maximo(datos):
    maximo, fecha = demanda_maxima(datos)

    print("\nDEMANDA MAXIMA REGISTRADA")
    print("------------------------------------------")
    print("Demanda maxima:", maximo, "MW")
    print("Fecha y hora:", fecha)


# Funcion para mostrar la demanda minima
def mostrar_minimo(datos):
    minimo, fecha = demanda_minima(datos)

    print("\nDEMANDA MINIMA REGISTRADA")
    print("------------------------------------------")
    print("Demanda minima:", minimo, "MW")
    print("Fecha y hora:", fecha)


# Funcion para mostrar los promedios anuales
def mostrar_promedios_anuales(datos):
    promedios = promedio_anual(datos)

    print("\nPROMEDIO DE DEMANDA POR AÑO")
    print("------------------------------------------")

    for año, promedio in promedios.items():
        print(año + ":", promedio, "MW")


# Funcion para generar el reporte completo
def generar_reporte():
    datos = cargar_datos()
    datos = filtrar_años(datos)

    mostrar_encabezado()
    mostrar_promedio(datos)
    mostrar_maximo(datos)
    mostrar_minimo(datos)
    mostrar_promedios_anuales(datos)

    print("\n==========================================")
    print("          FIN DEL REPORTE")
    print("==========================================")


# Funcion principal
def main():
    generar_reporte()


if __name__ == "__main__":
    main()
