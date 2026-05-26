import json
import hashlib
import os
from core import modelos

RUTA_DB = os.path.join('data', 'datos.json')

def encriptar_password(password_texto):
    """Encripta una contrasena usando SHA-256 (Python puro)."""
    return hashlib.sha256(
        password_texto.encode('utf-8')).hexdigest()

def _cargar_datos():
    if not os.path.exists(RUTA_DB):
        os.makedirs(os.path.dirname(RUTA_DB), exist_ok=True)
        with open(RUTA_DB, 'w') as f:
            json.dump({}, f)
        return {}
    with open(RUTA_DB, 'r') as f:
        return json.load(f)

def _guardar_datos(datos):
    with open(RUTA_DB, 'w') as f:
        json.dump(datos, f, indent=4)

def crear_usuario(username, password):
    datos = _cargar_datos()
    if username in datos:
        return False, 'El usuario ya existe.'
    pass_hash = encriptar_password(password)
    nuevo_usuario = modelos.crear_plantilla_usuario(pass_hash)
    datos[username] = nuevo_usuario
    _guardar_datos(datos)
    return True, 'Usuario registrado exitosamente.'

def login_usuario(username, password):
    datos = _cargar_datos()
    if username not in datos:
        return False, 'Usuario no encontrado.'
    hash_almacenado = datos[username]['password']
    hash_ingresado = encriptar_password(password)
    if hash_almacenado == hash_ingresado:
        return True, 'Inicio de sesion exitoso.'
    return False, 'Contrasena incorrecta.'

def listar_usuarios():
    datos = _cargar_datos()
    return [f'- {u} (Activo: {datos[u]["activo"]})'
            for u in datos]

def borrar_usuario(username):
    datos = _cargar_datos()
    if username in datos:
        del datos[username]
        _guardar_datos(datos)
        return True, f'Usuario {username} eliminado.'
    return False, 'Usuario no encontrado.'

