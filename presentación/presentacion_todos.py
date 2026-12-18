"""Interfaz de usuario para las operaciones disponibles sobre todos."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares.validaciones import (
    solicitar_entero_en_rango,
    solicitar_texto,
    solicitar_booleano
)
from negocio import (
    get_todos,
    get_todo_by_id,
    post_todos,
    update_todo,
    delete_todo
)


def _solicitar_id_todo():
    """Solicita un ID de tarea dentro del rango disponible."""
    return solicitar_entero_en_rango('Ingrese ID de la tarea [1-200]: ', 1, 200)


def _solicitar_datos_todo(nuevo=False):
    """Solicita los campos de una tarea y los devuelve en una tupla."""
    pref = 'Nuevo ' if nuevo else ''
    id_usuario = solicitar_entero_en_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = solicitar_texto(f'{pref}Título de la tarea: ')
    completada = solicitar_booleano('¿La tarea está completada?')
    return id_usuario, titulo, completada


def obtener_todos():
    """Consulta las tareas en negocio y las muestra en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_todos(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_todo_por_id():
    """Solicita un ID y muestra la tarea correspondiente."""
    todo = get_todo_by_id(_solicitar_id_todo())
    if todo is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Título', 'Completada']
    tabla.add_row([todo['id'], todo['userId'], todo['title'],
                   'Sí' if todo['completed'] else 'No'])
    print(tabla)


def crear_todo():
    """Solicita los datos requeridos y crea una tarea."""
    post_todos(*_solicitar_datos_todo())


def actualizar_todo():
    """Solicita los datos de una tarea y actualiza sus campos."""
    id_todo = _solicitar_id_todo()
    update_todo(id_todo, *_solicitar_datos_todo(nuevo=True))


def eliminar_todo():
    """Solicita el ID de una tarea y la elimina."""
    delete_todo(_solicitar_id_todo())
