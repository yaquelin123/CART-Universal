"""
=========================================================
CART UNIVERSAL
dataset.py

Autor:
Yaquelyn + ChatGPT

Descripción:
Módulo encargado de cargar y analizar cualquier dataset.
=========================================================
"""

import pandas as pd
import os


class Dataset:

    def __init__(self):

        self.df = None

        self.ruta = ""

    # =======================================================
    # Cargar archivo
    # =======================================================

    def cargar(self, ruta):

        self.ruta = ruta

        extension = os.path.splitext(ruta)[1].lower()

        if extension == ".xlsx":

            self.df = pd.read_excel(ruta)

        elif extension == ".xls":

            self.df = pd.read_excel(ruta)

        elif extension == ".csv":

            self.df = pd.read_csv(ruta)

        else:

            raise Exception(
                "Formato no soportado."
            )

        return self.df

    # =======================================================

    def dataframe(self):

        return self.df

    # =======================================================

    def columnas(self):

        return list(self.df.columns)

    # =======================================================

    def numero_filas(self):

        return len(self.df)

    # =======================================================

    def numero_columnas(self):

        return len(self.df.columns)

    # =======================================================

    def tipos(self):

        return self.df.dtypes

    # =======================================================

    def columnas_numericas(self):

        return list(

            self.df.select_dtypes(

                include="number"

            ).columns

        )

    # =======================================================

    def columnas_categoricas(self):

        return list(

            self.df.select_dtypes(

                exclude="number"

            ).columns

        )

    # =======================================================

    def valores_unicos(self, columna):

        return list(

            self.df[columna].unique()

        )

    # =======================================================

    def cantidad_clases(self, columna):

        return len(

            self.valores_unicos(columna)

        )

    # =======================================================

    def cantidad_nulos(self):

        return self.df.isnull().sum()

    # =======================================================

    def ordenar(self, columna):

        return self.df.sort_values(

            by=columna

        ).reset_index(drop=True)

    # =======================================================

    def informacion(self):

        info = {

            "Archivo": self.ruta,

            "Filas": self.numero_filas(),

            "Columnas": self.numero_columnas(),

            "Columnas Numéricas": self.columnas_numericas(),

            "Columnas Categóricas": self.columnas_categoricas()

        }

        return info

    # =======================================================

    def resumen(self):

        print()

        print("=" * 60)

        print("RESUMEN DEL DATASET")

        print("=" * 60)

        print()

        print("Archivo")

        print(self.ruta)

        print()

        print("Filas")

        print(self.numero_filas())

        print()

        print("Columnas")

        for c in self.columnas():

            print("-", c)

        print()

        print("Columnas Numéricas")

        for c in self.columnas_numericas():

            print("-", c)

        print()

        print("Columnas Categóricas")

        for c in self.columnas_categoricas():

            print("-", c)

        print()

        print("Valores Nulos")

        print(self.cantidad_nulos())

        print()

        print("=" * 60)

    # =======================================================

    def __str__(self):

        texto = ""

        texto += "\n"

        texto += "=========== DATASET ===========\n"

        texto += f"Archivo : {self.ruta}\n"

        texto += f"Filas : {self.numero_filas()}\n"

        texto += f"Columnas : {self.numero_columnas()}\n"

        texto += "===============================\n"

        return texto