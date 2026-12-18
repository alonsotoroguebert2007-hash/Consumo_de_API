"""Funciones reutilizables para solicitar y validar datos al usuario."""


def solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def solicitar_entero_en_rango(mensaje, minimo, maximo):
    """Solicita un entero dentro del rango [minimo, maximo]."""
    while True:
        valor = solicitar_entero(mensaje)
        if minimo <= valor <= maximo:
            return valor
        print(f'El valor debe estar entre {minimo} y {maximo}.')


def solicitar_texto(mensaje):
    """Solicita un texto que no esté vacío."""
    while True:
        texto = input(mensaje).strip()
        if texto:
            return texto
        print('Este campo no puede estar vacío.')


def solicitar_email(mensaje):
    """Solicita un correo con un formato básico válido (algo@dominio.ext)."""
    while True:
        email = input(mensaje).strip()
        usuario, _, dominio = email.partition('@')
        if usuario and '.' in dominio and ' ' not in email:
            return email
        print('Ingrese un correo electrónico válido (ej: nombre@dominio.com).')


def solicitar_booleano(mensaje):
    """Solicita una respuesta s/n y la devuelve como booleano."""
    while True:
        respuesta = input(mensaje + ' [s/n]: ').strip().lower()
        if respuesta in ('s', 'si', 'sí'):
            return True
        if respuesta in ('n', 'no'):
            return False
        print("Responda 's' para sí o 'n' para no.")
