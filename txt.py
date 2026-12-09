class AlmacenamientoTexto:

    def __init__(self):
        self.archivo = "coleccion_marvel.txt"

    def crear_archivo(self):
        try:
            with open(self.archivo, "a", encoding="utf-8"):
                pass
        except OSError as error:
            print("Error al crear archivo:", error)

    def guardar(self, id, nombre, personaje, anio, director):
        try:
            with open(self.archivo, "a", encoding="utf-8") as archivo:
                archivo.write(
                    f"{id}|{nombre}|{personaje}|{anio}|{director}\n"
                )
        except OSError as error:
            print("Error al guardar pelicula:", error)

    def mostrar(self):
        try:
            with open(self.archivo, "r", encoding="utf-8") as archivo:
                peliculas = archivo.readlines()

                if not peliculas:
                    print("La coleccion esta vacia.")
                    return

                print("===== COLECCION MARVEL =====")

                for linea in peliculas:
                    datos = linea.strip().split("|")

                    if len(datos) == 5:
                        print("ID:", datos[0])
                        print("Pelicula:", datos[1])
                        print("Personaje principal:", datos[2])
                        print("Año:", datos[3])
                        print("Director:", datos[4])

        except FileNotFoundError:
            print("No existe el archivo.")

        except OSError as error:
            print("Error al leer:", error)

    def buscar(self, nombre):
        try:
            encontrado = False

            with open(self.archivo, "r", encoding="utf-8") as archivo:

                for linea in archivo:
                    datos = linea.strip().split("|")

                    if len(datos) == 5 and nombre.lower() in datos[1].lower():

                        print("PELICULA ENCONTRADA")
                        print("ID:", datos[0])
                        print("Pelicula:", datos[1])
                        print("Personaje:", datos[2])
                        print("Año:", datos[3])
                        print("Director:", datos[4])

                        encontrado = True

            if not encontrado:
                print("Pelicula no encontrada.")

        except FileNotFoundError:
            print("No existe el archivo.")

        except OSError as error:
            print("Error al buscar:", error)
