def lista_estudiantes()->list:
    """
    Devuelve una lista con los nombres de los estudiantes

    Parámetros:
        Ninguno

    Retorna:
        list
    """

    estudiantes = ["ana", "Luis", "Maria", "Carlos", "Sofia"]
    return estudiantes

def lista_matriz_calificaciones()->list:
    """
    Devuelve una matriz con las calificaciones de los estudiantes
    en cada materia, Cada fila representa a un estudiante y cada columna a una materia.

    Parámetros:
        Ninguno

    Retorna:
        list
    """
    #matriz de calificaciones #cada fila es un estudiante #cada columna una materia
    calificaciones = [
        [8,7,9],  #ana
        [6,5,7],  #luis
        [9,9,10], #maria
        [4,6,5],  #carlos
        [7,8,8]   #sofia
    ]  #M #H #C
    return calificaciones

def lista_materias ()->list:
    """
    Devuelve una lista con los nombres de las materias

    Parámetros:
        Ninguno

    Retorna:
        list
    """
    materias = ["Matematicas", "Historia", "Ciencias"]
    return materias

def printear_menu ():

    '''
    Muestra el menú principal con las opciones disponibles para el usuario.

    Parametros:
    - None

    Return :
    - None, La función imprime el menú de opciones
    '''

    print("-----Menu de Opciones-----\n" \
    "1- Seleccionar una materia y listar las calificaciones de los estudiantes correspondientes\n" \
    "2- Listar al estudiante con la calificacion mas alta y mas baja de todas las materias \n" \
    "3- Mostrar a los estudiantes ordenados por promedio de calificaciones (menor a mayor)\n" \
    "4- Salir")

def printear_menu_materias():

    '''
    Muestra el submenú 1 con las opciones disponibles para el usuario.

    Parametros:
    - None

    Return :
    - None, La función imprime el menú de opciones
    '''

    print("-----Menu de Materias-----\n" \
    "1- Matematicas\n" \
    "2- Historia \n" \
    "3- Ciencia\n" \
    )

def pausar():
    """
    Pausa la ejecución del programa hasta que el usuario presione la tecla ENTER

    Parámetros:
        Ninguno

    Retorna:
        None
    """
    
    input("\nPresione ENTER para continuar...")

def pedir_menu ()->str:
    """
    Printea el menu, pide al usuario una opcion y la verifica

    Parámetros:
        Ninguno

    Retorna:
        str
    """

    printear_menu()
    opciones_menu = input("Ingrese una opcion(1,2,3,4): ")
    opciones_menu = verificacion_menu(opciones_menu)

    return opciones_menu

def verificacion_menu(opcion:str)->str:
    """
    Verifica que la opción ingresada por el usuario en el menú principal
    sea válida (entre 1 y 4), Si no lo es, solicita nuevamente la entrada

    Parámetros:
        str: Opción ingresada por el usuario.

    Retorna:
        str: Opción válida
    """
    while  opcion != "1" and opcion != "2" and opcion != "3" and opcion != "4":
        opcion = input("Error. ingrese una opcion valida (1,2,3,4): ")

    return opcion

def verificacion_submenu_1 (opcion:str)->str:
    """
    Verifica que la opción ingresada por el usuario en el submenú de materias
    sea válida (entre 1 y 3), Si no lo es, solicita nuevamente la entrada

    Parámetros:
        str: Opción ingresada por el usuario en el submenú.

    Retorna:
        str: Opción válida 
    """
    while  opcion != "1" and opcion != "2" and opcion != "3":
        opcion = input("Error. ingrese una opcion valida (1,2,3,): ")

    return opcion

def pedir_materia()->str: 
    """
    Muestra el submenú de materias y solicita al usuario que seleccione una opción.
    Verifica que la opción sea válida antes de devolverla

    Parámetros:
        Ninguno

    Retorna:
        str: Opción seleccionada
    """

    printear_menu_materias()
    materia = input("Seleccione una opcion(1,2,3): ")
    materia = verificacion_submenu_1(materia)

    return materia


def listar_estudiantes_y_calificaciones_de_materia(opcion_materia:str, materias:list, estudiantes:list, calificaciones:list):
    """
    Muestra por pantalla la lista de estudiantes junto con sus calificaciones
    correspondientes a la materia seleccionada

    Parámetros:
        str: Opción elegida por el usuario
        list: Lista con los nombres de las materias
        list: Lista con los nombres de los estudiantes
        list: Matriz de las calificaciones de un estudiante para todas las materias

    Retorna:
        None
    """

    indice_materia = int(opcion_materia) - 1

    print(f"\n--- Las notas en la materia {materias[indice_materia]}  ---")

    for i in range(len(estudiantes)):
        print(f"{estudiantes[i]}, {calificaciones[i][indice_materia]}")

