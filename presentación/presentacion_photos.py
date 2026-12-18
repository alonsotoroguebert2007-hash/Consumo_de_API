"""Interfaz de usuario para las operaciones disponibles sobre photos."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares.validaciones import solicitar_entero_en_rango, solicitar_texto
from negocio import (
    get_photos,
    get_photo_by_id,
    post_photos,
    update_photo,
    delete_photo
)


def _solicitar_id_photo():
    """Solicita un ID de foto dentro del rango disponible."""
    return solicitar_entero_en_rango('Ingrese ID de la foto [1-5000]: ', 1, 5000)


def _solicitar_url(mensaje):
    """Solicita una URL que comience con http:// o https://."""
    while True:
        url = solicitar_texto(mensaje)
        if url.lower().startswith(('http://', 'https://')):
            return url
        print('La URL debe comenzar con http:// o https://.')


def _solicitar_datos_photo(nuevo=False):
    """Solicita los campos de una foto y los devuelve en una tupla."""
    pref = 'Nuevo ' if nuevo else ''
    id_album = solicitar_entero_en_rango('Ingrese ID del álbum [1-100]: ', 1, 100)
    titulo = solicitar_texto(f'{pref}Título de la foto: ')
    url = _solicitar_url(f'{pref}URL de la foto: ')
    miniatura = _solicitar_url(f'{pref}URL de la miniatura: ')
    return id_album, titulo, url, miniatura


def obtener_photos():
    """Consulta las fotos en negocio y las muestra en una tabla."""
    print('Se consultarán 5000 fotos; esto puede tardar un momento.')
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_photos(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_photo_por_id():
    """Solicita un ID y muestra la foto correspondiente."""
    photo = get_photo_by_id(_solicitar_id_photo())
    if photo is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'URL miniatura']
    tabla.add_row([photo['id'], photo['albumId'], photo['title'],
                   photo['url'], photo['thumbnailUrl']])
    print(tabla)


def crear_photo():
    """Solicita los datos requeridos y crea una foto."""
    post_photos(*_solicitar_datos_photo())


def actualizar_photo():
    """Solicita los datos de una foto y actualiza sus campos."""
    id_photo = _solicitar_id_photo()
    update_photo(id_photo, *_solicitar_datos_photo(nuevo=True))


def eliminar_photo():
    """Solicita el ID de una foto y la elimina."""
    delete_photo(_solicitar_id_photo())
