import struct

class AlmacenamientoBinario:

    def __init__(self):
        self.archivo = "estadisticas_marvel.bin"

    def crear_archivo(self):
        try:
            with open(self.archivo, "ab"):
                pass
        except OSError as error:
            print("Error al crear archivo:", error)

    def guardar(self, id, popularidad):
        try:
            with open(self.archivo, "ab") as archivo:

                datos = struct.pack("if", id, popularidad)

                archivo.write(datos)

        except (OSError, struct.error) as error:
            print("Error al guardar datos:", error)

    def mostrar(self):
        archivo = None

        try:
            archivo = open(self.archivo, "rb")

            print("===== ESTADISTICAS MARVEL =====")

            while True:

                datos = archivo.read(struct.calcsize("if"))

                if not datos:
                    break

                if len(datos) != struct.calcsize("if"):
                    raise ValueError("Archivo binario incompleto.")

                id, popularidad = struct.unpack("if", datos)

                print("ID de pelicula:", id)
                print("Popularidad:", popularidad, "/100")

        except FileNotFoundError:
            print("Archivo binario no encontrado.")

        except (OSError, ValueError, struct.error) as error:
            print("Error:", error)

        finally:
            if archivo is not None:
                archivo.close()

            print("Lectura finalizada.")
