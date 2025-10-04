import json
class Tarea:
    def __init__(self, id, titulo, descripcion, fecha, prioridad, estado="Pendiente"):
        self.id = id
        self.titulo = titulo
        self.descripcion = descripcion
        self.fecha = fecha
        self.prioridad = prioridad
        self.estado = estado

    def __str__(self):
        return f"[{self.id}] {self.titulo} - {self.descripcion} | {self.estado} | Prioridad: {self.prioridad} | Fecha: {self.fecha}"
class GestorTareas:
    def __init__(self):
        self.tareas = []
        self.cargar()
    def guardar(self):
        with open("tareas.json", "w") as f:
            json.dump([t.__dict__ for t in self.tareas], f, indent=4)
    def cargar(self):
        try:
            with open("tareas.json", "r") as f:
                datos = json.load(f)
                self.tareas = [Tarea(**t) for t in datos]
        except FileNotFoundError:
            self.tareas = []
    def crear(self, titulo, desc, fecha, prioridad):
        id = len(self.tareas) + 1
        tarea = Tarea(id, titulo, desc, fecha, prioridad)
        self.tareas.append(tarea)
        self.guardar()
    def mostrar(self):
        if not self.tareas:
            print("No hay tareas registradas.")
        for t in self.tareas:
            print(t)
    def actualizar_estado(self, id, nuevo_estado):
        for t in self.tareas:
            if t.id == id:
                t.estado = nuevo_estado
                self.guardar()
                return True
        return False
    def eliminar(self, id):
        self.tareas = [t for t in self.tareas if t.id != id]
        self.guardar()

# --- Menú interactivo ---
def menu():
    gestor = GestorTareas()
    while True:
        print("\n--- Gestor de Tareas ---")
        print("1. Crear tarea")
        print("2. Mostrar tareas")
        print("3. Actualizar estado")
        print("4. Eliminar tarea")
        print("5. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            titulo = input("Título: ")
            desc = input("Descripción: ")
            fecha = input("Fecha (YYYY-MM-DD): ")
            prioridad = input("Prioridad (Alta/Media/Baja): ")
            gestor.crear(titulo, desc, fecha, prioridad)
            print(" Tarea creada con éxito.")
        elif opcion == "2":
            gestor.mostrar()
        elif opcion == "3":
            id = int(input("ID de la tarea a actualizar: "))
            estado = input("Nuevo estado (Pendiente/En Progreso/Completada): ")
            if gestor.actualizar_estado(id, estado):
                print(" Estado actualizado.")
            else:
                print(" Tarea no encontrada.")
        elif opcion == "4":
            id = int(input("ID de la tarea a eliminar: "))
            gestor.eliminar(id)
            print(" Tarea eliminada.")
        elif opcion == "5":
            break
        else:
            print("Opción inválida.")

menu()