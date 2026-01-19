# Test.py
# Pruebas unitarias del sistema.
# Verifica registro, búsqueda, duplicados, exportación CSV, guardado y carga JSON.

import unittest
import os
import tempfile
import json

from ClaseContacto import clase_contacto
from ClaseGestor import clase_gestor


class TestClaseGestor(unittest.TestCase):

    def test_registrar_contacto(self):
        gestor = clase_gestor()
        contacto = clase_contacto("Ana", "123", "ana@mail.com", "Calle 1")
        self.assertTrue(gestor.agregar_contacto(contacto))

    def test_buscar_por_telefono(self):
        gestor = clase_gestor()
        gestor.agregar_contacto(clase_contacto("Ana", "123", "ana@mail.com", "Calle 1"))

        encontrado = gestor.buscar_telefono("123")
        self.assertIsNotNone(encontrado)
        self.assertEqual(encontrado.get_nombre(), "Ana")

    def test_telefono_duplicado(self):
        gestor = clase_gestor()
        gestor.agregar_contacto(clase_contacto("Ana", "123", "ana@mail.com", "Calle 1"))
        resultado = gestor.agregar_contacto(clase_contacto("Luis", "123", "luis@mail.com", "Calle 2"))
        self.assertIsInstance(resultado, str)

    def test_exportar_csv(self):
        gestor = clase_gestor()
        gestor.agregar_contacto(clase_contacto("Ana", "123", "ana@mail.com", "Calle 1"))

        with tempfile.TemporaryDirectory() as tmp:
            ruta = os.path.join(tmp, "contactos.csv")
            self.assertTrue(gestor.exportar_csv(ruta))
            self.assertTrue(os.path.exists(ruta))

            with open(ruta, "r", encoding="utf-8") as f:
                contenido = f.read()

            self.assertIn("nombre,telefono,correo,direccion", contenido)
            self.assertIn("Ana,123,ana@mail.com,Calle 1", contenido)

    def test_guardar_y_cargar_json(self):
        gestor = clase_gestor()
        gestor.agregar_contacto(clase_contacto("Ana", "123", "ana@mail.com", "Calle 1"))
        gestor.agregar_contacto(clase_contacto("Luis", "456", "luis@mail.com", "Calle 2"))

        with tempfile.TemporaryDirectory() as tmp:
            ruta = os.path.join(tmp, "contactos.json")

            self.assertTrue(gestor.guardar_json(ruta))
            self.assertTrue(os.path.exists(ruta))

            with open(ruta, "r", encoding="utf-8") as f:
                data = json.load(f)

            self.assertEqual(len(data), 2)

            gestor2 = clase_gestor()
            self.assertTrue(gestor2.cargar_json(ruta))

            self.assertIsNotNone(gestor2.buscar_telefono("123"))
            self.assertIsNotNone(gestor2.buscar_telefono("456"))


if __name__ == "__main__":
    unittest.main()
