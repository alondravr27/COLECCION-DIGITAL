from almacenamiento_texto import AlmacenamientoTexto
from almacenamiento_binario import AlmacenamientoBinario

class ColeccionMarvel:

    def __init__(self):
        self.texto = AlmacenamientoTexto()
        self.binario = AlmacenamientoBinario()

        self.texto.crear_archivo()
        self.binario.crear_archivo()

        self.id = self.obtener_id()

    def obtener_id(self):
        try:
            with open("coleccion_marvel.txt", "r", encoding="utf-8") as archivo:
                return sum(1 for linea in archivo) + 1

        except FileNotFoundError:
            return 1

        except OSError as error:
            print("Error al obtener ID:", error)
            return 1

    def agregar(self):

        try:
            print("===== AGREGAR PELICULA MARVEL =====")

            nombre = input("Nombre de la pelicula: ").strip()

            if not nombre:
                raise ValueError("El nombre no puede estar vacio.")

            personaje = input("Personaje principal: ").strip()
            anio = int(input("Año de estreno: "))
            director = input("Director: ").strip()
            popularidad = float(input("Popularidad (0-100): "))

            if not personaje or not director:
                raise ValueError("Completa todos los campos.")

            if anio <= 0:
                raise ValueError("El año debe ser positivo.")

            if not 0 <= popularidad <= 100:
                raise ValueError("La popularidad debe estar entre 0 y 100.")

            self.texto.guardar(
                self.id, nombre, personaje, anio, director
            )

            self.binario.guardar(self.id, popularidad)

            self.id += 1

            print("Pelicula agregada correctamente.")

        except ValueError as error:
            print("Error:", error)

    def menu(self):

        while True:

            print("===== COLECCION DIGITAL MARVEL =====")
            print("1. Agregar pelicula")
            print("2. Mostrar coleccion completa")
            print("3. Buscar pelicula")
            print("4. Mostrar datos binarios")
            print("5. Salir")

            try:
                opcion = int(input("Selecciona una opcion: "))

                if opcion == 1:
                    self.agregar()

                elif opcion == 2:
                    self.texto.mostrar()

                elif opcion == 3:
                    nombre = input("Nombre de la pelicula: ").strip()

                    if not nombre:
                        raise ValueError("Escribe un nombre.")

                    self.texto.buscar(nombre)

                elif opcion == 4:
                    self.binario.mostrar()

                elif opcion == 5:
                    print("Saliendo del programa...")
                    break

                else:
                    print("Opcion incorrecta.")

            except ValueError as error:
                print("Error:", error)
