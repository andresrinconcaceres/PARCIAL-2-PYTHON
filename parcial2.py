import datetime
import os

usuarios = []
tareas = []
contador_tareas = 1

def mostrar_menu_principal():
    print("\n=== SISTEMA DE CONTROL DE TAREAS ===")
    print("1. Gestión de Usuarios")
    print("2. Gestión de Tareas")
    print("3. Reportes y Consultas")
    print("4. Salir")

def menu_usuarios():
    while True:
        print("\n--- GESTIÓN DE USUARIOS ---")
        print("1. Crear usuario")
        print("2. Listar usuarios")
        print("3. Buscar usuario")
        print("4. Actualizar usuario")
        print("5. Eliminar usuario")
        print("6. Volver al menú principal")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            crear_usuario()
        elif opcion == "2":
            listar_usuarios()
        elif opcion == "3":
            buscar_usuario()
        elif opcion == "4":
            actualizar_usuario()
        elif opcion == "5":
            eliminar_usuario()
        elif opcion == "6":
            break
        else:
            print("Opción inválida")

def menu_tareas():
    while True:
        print("\n--- GESTIÓN DE TAREAS ---")
        print("1. Crear tarea")
        print("2. Listar todas las tareas")
        print("3. Buscar tarea por ID")
        print("4. Actualizar tarea")
        print("5. Eliminar tarea")
        print("6. Filtrar tareas por estado")
        print("7. Volver al menú principal")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            crear_tarea()
        elif opcion == "2":
            listar_todas_tareas()
        elif opcion == "3":
            buscar_tarea_por_id()
        elif opcion == "4":
            actualizar_tarea()
        elif opcion == "5":
            eliminar_tarea()
        elif opcion == "6":
            filtrar_tareas_estado()
        elif opcion == "7":
            break
        else:
            print("Opción inválida")

def menu_reportes():
    while True:
        print("\n--- REPORTES Y CONSULTAS ---")
        print("1. Tareas por usuario")
        print("2. Resumen por estados")
        print("3. Tareas pendientes")
        print("4. Tareas completadas")
        print("5. Volver al menú principal")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            reporte_tareas_usuario()
        elif opcion == "2":
            reporte_resumen_estados()
        elif opcion == "3":
            reporte_tareas_pendientes()
        elif opcion == "4":
            reporte_tareas_completadas()
        elif opcion == "5":
            break
        else:
            print("Opción inválida")

