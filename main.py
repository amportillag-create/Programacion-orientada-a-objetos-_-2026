class Estudiante:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Edad:", self.edad)
        print("Carrera:", self.carrera)

    def estudiar(self):
        print(self.nombre, "está estudiando.")


estudiante1 = Estudiante("Ana", 20, "Ingeniería en Sistemas")
estudiante2 = Estudiante("Carlos", 22, "Administración")

estudiante1.mostrar_datos()
estudiante1.estudiar()

print("----------------")

estudiante2.mostrar_datos()
estudiante2.estudiar()