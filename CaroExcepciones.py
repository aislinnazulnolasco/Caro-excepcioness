class GestorPacientes:
    def __init__(self):
        self._pacientes = {}

    def agregar_paciente(self, id_paciente, nombre):
        try:
            if not isinstance(id_paciente, int):
                raise ValueError("El ID debe ser un número entero.")
            
            if not nombre.strip():
                raise ValueError("El nombre no puede estar vacío.")
            
            self._pacientes[id_paciente] = nombre
            print(f"Éxito: Paciente {nombre} registrado correctamente.")
            
        except ValueError as e:
            print(f"Error de validación: {e}")

    def buscar_paciente(self, id_paciente):
        try:
            return self._pacientes[id_paciente]
        except KeyError:
            return f"Error: No se encontró un paciente con ID {id_paciente}."

if __name__ == "__main__":
    db = GestorPacientes()

    db.agregar_paciente(101, "Carolina Cruz")
    db.agregar_paciente("ABC", "Juan Pérez")
    db.agregar_paciente(102, "")

    print(f"Resultado búsqueda 101: {db.buscar_paciente(101)}")
    print(f"Resultado búsqueda 999: {db.buscar_paciente(999)}")