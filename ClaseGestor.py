# ClaseGestor.py
# Contiene la clase clase_gestor, encargada de administrar contactos.
# Usa:
# - Lista: para almacenar todos los contactos
# - Diccionario: para búsquedas rápidas por teléfono
# Agrega persistencia con JSON y permite importar/exportar CSV.

import csv
import json
import os

from ClaseContacto import clase_contacto


class clase_gestor:
    def __init__(self):
        # Lista con todos los contactos (objetos clase_contacto)
        self._contactos = []

        # Diccionario para búsqueda rápida: telefono -> contacto
        self._telefonos = {}

    def agregar_contacto(self, contacto: clase_contacto):
        # Agrega un contacto si su teléfono no está registrado
        telefono = contacto.get_telefono().strip()

        if telefono in self._telefonos:
            return f"El teléfono {telefono} ya está registrado"

        self._contactos.append(contacto)
        self._telefonos[telefono] = contacto
        return True

    def buscar_telefono(self, telefono):
        # Busca un contacto por teléfono usando el diccionario
        return self._telefonos.get(telefono.strip())

    def buscar_nombre(self, nombre):
        # Busca contactos por nombre recorriendo la lista
        nombre = nombre.strip()
        return [c for c in self._contactos if c.get_nombre() == nombre]

    def eliminar_telefono(self, telefono):
        # Elimina un contacto por teléfono
        telefono = telefono.strip()
        contacto = self._telefonos.get(telefono)

        if contacto is None:
            return False

        self._contactos.remove(contacto)
        del self._telefonos[telefono]
        return True

    def editar_contacto(
        self,
        telefono,
        nombre_nuevo=None,
        telefono_nuevo=None,
        correo_nuevo=None,
        direccion_nueva=None
    ):
        # Edita un contacto buscando por su teléfono actual
        telefono = telefono.strip()
        contacto = self._telefonos.get(telefono)

        if contacto is None:
            return False

        # Si se quiere cambiar el teléfono, hay que validar y actualizar el diccionario
        if telefono_nuevo:
            telefono_nuevo = telefono_nuevo.strip()

            if telefono_nuevo != telefono and telefono_nuevo in self._telefonos:
                return False

            del self._telefonos[telefono]
            contacto.set_telefono(telefono_nuevo)
            self._telefonos[telefono_nuevo] = contacto

        # Actualización de otros campos
        if nombre_nuevo:
            contacto.set_nombre(nombre_nuevo)

        if correo_nuevo:
            contacto.set_correo(correo_nuevo)

        if direccion_nueva:
            contacto.set_direccion(direccion_nueva)

        return True

    def copiar_lista(self):
        # Retorna una copia de la lista para evitar modificaciones externas
        return list(self._contactos)

    def exportar_csv(self, ruta_archivo="contactos.csv"):
        # Exporta los contactos actuales a un archivo CSV
        try:
            with open(ruta_archivo, mode="w", newline="", encoding="utf-8") as archivo:
                writer = csv.writer(archivo)

                # Encabezados
                writer.writerow(["nombre", "telefono", "correo", "direccion"])

                # Filas
                for c in self._contactos:
                    writer.writerow([
                        c.get_nombre(),
                        c.get_telefono(),
                        c.get_correo(),
                        c.get_direccion()
                    ])

            return True
        except Exception:
            return False

    def importar_csv(self, ruta_archivo):
        # Importa contactos desde un CSV con encabezados:
        # nombre,telefono,correo,direccion
        # Si el teléfono ya existe, el contacto se omite
        try:
            with open(ruta_archivo, mode="r", encoding="utf-8") as archivo:
                reader = csv.DictReader(archivo)

                # Validación simple de columnas esperadas
                columnas_esperadas = {"nombre", "telefono", "correo", "direccion"}
                if reader.fieldnames is None:
                    return False

                if set(reader.fieldnames) < columnas_esperadas:
                    return False

                for fila in reader:
                    telefono = str(fila["telefono"]).strip()

                    if not telefono:
                        continue

                    if telefono in self._telefonos:
                        continue

                    contacto = clase_contacto(
                        str(fila["nombre"]).strip(),
                        telefono,
                        str(fila["correo"]).strip(),
                        str(fila["direccion"]).strip()
                    )

                    self._contactos.append(contacto)
                    self._telefonos[telefono] = contacto

            return True
        except Exception:
            return False

    def guardar_json(self, ruta_archivo="contactos.json"):
        # Guarda los contactos en un archivo JSON para persistencia
        try:
            data = []

            for c in self._contactos:
                data.append({
                    "nombre": c.get_nombre(),
                    "telefono": c.get_telefono(),
                    "correo": c.get_correo(),
                    "direccion": c.get_direccion()
                })

            with open(ruta_archivo, "w", encoding="utf-8") as archivo:
                json.dump(data, archivo, indent=4, ensure_ascii=False)

            return True
        except Exception:
            return False

    def cargar_json(self, ruta_archivo="contactos.json"):
        # Carga contactos desde JSON si el archivo existe
        # Si el teléfono ya existe, el contacto se omite
        if not os.path.exists(ruta_archivo):
            return False

        try:
            with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                data = json.load(archivo)

            if not isinstance(data, list):
                return False

            for item in data:
                telefono = str(item.get("telefono", "")).strip()

                if not telefono:
                    continue

                if telefono in self._telefonos:
                    continue

                contacto = clase_contacto(
                    str(item.get("nombre", "")).strip(),
                    telefono,
                    str(item.get("correo", "")).strip(),
                    str(item.get("direccion", "")).strip()
                )

                self._contactos.append(contacto)
                self._telefonos[telefono] = contacto

            return True
        except Exception:
            return False
