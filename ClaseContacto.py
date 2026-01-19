# ClaseContacto.py
# Define la clase que representa un contacto individual.
# Aplica principios de Programación Orientada a Objetos y encapsulación.

class clase_contacto:
    def __init__(self, nombre, telefono, correo, direccion):
        # Atributos del contacto
        # Se usa el prefijo _ como convención para indicar uso interno
        self._nombre = nombre
        self._telefono = telefono
        self._correo = correo
        self._direccion = direccion

    # Métodos getter: permiten acceder a los atributos
    def get_nombre(self):
        return self._nombre

    def get_telefono(self):
        return self._telefono

    def get_correo(self):
        return self._correo

    def get_direccion(self):
        return self._direccion

    # Métodos setter: permiten modificar los atributos
    def set_nombre(self, nuevo_nombre):
        self._nombre = nuevo_nombre

    def set_telefono(self, nuevo_telefono):
        self._telefono = nuevo_telefono

    def set_correo(self, nuevo_correo):
        self._correo = nuevo_correo

    def set_direccion(self, nueva_direccion):
        self._direccion = nueva_direccion

    # Método especial que define cómo se muestra el objeto como texto
    def __str__(self):
        return (
            f"Nombre: {self._nombre}, "
            f"Teléfono: {self._telefono}, "
            f"Correo: {self._correo}, "
            f"Dirección: {self._direccion}"
        )
