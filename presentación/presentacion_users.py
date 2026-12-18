"""Interfaz de usuario para las operaciones disponibles sobre users."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares.validaciones import (
    solicitar_entero_en_rango,
    solicitar_texto,
    solicitar_email
)
from negocio import (
    get_users,
    get_user_by_id,
    post_users,
    update_user,
    delete_user
)


def _solicitar_id_user():
    """Solicita un ID de usuario dentro del rango disponible."""
    return solicitar_entero_en_rango('Ingrese ID del usuario [1-10]: ', 1, 10)


def _solicitar_datos_user(nuevo=False):
    """Solicita los campos de un usuario (incluidos address y company)."""
    pref = 'Nuevo ' if nuevo else ''
    nombre = solicitar_texto(f'{pref}Nombre completo: ')
    username = solicitar_texto(f'{pref}Nombre de usuario: ')
    email = solicitar_email(f'{pref}Email: ')
    telefono = solicitar_texto(f'{pref}Teléfono: ')
    sitio_web = solicitar_texto(f'{pref}Sitio web: ')

    print('--- Dirección ---')
    address = {
        'street': solicitar_texto('Calle: '),
        'suite': solicitar_texto('Suite/Depto: '),
        'city': solicitar_texto('Ciudad: '),
        'zipcode': solicitar_texto('Código postal: '),
    }

    print('--- Empresa ---')
    company = {
        'name': solicitar_texto('Nombre de la empresa: '),
        'catchPhrase': solicitar_texto('Eslogan: '),
        'bs': solicitar_texto('Giro del negocio: '),
    }

    return nombre, username, email, telefono, sitio_web, address, company


def obtener_users():
    """Consulta los usuarios en negocio y los muestra en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla = get_users(tabla)

    if len(tabla.rows) > 0:
        print(tabla)


def obtener_user_por_id():
    """Solicita un ID y muestra el usuario con su dirección y empresa."""
    user = get_user_by_id(_solicitar_id_user())
    if user is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Nombre', 'Usuario', 'Email', 'Teléfono', 'Sitio web']
    tabla.add_row([user['id'], user['name'], user['username'], user['email'],
                   user['phone'], user['website']])
    print(tabla)

    direccion = user['address']
    empresa = user['company']
    print(f"Dirección: {direccion['street']}, {direccion['suite']}, "
          f"{direccion['city']} ({direccion['zipcode']})")
    print(f"Empresa: {empresa['name']} - {empresa['catchPhrase']} ({empresa['bs']})")


def crear_user():
    """Solicita los datos requeridos y crea un usuario."""
    post_users(*_solicitar_datos_user())


def actualizar_user():
    """Solicita los datos de un usuario y actualiza sus campos."""
    id_user = _solicitar_id_user()
    update_user(id_user, *_solicitar_datos_user(nuevo=True))


def eliminar_user():
    """Solicita el ID de un usuario y lo elimina."""
    delete_user(_solicitar_id_user())
