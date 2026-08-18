from Servicios.gestor import Gestor


def mostrar_menu():
    print("\n======Sistema de Usuarios========")
    print("1. Agregar usuario")
    print("2. Listar usuario")
    print("3. Buscar usuario")
    print("4. Eliminar usuario")
    print("5. Salir")
    print("====================================")


def main():
    gestor = Gestor()

    while True:
        mostrar_menu()
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            nombre = input("Nombre: ")
            email = input("Email: ")
            rol = input("Rol: usuario/admin): ")
            print(gestor.agregar_usuario(nombre, email, rol))

        elif opcion == "2":
            gestor.listar_usuarios()

        elif opcion == "3":
            email = input("email a buscar: ")
            print(gestor.buscar_usuarios(email))

        elif opcion == "4":
            email = input("email a elimiar: ")
            print(gestor.eliminar_usuario(email))

        elif opcion == "5":
            print("Hasta luego")
            break

        else:
            print("Opcion invalida")


main()
