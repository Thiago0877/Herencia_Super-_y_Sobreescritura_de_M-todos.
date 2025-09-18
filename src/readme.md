# 🐍 Herencia en Python

## 📖 1. Conceptualización

### 1.1 Concepto y utilidad
La **herencia** es un mecanismo que permite a una clase (hija) reutilizar atributos y métodos de otra clase (padre).  
Es un pilar de la **Programación Orientada a Objetos (POO)** porque fomenta la reutilización de código, la extensibilidad y la creación de jerarquías lógicas.

- **Clase padre**: define atributos y métodos generales.  
- **Clase hija**: hereda estos elementos y puede agregar o modificar su propio comportamiento.  

👉 **Herencia vs. Composición**  
- **Herencia**: cuando existe una relación *"es un(a)"*. Ejemplo: un **Perro es un Animal**.  
- **Composición**: cuando existe una relación *"tiene un(a)"*. Ejemplo: un **Automóvil tiene un Motor**.  

---

### 1.2 Sintaxis y ejemplos básicos
Sintaxis en Python:

```python
class ClaseHija(ClasePadre):
    def __init__(self, atributos):
        super().__init__(atributos)
```

Ejemplo básico:

```python
class Vehiculo:
    def __init__(self, marca):
        self.marca = marca

class Automovil(Vehiculo):
    def __init__(self, marca, modelo):
        super().__init__(marca)
        self.modelo = modelo
```

En este caso, **Automovil** hereda de **Vehiculo** y agrega el atributo `modelo`.

---

### 1.3 Herencia múltiple y MRO

**Definición**: cuando una clase hereda de más de una clase padre.  

- **Ventajas**: reutilización múltiple de código.  
- **Riesgos**: ambigüedad si dos clases tienen métodos con el mismo nombre.  

Ejemplo:

```python
class A: pass
class B: pass
class C(A, B): pass
```

👉 **MRO (Method Resolution Order)**: es el orden en el que Python busca los métodos en caso de ambigüedad.  
Se consulta con:

```python
print(C.mro())
```

---

### 1.4 Uso de super()

**Ventajas de `super()`**:  
- Facilita la llamada a métodos de la clase padre.  
- Hace el código más mantenible.  
- Compatible con **herencia múltiple**.  

Ejemplo:

```python
class Vehiculo:
    def __init__(self, marca):
        self.marca = marca

class Automovil(Vehiculo):
    def __init__(self, marca, modelo):
        super().__init__(marca)
        self.modelo = modelo
```

---

### 1.5 Sobreescritura de métodos

**Definición**: redefinir un método de la clase padre en la clase hija.  

Ejemplo:

```python
class Animal:
    def hablar(self):
        return "Sonido genérico"

class Perro(Animal):
    def hablar(self):
        return "Guau!"
```

👉 **Relación con polimorfismo**:  
El polimorfismo permite que distintas clases respondan al mismo método con comportamientos diferentes.

---

## 📖 2. Implementación práctica

En el archivo **`herencia.py`** se incluyen los siguientes ejemplos:

- ✅ Herencia básica: `Vehiculo` y `Automovil`.  
- ✅ Herencia múltiple y MRO: `ClaseA`, `ClaseB`, `ClaseC`.  
- ✅ Uso de `super()`: `AutomovilSuper`.  
- ✅ Sobreescritura y polimorfismo: `Animal`, `Perro`, `Gato`.  
- ✅ Mini proyecto: sistema de jerarquía de animales (mamíferos, aves, perros, gatos, loros).  

---

## 🚀 Mini Proyecto: Sistema de Animales

Se implementó una jerarquía de clases:

- **AnimalBase** → clase padre.  
- **Mamífero** y **Ave** → clases intermedias.  
- **PerroHerencia**, **GatoHerencia**, **Loro** → clases hijas.  

Ejemplo de salida:

```
Firulais, 3 años, tipo de pelo: Corto | Sonido: Guau guau
Michi, 2 años, tipo de pelo: Largo | Sonido: Miau miau
Loro Pepe, 5 años, tipo de plumas: Coloridas | Sonido: ¡Hola humano!
```

---

## 📚 Referencias
- Python Documentation – Classes: https://docs.python.org/3/tutorial/classes.html  
- W3Schools – Python Inheritance: https://www.w3schools.com/python/python_inheritance.asp  
- RealPython – Python Inheritance: https://realpython.com/python-inheritance/  
