"""Versión INSEGURA de autenticación para el kickstarter.

Esta implementación es funcional pero tiene dos problemas graves:

- Guarda un hash de la contraseña.
- No maneja expiración real de tokens (token_expira_en queda en NULL).

El objetivo de la Parte 6 del enunciado es justamente corregir estos
problemas en la solución final. HECHO
"""

from __future__ import annotations

import os
import logging
import datetime as dt
from uuid import uuid4

from flask import jsonify

from . import auth_common
from .store import guardar_credenciales, actualizar_token

from werkzeug import security

logger = logging.getLogger(__name__)


def _token_ttl_minutes() -> int:
    """TTL de tokens en minutos (default 60).
    """
    raw = os.environ.get("AUTH_TOKEN_TTL_MINUTES", "60")
    try:
        value = int(raw)
    except ValueError:
        return 60
    return max(1, value)


def registrar_usuario_auth():
    """Handler para POST /auth/registro.

    - Crea el usuario correctamente.
    - Guarda la contraseña encriptada en password_hash
    """
    parsed, error = auth_common.parse_register_body()
    if error is not None:
        return error
    assert parsed is not None
    username = parsed["username"]
    nombre = parsed["nombre"]
    password = parsed["password"]

    dup_error = auth_common.ensure_username_unique(username)
    if dup_error is not None:
        return dup_error

    usuario = auth_common.crear_usuario_basico(nombre)

    # INSEGURO: password_hash == password en texto plano. hecho
    password_hash = security.generate_password_hash(password)
    guardar_credenciales(usuario["id"], username, password_hash)

    return jsonify(usuario), 201


def login():
    """Handler para POST /auth/login.

    - Compara la contraseña con la desencriptada.
    - Genera un token con fecha de expiracion ahora + ttl.
    """
    parsed, error = auth_common.parse_login_body()
    if error is not None:
        return error
    assert parsed is not None
    username = parsed["username"]
    password = parsed["password"]

    cred, error = auth_common.get_credenciales_or_401(username)
    if error is not None:
        return error
    assert cred is not None

    # INSEGURO: compara texto plano. hecho
    if not security.check_password_hash(cred["password_hash"], password):
        return jsonify({"error": "Credenciales inválidas"}), 401

    token = uuid4().hex
    # INCOMPLETO: no se setea expiración real; queda NULL. hecho
    expira = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=_token_ttl_minutes())).isoformat().replace("+00:00", "Z")
    actualizar_token(cred["usuario_id"], token, expira)

    return jsonify({"token": token})


def obtener_usuario_actual() -> int | None:
    """Devuelve usuario_id asociado al token o None.

    - checkea expiracion asociada al token.
    """
    token = auth_common.extraer_token_de_header()
    if not token:
        return None
    data = auth_common.obtener_datos_token(token)
    if data is None:
        return None

    usuario_id = data.get("usuario_id")
    expiracion = data.get("token_expira_en")
    
    ahora = dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z")

    if usuario_id is not None and expiracion > ahora:
        return int(usuario_id)
    return None