def crear_usuario():
    print("\n--- CREAR NUEVO USUARIO ---")
    id_usuario = input("ID del usuario: ")
    
    for usuario in usuarios:
        if usuario['id'] == id_usuario:
            print("Error: Ya existe un usuario con ese ID")
            return
    
    nombre = input("Nombre completo: ")
    contacto = input("Contacto: ")
    rol = input("Rol: ")
    
    usuario = {
        'id': id_usuario,
        'nombre': nombre,
        'contacto': contacto,
        'rol': rol,
        'fecha_registro': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    usuarios.append(usuario)
    print("Usuario creado exitosamente")

def listar_usuarios():
    print("\n--- LISTA DE USUARIOS ---")
    if not usuarios:
        print("No hay usuarios registrados")
        return
    
    for i, usuario in enumerate(usuarios, 1):
        print(f"{i}. ID: {usuario['id']} | Nombre: {usuario['nombre']} | Rol: {usuario['rol']} | Contacto: {usuario['contacto']}")

def buscar_usuario():
    print("\n--- BUSCAR USUARIO ---")
    id_buscar = input("Ingrese el ID del usuario a buscar: ")
    
    for usuario in usuarios:
        if usuario['id'] == id_buscar:
            print(f"ID: {usuario['id']}")
            print(f"Nombre: {usuario['nombre']}")
            print(f"Contacto: {usuario['contacto']}")
            print(f"Rol: {usuario['rol']}")
            print(f"Fecha registro: {usuario['fecha_registro']}")
            return
    
    print("Usuario no encontrado")

def actualizar_usuario():
    print("\n--- ACTUALIZAR USUARIO ---")
    id_actualizar = input("ID del usuario a actualizar: ")
    
    for usuario in usuarios:
        if usuario['id'] == id_actualizar:
            print("Deje en blanco para mantener el valor actual")
            print(f"Nombre actual: {usuario['nombre']}")
            nuevo_nombre = input("Nuevo nombre: ") or usuario['nombre']
            
            print(f"Contacto actual: {usuario['contacto']}")
            nuevo_contacto = input("Nuevo contacto: ") or usuario['contacto']
            
            print(f"Rol actual: {usuario['rol']}")
            nuevo_rol = input("Nuevo rol: ") or usuario['rol']
            
            usuario['nombre'] = nuevo_nombre
            usuario['contacto'] = nuevo_contacto
            usuario['rol'] = nuevo_rol
            
            print("Usuario actualizado exitosamente")
            return
    
    print("Usuario no encontrado")

def eliminar_usuario():
    print("\n--- ELIMINAR USUARIO ---")
    id_eliminar = input("ID del usuario a eliminar: ")
    
    for i, usuario in enumerate(usuarios):
        if usuario['id'] == id_eliminar:
            tareas_asignadas = [t for t in tareas if t['usuario_id'] == id_eliminar]
            if tareas_asignadas:
                print(f"No se puede eliminar. El usuario tiene {len(tareas_asignadas)} tarea(s) asignada(s)")
                return
            
            usuarios.pop(i)
            print("Usuario eliminado exitosamente")
            return
    
    print("Usuario no encontrado")

def crear_tarea():
    global contador_tareas
    print("\n--- CREAR NUEVA TAREA ---")
    
    if not usuarios:
        print("Error: No hay usuarios registrados")
        return
    
    listar_usuarios()
    usuario_id = input("\nID del usuario asignado: ")
    
    usuario_existe = False
    for usuario in usuarios:
        if usuario['id'] == usuario_id:
            usuario_existe = True
            break
    
    if not usuario_existe:
        print("Error: El usuario no existe")
        return
    
    titulo = input("Título de la tarea: ")
    descripcion = input("Descripción: ")
    
    print("Estados disponibles:")
    print("1. Pendiente")
    print("2. En progreso")
    print("3. Completada")
    
    estado_opcion = input("Seleccione estado (1-3): ")
    estados = {"1": "pendiente", "2": "en progreso", "3": "completada"}
    estado = estados.get(estado_opcion, "pendiente")
    
    print("Prioridades disponibles:")
    print("1. Baja")
    print("2. Media")
    print("3. Alta")
    
    prioridad_opcion = input("Seleccione prioridad (1-3): ")
    prioridades = {"1": "baja", "2": "media", "3": "alta"}
    prioridad = prioridades.get(prioridad_opcion, "media")
    
    fecha_limite = input("Fecha límite (YYYY-MM-DD): ")
    
    tarea = {
        'id': contador_tareas,
        'titulo': titulo,
        'descripcion': descripcion,
        'usuario_id': usuario_id,
        'estado': estado,
        'prioridad': prioridad,
        'fecha_creacion': datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'fecha_limite': fecha_limite,
        'fecha_completada': None
    }
    
    if estado == "completada":
        tarea['fecha_completada'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    tareas.append(tarea)
    print(f"Tarea creada exitosamente con ID: {contador_tareas}")
    contador_tareas += 1

def listar_todas_tareas():
    print("\n--- TODAS LAS TAREAS ---")
    if not tareas:
        print("No hay tareas registradas")
        return
    
    for tarea in tareas:
        usuario_nombre = "Usuario no encontrado"
        for usuario in usuarios:
            if usuario['id'] == tarea['usuario_id']:
                usuario_nombre = usuario['nombre']
                break
        
        print(f"ID: {tarea['id']} | Título: {tarea['titulo']} | Usuario: {usuario_nombre} | Estado: {tarea['estado']} | Prioridad: {tarea['prioridad']}")

def buscar_tarea_por_id():
    print("\n--- BUSCAR TAREA POR ID ---")
    try:
        id_buscar = int(input("ID de la tarea a buscar: "))
    except ValueError:
        print("ID inválido")
        return
    
    for tarea in tareas:
        if tarea['id'] == id_buscar:
            usuario_nombre = "Usuario no encontrado"
            for usuario in usuarios:
                if usuario['id'] == tarea['usuario_id']:
                    usuario_nombre = usuario['nombre']
                    break
            
            print(f"ID: {tarea['id']}")
            print(f"Título: {tarea['titulo']}")
            print(f"Descripción: {tarea['descripcion']}")
            print(f"Usuario asignado: {usuario_nombre} (ID: {tarea['usuario_id']})")
            print(f"Estado: {tarea['estado']}")
            print(f"Prioridad: {tarea['prioridad']}")
            print(f"Fecha creación: {tarea['fecha_creacion']}")
            print(f"Fecha límite: {tarea['fecha_limite']}")
            if tarea['fecha_completada']:
                print(f"Fecha completada: {tarea['fecha_completada']}")
            return
    
    print("Tarea no encontrada")

def actualizar_tarea():
    print("\n--- ACTUALIZAR TAREA ---")
    try:
        id_actualizar = int(input("ID de la tarea a actualizar: "))
    except ValueError:
        print("ID inválido")
        return
    
    for tarea in tareas:
        if tarea['id'] == id_actualizar:
            print("Deje en blanco para mantener el valor actual")
            
            print(f"Título actual: {tarea['titulo']}")
            nuevo_titulo = input("Nuevo título: ") or tarea['titulo']
            
            print(f"Descripción actual: {tarea['descripcion']}")
            nueva_descripcion = input("Nueva descripción: ") or tarea['descripcion']
            
            print("Estados disponibles:")
            print("1. Pendiente")
            print("2. En progreso")
            print("3. Completada")
            nuevo_estado = input("Nuevo estado (1-3, dejar vacío para mantener): ")
            
            if nuevo_estado:
                estados = {"1": "pendiente", "2": "en progreso", "3": "completada"}
                if nuevo_estado in estados:
                    tarea['estado'] = estados[nuevo_estado]
                    if tarea['estado'] == "completada" and not tarea['fecha_completada']:
                        tarea['fecha_completada'] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            print(f"Fecha límite actual: {tarea['fecha_limite']}")
            nueva_fecha = input("Nueva fecha límite (YYYY-MM-DD): ") or tarea['fecha_limite']
            
            tarea['titulo'] = nuevo_titulo
            tarea['descripcion'] = nueva_descripcion
            tarea['fecha_limite'] = nueva_fecha
            
            print("Tarea actualizada exitosamente")
            return
    
    print("Tarea no encontrada")

def eliminar_tarea():
    print("\n--- ELIMINAR TAREA ---")
    try:
        id_eliminar = int(input("ID de la tarea a eliminar: "))
    except ValueError:
        print("ID inválido")
        return
    
    for i, tarea in enumerate(tareas):
        if tarea['id'] == id_eliminar:
            tareas.pop(i)
            print("Tarea eliminada exitosamente")
            return
    
    print("Tarea no encontrada")

def filtrar_tareas_estado():
    print("\n--- FILTRAR TAREAS POR ESTADO ---")
    print("1. Pendientes")
    print("2. En progreso")
    print("3. Completadas")
    
    opcion = input("Seleccione estado (1-3): ")
    estados_filtro = {"1": "pendiente", "2": "en progreso", "3": "completada"}
    estado = estados_filtro.get(opcion)
    
    if not estado:
        print("Opción inválida")
        return
    
    tareas_filtradas = [t for t in tareas if t['estado'] == estado]
    
    if not tareas_filtradas:
        print(f"No hay tareas en estado '{estado}'")
        return
    
    print(f"\n--- TAREAS {estado.upper()} ---")
    for tarea in tareas_filtradas:
        usuario_nombre = "Usuario no encontrado"
        for usuario in usuarios:
            if usuario['id'] == tarea['usuario_id']:
                usuario_nombre = usuario['nombre']
                break
        
        print(f"ID: {tarea['id']} | Título: {tarea['titulo']} | Usuario: {usuario_nombre} | Prioridad: {tarea['prioridad']} | Fecha límite: {tarea['fecha_limite']}")

def reporte_tareas_usuario():
    print("\n--- TAREAS POR USUARIO ---")
    if not usuarios:
        print("No hay usuarios registrados")
        return
    
    for usuario in usuarios:
        tareas_usuario = [t for t in tareas if t['usuario_id'] == usuario['id']]
        print(f"\nUsuario: {usuario['nombre']} (ID: {usuario['id']})")
        print(f"Total tareas: {len(tareas_usuario)}")
        
        if tareas_usuario:
            for tarea in tareas_usuario:
                print(f"  - {tarea['titulo']} [{tarea['estado']}] - {tarea['prioridad']}")
        else:
            print("  Sin tareas asignadas")

def reporte_resumen_estados():
    print("\n--- RESUMEN POR ESTADOS ---")
    if not tareas:
        print("No hay tareas registradas")
        return
    
    estados = {"pendiente": 0, "en progreso": 0, "completada": 0}
    for tarea in tareas:
        estados[tarea['estado']] += 1
    
    total = len(tareas)
    print(f"Total de tareas: {total}")
    for estado, cantidad in estados.items():
        porcentaje = (cantidad / total) * 100 if total > 0 else 0
        print(f"{estado.capitalize()}: {cantidad} ({porcentaje:.1f}%)")

def reporte_tareas_pendientes():
    print("\n--- TAREAS PENDIENTES ---")
    tareas_pendientes = [t for t in tareas if t['estado'] == "pendiente"]
    
    if not tareas_pendientes:
        print("No hay tareas pendientes")
        return
    
    for tarea in tareas_pendientes:
        usuario_nombre = "Usuario no encontrado"
        for usuario in usuarios:
            if usuario['id'] == tarea['usuario_id']:
                usuario_nombre = usuario['nombre']
                break
        
        print(f"ID: {tarea['id']} | Título: {tarea['titulo']} | Usuario: {usuario_nombre} | Prioridad: {tarea['prioridad']} | Fecha límite: {tarea['fecha_limite']}")

def reporte_tareas_completadas():
    print("\n--- TAREAS COMPLETADAS ---")
    tareas_completadas = [t for t in tareas if t['estado'] == "completada"]
    
    if not tareas_completadas:
        print("No hay tareas completadas")
        return
    
    for tarea in tareas_completadas:
        usuario_nombre = "Usuario no encontrado"
        for usuario in usuarios:
            if usuario['id'] == tarea['usuario_id']:
                usuario_nombre = usuario['nombre']
                break
        
        print(f"ID: {tarea['id']} | Título: {tarea['titulo']} | Usuario: {usuario_nombre} | Prioridad: {tarea['prioridad']} | Fecha completada: {tarea['fecha_completada']}")

def main():
    while True:
        mostrar_menu_principal()
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            menu_usuarios()
        elif opcion == "2":
            menu_tareas()
        elif opcion == "3":
            menu_reportes()
        elif opcion == "4":
            print("¡Gracias por usar el sistema!")
            break
        else:
            print("Opción inválida")

if __name__ == "__main__":
    main()