# === Ejemplo básico de herencia ===

class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def informacion(self):
        return f"Vehículo {self.marca} {self.modelo}"

class Automovil(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self.puertas = puertas

    def informacion(self):
        return f"Automóvil {self.marca} {self.modelo} con {self.puertas} puertas"


# === Ejemplo de herencia múltiple ===

class ClaseA:
    def metodo_a(self):
        return "Método de ClaseA"

class ClaseB:
    def metodo_b(self):
        return "Método de ClaseB"

class ClaseC(ClaseA, ClaseB):
    def metodo_c(self):
        return "Método de ClaseC"


# === Ejemplo de super() en acción ===

class VehiculoSuper:
    def __init__(self, marca):
        self.marca = marca

class AutomovilSuper(VehiculoSuper):
    def __init__(self, marca, modelo):
        super().__init__(marca)
        self.modelo = modelo


# === Ejemplo de sobreescritura y polimorfismo ===

class Animal:
    def hablar(self):
        return "El animal hace un sonido"

class Perro(Animal):
    def hablar(self):
        return "Guau!"

class Gato(Animal):
    def hablar(self):
        return "Miau!"


# === Mini proyecto: jerarquía de clases (Sistema de animales) ===

class AnimalBase:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def info(self):
        return f"{self.nombre}, {self.edad} años"

    def sonido(self):
        return "Sonido genérico"

class Mamifero(AnimalBase):
    def __init__(self, nombre, edad, tipo_pelo):
        super().__init__(nombre, edad)
        self.tipo_pelo = tipo_pelo

    def info(self):
        return super().info() + f", tipo de pelo: {self.tipo_pelo}"

class Ave(AnimalBase):
    def __init__(self, nombre, edad, tipo_plumas):
        super().__init__(nombre, edad)
        self.tipo_plumas = tipo_plumas

    def info(self):
        return super().info() + f", tipo de plumas: {self.tipo_plumas}"

    def sonido(self):
        return "Pío pío"

class PerroHerencia(Mamifero):
    def sonido(self):
        return "Guau guau"

class GatoHerencia(Mamifero):
    def sonido(self):
        return "Miau miau"

class Loro(Ave):
    def sonido(self):
        return "¡Hola humano!"


# === Pruebas de los ejemplos ===

def main():
    print("=== Ejemplo básico de herencia ===")
    auto = Automovil("Toyota", "Corolla", 4)
    print(auto.informacion())

    print("\n=== Herencia múltiple y MRO ===")
    c = ClaseC()
    print(c.metodo_a())
    print(c.metodo_b())
    print(c.metodo_c())
    print("Orden de resolución de métodos (MRO):", ClaseC.mro())

    print("\n=== Uso de super() ===")
    auto_super = AutomovilSuper("Ford", "Focus")
    print(auto_super.marca, auto_super.modelo)

    print("\n=== Sobreescritura y polimorfismo ===")
    animales = [Perro(), Gato(), Animal()]
    for a in animales:
        print(a.hablar())

    print("\n=== Mini proyecto: sistema de animales ===")
    perro = PerroHerencia("Firulais", 3, "Corto")
    gato = GatoHerencia("Michi", 2, "Largo")
    loro = Loro("Loro Pepe", 5, "Coloridas")

    animales_herencia = [perro, gato, loro]
    for a in animales_herencia:
        print(a.info(), "| Sonido:", a.sonido())


if __name__ == "__main__":
    main()