def buscar_nota_max_y_min_general(materia:list, estudiantes:list, calificaciones:list):
    """
    Busca y muestra la calificación más alta y la más baja considerando todas las materias
    y todos los estudiantes, Indica también a qué estudiante y materia pertenece cada nota

    Parámetros:
        list: Lista con los nombres de las materias
        list: Lista con los nombres de los estudiantes
        list: Matriz de calificaciones de un estudiante y cada columna una materia

    Retorna:
        None
    """

    nota_maxima = calificaciones[0][0]
    nota_minima = calificaciones[0][0]
    estudiante_maximo = estudiantes[0]
    estudiante_minimo = estudiantes[0]
    materia_maxima = materia [0]
    materia_minima = materia[0]

    #recorrido para buscar max y minimo
    for i in range (len(estudiantes)):
        for j in range (len(calificaciones[i])):

            if calificaciones[i][j] > nota_maxima: #si encuentro una calif mayor actualizo el mi variable
                nota_maxima = calificaciones[i][j]
                estudiante_maximo = estudiantes[i]
                materia_maxima = materia[j]

            elif calificaciones[i][j] < nota_minima: ##si encuentro una calif menor actualizo el mi variable
                nota_minima = calificaciones[i][j]
                estudiante_minimo = estudiantes[i]
                materia_minima = materia[j]

    print(f"-----La nota mas alta fue conseguida en {materia_maxima}-----\n" \
    f"{nota_maxima} ---> {estudiante_maximo}")

    print(f"-----La nota mas baja fue conseguida en {materia_minima}-----\n" \
    f"{nota_minima} ---> {estudiante_minimo}")



def calcular_promedio_de_estudiantes (estudiantes:list, calificaciones:list):
    """
    Calcula el promedio de calificaciones de cada estudiante en base a la matriz de calificaciones

    Parámetros:
        list: Lista con los nombres de los estudiantes.
        list: Matriz de calificaciones de un estudiante en las distintas materias

    Retorna:
        list: Lista con los promedios de cada estudiante
    """

    promedios_estudiantes = [0] * len(estudiantes)

    for i in range(len(estudiantes)):
        suma = 0
        for j in calificaciones[i]:
            suma += j
        
        promedios_estudiantes[i] = suma / len(calificaciones[i])

    return promedios_estudiantes
 
def ordenar_asc_burbuja (promedios:list, estudiantes:list):
    """
    Ordena de forma ascendente la lista de promedios junto con la lista de estudiantes
    aplicando el método de ordenamiento burbuja

    Parámetros:
        list: Lista numérica con los promedios de los estudiantes
        list: Lista con los nombres de los estudiantes
    Retorna:
        None
    """

    #recorro las lista promedios comparando sus elementos adyacentes
    for i in range(len(promedios)-1):
        for j in range(i + 1, len(promedios)):

            #si el elem i de promedios es mayor que el elem j de promedios. intercambio 
            if promedios[i] > promedios[j]: 

                #intercambio elem en promedios
                aux = promedios[j] 
                promedios[j] = promedios[i] 
                promedios[i] = aux 
                
                #intercambio elm en estudiantes
                aux_nom = estudiantes[j] 
                estudiantes[j] = estudiantes[i] 
                estudiantes[i] = aux_nom  

    

def mostrar_estudiantes_ordenados_promedio (estudiantes:list, calificaciones:list):
    """
    Calcula y muestra por pantalla los promedios de cada estudiante,
    ordenados de forma ascendente

    Parámetros:
        list: Lista con los nombres de los estudiantes
        list: Matriz con las calificaciones de cada estudiante en las distintas materias

    Retorna:
        None
    """

    promedios = calcular_promedio_de_estudiantes(estudiantes, calificaciones)
    ordenar_asc_burbuja(promedios, estudiantes)

    print("\n--- Promedios de calificaciones ascendentes ---")
    for i in range(len(estudiantes)):
        print(f"{estudiantes[i]} -----> promedio {promedios[i]}")

def despedida():
    """
    despide el programa

    Parámetros:
        ninguno
    Retorna:
        None
    """
    print("Fin del programa de gestion de calificaciones de los alumnos")