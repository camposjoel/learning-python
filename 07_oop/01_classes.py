###
# Class
# Introducción a clases en Python
###

# Ejemplo básico
class Coche: # UpperCamelCase for class names
    tipo = "Combustion"  # Atributo de clase
    combustible = "Gasolina"

    # método constructor
    def __init__(self, marca, modelo, color, velocidad_maxima=180):
        # atributos de instancia
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.__max_vel = velocidad_maxima # atributo privado

    # método de instancia
    def arrancar(self):
        print(f"El {self.marca} {self.modelo} está arrancando.")

    # método de clase
    @classmethod
    def tipo_combustible(cls, combustible):
        cls.combustible = combustible # Modifica el atributo de clase

    # método estático
    @staticmethod
    def info():
        print("Los coches son vehículos de motor con ruedas.")

    # getter para atributo privado
    def get_max_vel(self):
        return self.__max_vel

    # método destructor
    def __del__(self):
        print(f"El coche {self.marca} {self.modelo} ha sido destruido.")


Coche.info()
mi_coche = Coche("Toyota", "Tacoma 2024", "Azul")
mi_coche.arrancar()

mi_otro_coche = Coche("Honda", "Civic 2012", "Negro")
mi_otro_coche.arrancar()
mi_otro_coche.tipo_combustible("Diesel")
print(f"Tipo de combustible: {mi_otro_coche.combustible}")
print(mi_otro_coche.get_max_vel())
del mi_otro_coche # Llama al método __del__ del objeto