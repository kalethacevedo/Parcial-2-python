
usuarios = []
tareas = []
contador_tareas = 1


def crear_usuario():
    print("\n--- Crear Nuevo Usuario ---")
    nombre = input("Ingrese el nombre completo: ")
    cedula = input("Ingrese la cédula: ")
    
    for usuario in usuarios:
        if usuario['cedula'] == cedula:
            print("Error: Ya existe un usuario con esa cédula")
            return
    
    contacto = input("Ingrese el teléfono o email: ")
    rol = input("Ingrese el rol: ")
    
    nuevo_usuario = {
        'nombre': nombre,
        'cedula': cedula,
        'contacto': contacto,
        'rol': rol
    }
    
    usuarios.append(nuevo_usuario)
    print("Usuario creado exitosamente!")


def consultar_usuarios():
    print("\n--- Lista de Usuarios ---")
    
    if len(usuarios) == 0:
        print("No hay usuarios registrados")
        return
    
    for i, usuario in enumerate(usuarios, 1):
        print(f"\nUsuario {i}:")
        print(f"  Nombre: {usuario['nombre']}")
        print(f"  Cédula: {usuario['cedula']}")
        print(f"  Contacto: {usuario['contacto']}")
        print(f"  Rol: {usuario['rol']}")


def buscar_usuario_por_cedula(cedula):
    for usuario in usuarios:
        if usuario['cedula'] == cedula:
            return usuario
    return None


def actualizar_usuario():
    print("\n--- Actualizar Usuario ---")
    
    if len(usuarios) == 0:
        print("No hay usuarios registrados")
        return
    
    cedula = input("Ingrese la cédula del usuario a actualizar: ")
    usuario = buscar_usuario_por_cedula(cedula)
    
    if usuario is None:
        print("Usuario no encontrado")
        return
    
    print(f"\nUsuario encontrado: {usuario['nombre']}")
    print("Ingrese los nuevos datos (presione Enter para mantener el valor actual)")
    
    nuevo_nombre = input(f"Nombre [{usuario['nombre']}]: ")
    if nuevo_nombre:
        usuario['nombre'] = nuevo_nombre
    
    nuevo_contacto = input(f"Contacto [{usuario['contacto']}]: ")
    if nuevo_contacto:
        usuario['contacto'] = nuevo_contacto
    
    nuevo_rol = input(f"Rol [{usuario['rol']}]: ")
    if nuevo_rol:
        usuario['rol'] = nuevo_rol
    
    print("Usuario actualizado exitosamente!")


def eliminar_usuario():
    print("\n--- Eliminar Usuario ---")
    
    if len(usuarios) == 0:
        print("No hay usuarios registrados")
        return
    
    cedula = input("Ingrese la cédula del usuario a eliminar: ")
    usuario = buscar_usuario_por_cedula(cedula)
    
    if usuario is None:
        print("Usuario no encontrado")
        return
    
    confirmacion = input(f"¿Está seguro de eliminar a {usuario['nombre']}? (s/n): ")
    if confirmacion.lower() == 's':
        usuarios.remove(usuario)
        
        tareas_a_eliminar = []
        for tarea in tareas:
            if tarea['cedula_usuario'] == cedula:
                tareas_a_eliminar.append(tarea)
        
        for tarea in tareas_a_eliminar:
            tareas.remove(tarea)
        
        print("Usuario y sus tareas eliminados exitosamente!")
    else:
        print("Operación cancelada")


def crear_tarea():
    global contador_tareas
    print("\n--- Crear Nueva Tarea ---")
    
    if len(usuarios) == 0:
        print("Error: Debe registrar usuarios antes de crear tareas")
        return
    
    cedula = input("Ingrese la cédula del usuario: ")
    usuario = buscar_usuario_por_cedula(cedula)
    
    if usuario is None:
        print("Error: Usuario no encontrado")
        return
    
    descripcion = input("Ingrese la descripción de la tarea: ")
    fecha_limite = input("Ingrese la fecha límite (DD/MM/AAAA): ")
    
    estados_validos = ('Pendiente', 'En Progreso', 'Completada')
    
    print("\nEstados disponibles:")
    for i, estado in enumerate(estados_validos, 1):
        print(f"{i}. {estado}")
    
    opcion_estado = input("Seleccione el estado (1-3): ")
    
    if opcion_estado == '1':
        estado = estados_validos[0]
    elif opcion_estado == '2':
        estado = estados_validos[1]
    elif opcion_estado == '3':
        estado = estados_validos[2]
    else:
        estado = estados_validos[0]
    
    nueva_tarea = {
        'id': contador_tareas,
        'cedula_usuario': cedula,
        'nombre_usuario': usuario['nombre'],
        'descripcion': descripcion,
        'fecha_limite': fecha_limite,
        'estado': estado
    }
    
    tareas.append(nueva_tarea)
    contador_tareas += 1
    print("Tarea creada exitosamente!")


