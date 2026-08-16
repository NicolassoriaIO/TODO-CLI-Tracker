import sys
import json
import datetime

task_JSON = "task.json"

def cargar_tareas():
    try: 
        with open(task_JSON, 'r') as f:
            return json.load(f)
    except FileNotFoundError:   
        return []

def guardar_tareas(tareas):
    try:
        with open(task_JSON, 'w') as f:
            json.dump(tareas, f, indent=4)
    except Exception as e:
        print(f"Error al guardar las tareas: {e}")

def main():
    if len(sys.argv) < 2:
        print("Uso: python task.py <comando> [argumentos]")
        return 
    else:
        comando = sys.argv[1]   
        
    tareas = cargar_tareas()
    
    if comando == "add":
        if len(sys.argv) < 3:
            print("Uso: python task-cli.py add <tarea>")
            return
        if len(tareas) == 0:
            nuevo_id = 1
        else:
            nuevo_id = max(tarea["id"] for tarea in tareas) + 1
        tarea = sys.argv[2]
        fecha_creacion = datetime.datetime.now().isoformat()
        tareas.append({"id": nuevo_id, "description": tarea, "status": "todo", "createdAt": fecha_creacion, "updatedAt": fecha_creacion})
        guardar_tareas(tareas)
        print(f"Task added successfully: (ID: {nuevo_id})")
    elif comando == "list":
        if len(tareas) == 0:
            print("No hay tareas registradas.")
            return
        
        if len(sys.argv) < 3:
            for tarea in tareas:
                print(f"ID: {tarea['id']}, Description: {tarea['description']}, Status: {tarea['status']}")
            return
        else:
            filtro = sys.argv[2]
            cont = 0
            for tarea in tareas:
                if tarea['status'] == filtro:
                    print(f"ID: {tarea['id']}, Description: {tarea['description']}, Status: {tarea['status']}")
                    cont += 1  
            if cont == 0:
                print(f"No hay tareas con el estado '{filtro}'.")
    elif comando == "delete":
        if len(sys.argv) < 3:
            print("Uso: python task-cli.py delete <id>")
            return
        try:
            id_por_eliminar = int(sys.argv[2])
        except ValueError:
            print("El ID debe ser un número entero.")
            return
        for tarea in tareas:
            if tarea['id'] == id_por_eliminar:
                tareas.remove(tarea)
                guardar_tareas(tareas)
                print(f"Tarea con ID {id_por_eliminar} eliminada exitosamente.")
                return     
        else:
            print(f"No se encontró ninguna tarea con ID {id_por_eliminar}.")
    elif comando == "mark-done":
        if len(sys.argv) < 3:
            print("Uso: python task-cli.py mark-done <id>")
            return
        try:
            id_elegido = int(sys.argv[2])
        except ValueError:
            print("El ID debe ser un número entero.")
            return
        for tarea in tareas:
            if tarea['id'] == id_elegido:
                tarea['status'] = 'done'
                tarea['updatedAt'] = datetime.datetime.now().isoformat()
                guardar_tareas(tareas)
                print(f"Tarea con ID {id_elegido} marcada como 'done'.")
                return
        else:
            print(f"No se encontró ninguna tarea con ID {id_elegido}.")
    
    elif comando == "mark-in-progress":
        if len(sys.argv) < 3:
            print("Uso: python task-cli.py mark-in-progress <id>")
            return
        try:
            id_elegido = int(sys.argv[2])
        except ValueError:
            print("El ID debe ser un número entero.")
            return
        for tarea in tareas:
            if tarea['id'] == id_elegido:
                tarea['status'] = 'in-progress'
                tarea['updatedAt'] = datetime.datetime.now().isoformat()
                guardar_tareas(tareas)
                print(f"Tarea con ID {id_elegido} marcada como 'in-progress'.")
                return
        else:
            print(f"No se encontró ninguna tarea con ID {id_elegido}.")
    
    elif comando == "update":
        if len(sys.argv) < 4:
            print("Uso: python task-cli.py update <id> <nueva_descripcion>")
            return
        try:
            id_elegido = int(sys.argv[2])
        except ValueError:
            print("El ID debe ser un número entero.")
            return
        nueva_descripcion = sys.argv[3]
        for tarea in tareas:
            if tarea['id'] == id_elegido:
                tarea['description'] = nueva_descripcion
                tarea['updatedAt'] = datetime.datetime.now().isoformat()
                guardar_tareas(tareas)
                print(f"Tarea con ID {id_elegido} actualizada exitosamente.")
                return
        else:
            print(f"No se encontró ninguna tarea con ID {id_elegido}.")
            
    else:
        print("Comando no reconocido. Comandos disponibles: add, list, delete, mark-done, mark-in-progress, update.")
    

if __name__ == "__main__":
    main()
