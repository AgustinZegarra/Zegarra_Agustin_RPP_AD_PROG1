from funciones import *
estudiantes = lista_estudiantes()

calificaciones = lista_matriz_calificaciones()

materias = lista_materias()

bandera = True

while bandera:

    opciones_menu = pedir_menu()

    if opciones_menu == "1":
        opcion_materia = pedir_materia()
        listar_estudiantes_y_calificaciones_de_materia(opcion_materia, materias, estudiantes, calificaciones)
        pausar()
    if opciones_menu == "2":
        buscar_nota_max_y_min_general(materias, estudiantes, calificaciones)
        pausar()
    if opciones_menu == "3":
        mostrar_estudiantes_ordenados_promedio(estudiantes, calificaciones)
        pausar()
    if opciones_menu == "4":
        despedida()
        bandera = False