def consultar_tareas():
    print("\n--- Lista de Todas las Tareas ---")
    
    if len(tareas) == 0:
        print("No hay tareas registradas")
        return
    
    for tarea in tareas:
        print(f"\nTarea ID: {tarea['id']}")
        print(f"  Usuario: {tarea['nombre_usuario']} ({tarea['cedula_usuario']})")
        print(f"  Descripción: {tarea['descripcion']}")
        print(f"  Fecha límite: {tarea['fecha_limite']}")
        print(f"  Estado: {tarea['estado']}")


def consultar_tareas_por_usuario():
    print("\n--- Consultar Tareas por Usuario ---")
    
    if len(tareas) == 0:
        print("No hay tareas registradas")
        return
    
    cedula = input("Ingrese la cédula del usuario: ")
    tareas_usuario = []
    
    for tarea in tareas:
        if tarea['cedula_usuario'] == cedula:
            tareas_usuario.append(tarea)
    
    if len(tareas_usuario) == 0:
        print("Este usuario no tiene tareas asignadas")
        return
    
    print(f"\nTareas de {tareas_usuario[0]['nombre_usuario']}:")
    for tarea in tareas_usuario:
        print(f"\nTarea ID: {tarea['id']}")
        print(f"  Descripción: {tarea['descripcion']}")
        print(f"  Fecha límite: {tarea['fecha_limite']}")
        print(f"  Estado: {tarea['estado']}")


def consultar_tareas_por_estado():
    print("\n--- Consultar Tareas por Estado ---")
    
    if len(tareas) == 0:
        print("No hay tareas registradas")
        return
    
    print("\n1. Pendiente")
    print("2. En Progreso")
    print("3. Completada")
    opcion = input("Seleccione el estado (1-3): ")
    
    estados = {
        '1': 'Pendiente',
        '2': 'En Progreso',
        '3': 'Completada'
    }
    
    estado_buscar = estados.get(opcion, 'Pendiente')
    tareas_encontradas = []
    
    for tarea in tareas:
        if tarea['estado'] == estado_buscar:
            tareas_encontradas.append(tarea)
    
    if len(tareas_encontradas) == 0:
        print(f"No hay tareas con estado '{estado_buscar}'")
        return
    
    print(f"\nTareas con estado '{estado_buscar}':")
    for tarea in tareas_encontradas:
        print(f"\nTarea ID: {tarea['id']}")
        print(f"  Usuario: {tarea['nombre_usuario']}")
        print(f"  Descripción: {tarea['descripcion']}")
        print(f"  Fecha límite: {tarea['fecha_limite']}")


def actualizar_tarea():
    print("\n--- Actualizar Tarea ---")
    
    if len(tareas) == 0:
        print("No hay tareas registradas")
        return
    
    try:
        id_tarea = int(input("Ingrese el ID de la tarea a actualizar: "))
    except ValueError:
        print("ID inválido")
        return
    
    tarea = None
    for t in tareas:
        if t['id'] == id_tarea:
            tarea = t
            break
    
    if tarea is None:
        print("Tarea no encontrada")
        return
    
    print(f"\nTarea encontrada: {tarea['descripcion']}")
    print("Ingrese los nuevos datos (presione Enter para mantener el valor actual)")
    
    nueva_descripcion = input(f"Descripción [{tarea['descripcion']}]: ")
    if nueva_descripcion:
        tarea['descripcion'] = nueva_descripcion
    
    nueva_fecha = input(f"Fecha límite [{tarea['fecha_limite']}]: ")
    if nueva_fecha:
        tarea['fecha_limite'] = nueva_fecha
    
    print("\nEstados disponibles:")
    print("1. Pendiente")
    print("2. En Progreso")
    print("3. Completada")
    nuevo_estado = input(f"Estado actual: {tarea['estado']} - Nuevo estado (1-3, Enter para mantener): ")
    
    estados = {'1': 'Pendiente', '2': 'En Progreso', '3': 'Completada'}
    if nuevo_estado in estados:
        tarea['estado'] = estados[nuevo_estado]
    
    print("Tarea actualizada exitosamente!")


