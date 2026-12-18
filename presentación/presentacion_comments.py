"""Interfaz de usuario para las operaciones disponibles sobre comments."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares.validaciones import (
    solicitar_entero_en_rango,
    solicitar_texto,
    solicitar_email
)
from negocio import (
    get_comments,
    get_comment_by_id,
    post_comments,
    update_comment,
    delete_comment
)


def _solicitar_id_comment():
    """Solicita un ID de comentario dentro del rango disponible."""
    return solicitar_entero_en_rango('Ingrese ID del comentario [1-500]: ', 1, 500)


def _solicitar_datos_comment(nuevo=False):
    """Solicita los campos de un comentario y los devuelve en una tupla."""
    pref = 'Nuevo ' if nuevo else ''
    id_post = solicitar_entero_en_rango('Ingrese ID de la publicación [1-100]: ', 1, 100)
    nombre = solicitar_texto(f'{pref}Nombre del comentario: ')
    email = solicitar_email(f'{pref}Email del autor: ')
    contenido = solicitar_texto(f'{pref}Contenido del comentario: ')
    return id_post, nombre, email, contenido


def obtener_comments():
    """Consulta los comentarios en negocio y los muestra en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_comments(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_comment_por_id():
    """Solicita un ID y muestra el comentario correspondiente."""
    comment = get_comment_by_id(_solicitar_id_comment())
    if comment is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Post', 'Nombre', 'Email', 'Contenido']
    tabla.add_row([comment['id'], comment['postId'], comment['name'],
                   comment['email'], comment['body']])
    print(tabla)


def crear_comment():
    """Solicita los datos requeridos y crea un comentario."""
    post_comments(*_solicitar_datos_comment())


def actualizar_comment():
    """Solicita los datos de un comentario y actualiza sus campos."""
    id_comment = _solicitar_id_comment()
    update_comment(id_comment, *_solicitar_datos_comment(nuevo=True))


def eliminar_comment():
    """Solicita el ID de un comentario y lo elimina."""
    delete_comment(_solicitar_id_comment())
