

import pandas as pd
from pathlib import Path

archivo = Path(__file__).parent / "datos" / "demanda_electrica.csv"



import pandas as pd
from pathlib import Path

archivo = Path(__file__).parent / "datos" / "demanda_electrica.csv"


# Cargar los datos
def cargar_datos():
    datos = pd.read_csv(archivo)
    return datos


# Calcular el promedio mensual
def calcular_promedio(datos):

    datos["mes"] = datos["fechaHora"].str.split("-").str[0] + "-" + datos["fechaHora"].str.split("-").str[1]

    promedio = datos.groupby("mes")[["MW", "MW_P"]].mean()

    return promedio


# Programa principal
def main():

    print("Cargando datos...")

    datos = cargar_datos()

    promedio = calcular_promedio(datos)

    print("\nPROMEDIO DE DEMANDA ELECTRICA")
    print(promedio)


if __name__ == "__main__":
    main()