def eliminar_tarea():
    print("\n--- Eliminar Tarea ---")
    
    if len(tareas) == 0:
        print("No hay tareas registradas")
        return
    
    try:
        id_tarea = int(input("Ingrese el ID de la tarea a eliminar: "))
    except ValueError:
        print("ID inválido")
        return
    
    tarea = None
    for t in tareas:
        if t['id'] == id_tarea:
            tarea = t
            break
    
    if tarea is None:
        print("Tarea no encontrada")
        return
    
    confirmacion = input(f"¿Está seguro de eliminar la tarea '{tarea['descripcion']}'? (s/n): ")
    if confirmacion.lower() == 's':
        tareas.remove(tarea)
        print("Tarea eliminada exitosamente!")
    else:
        print("Operación cancelada")


def generar_reporte():
    print("\n========== REPORTE GENERAL ==========")
    print(f"Total de usuarios registrados: {len(usuarios)}")
    print(f"Total de tareas registradas: {len(tareas)}")
    
    conteo_estados = {
        'Pendiente': 0,
        'En Progreso': 0,
        'Completada': 0
    }
    
    for tarea in tareas:
        estado = tarea['estado']
        if estado in conteo_estados:
            conteo_estados[estado] += 1
    
    print("\nTareas por estado:")
    print(f"  Pendientes: {conteo_estados['Pendiente']}")
    print(f"  En Progreso: {conteo_estados['En Progreso']}")
    print(f"  Completadas: {conteo_estados['Completada']}")
    
    print("\nDetalle de tareas por usuario:")
    for usuario in usuarios:
        tareas_usuario = 0
        for tarea in tareas:
            if tarea['cedula_usuario'] == usuario['cedula']:
                tareas_usuario += 1
        print(f"  {usuario['nombre']}: {tareas_usuario} tarea(s)")
    
    print("=====================================")


def menu_usuarios():
    while True:
        print("\n===== MENÚ USUARIOS =====")
        print("1. Crear usuario")
        print("2. Consultar usuarios")
        print("3. Actualizar usuario")
        print("4. Eliminar usuario")
        print("5. Volver al menú principal")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            crear_usuario()
        elif opcion == '2':
            consultar_usuarios()
        elif opcion == '3':
            actualizar_usuario()
        elif opcion == '4':
            eliminar_usuario()
        elif opcion == '5':
            break
        else:
            print("Opción inválida")


def menu_tareas():
    while True:
        print("\n===== MENÚ TAREAS =====")
        print("1. Crear tarea")
        print("2. Consultar todas las tareas")
        print("3. Consultar tareas por usuario")
        print("4. Consultar tareas por estado")
        print("5. Actualizar tarea")
        print("6. Eliminar tarea")
        print("7. Generar reporte")
        print("8. Volver al menú principal")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            crear_tarea()
        elif opcion == '2':
            consultar_tareas()
        elif opcion == '3':
            consultar_tareas_por_usuario()
        elif opcion == '4':
            consultar_tareas_por_estado()
        elif opcion == '5':
            actualizar_tarea()
        elif opcion == '6':
            eliminar_tarea()
        elif opcion == '7':
            generar_reporte()
        elif opcion == '8':
            break
        else:
            print("Opción inválida")


def menu_principal():
    print("========================================")
    print("  SISTEMA DE CONTROL DE TAREAS")
    print("========================================")
    
    while True:
        print("\n===== MENÚ PRINCIPAL =====")
        print("1. Gestionar Usuarios")
        print("2. Gestionar Tareas")
        print("3. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == '1':
            menu_usuarios()
        elif opcion == '2':
            menu_tareas()
        elif opcion == '3':
            print("\n¡Gracias por usar el sistema!")
            print("Hasta pronto")
            break
        else:
            print("Opción inválida, intente nuevamente")


if __name__ == "__main__":
    menu_principal()