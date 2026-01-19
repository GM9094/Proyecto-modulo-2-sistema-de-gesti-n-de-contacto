# Interfaz.py
# Interfaz por consola para interactuar con el sistema.
# Carga contactos desde JSON al iniciar y guarda en JSON al salir.

from ClaseContacto import clase_contacto
from ClaseGestor import clase_gestor


def interface_menu():
    # Muestra el menú principal
    print("\n------ SISTEMA DE GESTIÓN DE CONTACTOS ------")
    print("(1) Buscar contacto por Teléfono")
    print("(2) Buscar contacto por Nombre")
    print("(3) Agregar nuevo contacto")
    print("(4) Modificar contacto")
    print("(5) Eliminar contacto por Teléfono")
    print("(6) Imprimir lista de contactos")
    print("(7) Exportar contactos a CSV")
    print("(8) Importar contactos desde CSV")
    print("(0) Salir")


def ingresar_valor(mensaje):
    # Solicita un valor y no permite que sea vacío
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print("El valor no puede estar vacío.")


def main():
    # Se crea el gestor y se intenta cargar contactos guardados previamente
    gestor = clase_gestor()
    gestor.cargar_json()

    while True:
        interface_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            telefono = ingresar_valor("Teléfono a buscar: ")
            contacto = gestor.buscar_telefono(telefono)
            print(contacto if contacto else "Contacto no encontrado.")

        elif opcion == "2":
            nombre = ingresar_valor("Nombre a buscar: ")
            resultados = gestor.buscar_nombre(nombre)

            if resultados:
                for c in resultados:
                    print(c)
            else:
                print("No se encontraron contactos.")

        elif opcion == "3":
            nombre = ingresar_valor("Nombre: ")
            telefono = ingresar_valor("Teléfono: ")
            correo = ingresar_valor("Correo: ")
            direccion = ingresar_valor("Dirección: ")

            contacto = clase_contacto(nombre, telefono, correo, direccion)
            resultado = gestor.agregar_contacto(contacto)

            if resultado is True:
                print("Contacto agregado correctamente.")
            else:
                print(resultado)

        elif opcion == "4":
            telefono = ingresar_valor("Teléfono del contacto a editar: ")

            print("Deje el campo vacío si no desea modificarlo.")
            nombre_nuevo = input("Nuevo nombre: ").strip() or None
            telefono_nuevo = input("Nuevo teléfono: ").strip() or None
            correo_nuevo = input("Nuevo correo: ").strip() or None
            direccion_nueva = input("Nueva dirección: ").strip() or None

            exito = gestor.editar_contacto(
                telefono,
                nombre_nuevo,
                telefono_nuevo,
                correo_nuevo,
                direccion_nueva
            )

            print("Contacto actualizado." if exito else "No se pudo actualizar.")

        elif opcion == "5":
            telefono = ingresar_valor("Teléfono a eliminar: ")
            print(
                "Contacto eliminado."
                if gestor.eliminar_telefono(telefono)
                else "Contacto no encontrado."
            )

        elif opcion == "6":
            contactos = gestor.copiar_lista()
            if contactos:
                for c in contactos:
                    print(c)
            else:
                print("No hay contactos registrados.")

        elif opcion == "7":
            ruta = input("Nombre del archivo CSV (enter para contactos.csv): ").strip()
            if not ruta:
                ruta = "contactos.csv"

            if gestor.exportar_csv(ruta):
                print("Contactos exportados correctamente.")
            else:
                print("Error al exportar contactos.")

        elif opcion == "8":
            ruta = ingresar_valor("Ruta del archivo CSV a importar: ")

            if gestor.importar_csv(ruta):
                print("Contactos importados correctamente.")
            else:
                print("Error al importar contactos.")

        elif opcion == "0":
            # Guardado automático al salir
            gestor.guardar_json()
            print("Contactos guardados. Hasta luego.")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
