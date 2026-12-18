"""Interfaz de usuario para las operaciones disponibles sobre albums."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares.validaciones import solicitar_entero_en_rango, solicitar_texto
from negocio import (
    get_albums,
    get_album_by_id,
    post_albums,
    update_album,
    delete_album
)


def _solicitar_id_album():
    """Solicita un ID de álbum dentro del rango disponible."""
    return solicitar_entero_en_rango('Ingrese ID del álbum [1-100]: ', 1, 100)


def _solicitar_datos_album(nuevo=False):
    """Solicita los campos de un álbum y los devuelve en una tupla."""
    pref = 'Nuevo ' if nuevo else ''
    id_usuario = solicitar_entero_en_rango('Ingrese ID de usuario [1-10]: ', 1, 10)
    titulo = solicitar_texto(f'{pref}Título del álbum: ')
    return id_usuario, titulo


def obtener_albums():
    """Consulta los álbumes en negocio y los muestra en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_albums(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_album_por_id():
    """Solicita un ID y muestra el álbum correspondiente."""
    album = get_album_by_id(_solicitar_id_album())
    if album is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Título']
    tabla.add_row([album['id'], album['userId'], album['title']])
    print(tabla)


def crear_album():
    """Solicita los datos requeridos y crea un álbum."""
    post_albums(*_solicitar_datos_album())


def actualizar_album():
    """Solicita los datos de un álbum y actualiza sus campos."""
    id_album = _solicitar_id_album()
    update_album(id_album, *_solicitar_datos_album(nuevo=True))


def eliminar_album():
    """Solicita el ID de un álbum y lo elimina."""
    delete_album(_solicitar_id_album())
