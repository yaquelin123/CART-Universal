from dataset import Dataset


def main():

    ds = Dataset()

    ds.cargar("datasets/iris.xlsx")

    ds.resumen()

    print(ds)


if __name__ == "__main__":

    main()