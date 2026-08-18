from modelos.usuarios import Usuario


class Gestor:
    def __init__(self):
        self.usuarios = []

    def agregar_usuario(self, nombre, email, rol="Usuario"):
        try:
            if not nombre or not email:
                raise ValueError("Nombre y email son obligatorios")

            usuario = Usuario(nombre, email, rol)
            self.usuarios.append(usuario)
            return f"Usuario {nombre} agregado exitosamente"

        except ValueError as e:
            return f"Error {e}"

    def listar_usuarios(self):
        if not self.usuarios:
            return "No hay usuarios registrados"
        resultado = ""
        for usuario in self.usuarios:
            resultado += str(usuario) + "\n"
            print(usuario)

    def buscar_usuarios(self, email):
        for usuario in self.usuarios:
            if usuario.email == email:
                return usuario
            return "Usuario no encontrado"

    def eliminar_usuario(self, email):
        for usuario in self.usuarios:
            if usuario.email == email:
                self.usuarios.remove(usuario)
                return f"Usuario {usuario.nombre} eliminado"
            return "Usuario no encontrado"
