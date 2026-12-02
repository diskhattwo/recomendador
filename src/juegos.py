"""Lista de juegos por usuario: agregar, listar, actualizar y eliminar ítems; filtros y ordenación.

Qué es este módulo:
    Implementa los endpoints de la lista de juegos de cada usuario: GET/POST
    /usuarios/<id>/juegos y GET/PUT/DELETE /usuarios/<id>/juegos/<juego_id>.
    Cada ítem referencia un juego del catálogo (por juego_id, Q-id de Wikidata)
    y tiene flags: tengo, quiero, jugado, me_gusta, más fecha_agregado.

Para qué sirve:
    Permite que cada usuario tenga su propia lista de videojuegos con estado
    (lo tengo, lo quiero, lo jugué, me gusta). La lista se filtra y ordena
    según query params (genero, ordenar, orden).

Qué hace:
    - listar_juegos_usuario: devuelve la lista enriquecida con datos del catálogo; acepta genero, ordenar, orden.
    - agregar_juego_usuario: agrega un juego por juego_id (debe existir en catálogo o Wikidata); 409 si ya está.
    - actualizar_juego_usuario: actualiza los flags del ítem; 404 si el juego no está en la lista.
    - eliminar_juego_usuario: quita el juego de la lista; 404 si no está.

Qué se espera que hagas:
    En el kickstarter las funciones vienen con stubs. Implementá la lógica
    usando store.LISTAS_JUEGOS, store.CATALOGO_JUEGOS, wikidata.obtener_juego
    y filtros.filtrar_y_ordenar. Respetá los códigos 400, 404, 409 del contrato.
    Podés tomar como referencia el endpoint de ejemplo `crear_usuario` en
    `src/usuarios.py` para ver cómo se actualizan estructuras de `store`
    y se persisten los cambios antes de devolver la respuesta JSON.
"""

from datetime import datetime #, timezone                   - Librerias comentadas para pasar el ruff
from flask import request, jsonify

from .store import USUARIOS, LISTAS_JUEGOS, CATALOGO_JUEGOS, _persist_listas
from .filtros import filtrar_y_ordenar
#from . import wikidata
from .usuarios import obtener_usuario

# LISTAS_JUEGOS: dict[int, list[dict[str, Any]]] = {}
# dict = {
#     key1: value1, <------- talque todo esto junto es un item
#     key2: value2,
#     ...
# }


def _lista_usuario(usuario_id: int):
    """Devuelve la lista de ítems del usuario o None si el usuario no existe.

    Args:
        usuario_id: Id del usuario.

    Returns:
        Lista de ítems (dict con juego_id, tengo, quiero, jugado, me_gusta, fecha_agregado)
        o None si el usuario no existe.
    """
    _, status = obtener_usuario(usuario_id)
    if status == 200:
        return LISTAS_JUEGOS.get(usuario_id, []) # Con esto _lista_usuario devuelve un list[dict]
    
    return None 

def _enriquecer_item(item: dict) -> dict | None:
    """Combina un ítem de la lista (juego_id + flags) con los datos del juego en el catálogo.

    Args:
        item: Dict con juego_id, tengo, quiero, jugado, me_gusta, fecha_agregado.

    Returns:
        Dict con todos los campos del juego (id, nombre, genero, etc.) más los flags;
        None si el juego_id no está en el catálogo.
    """
    juego = CATALOGO_JUEGOS.get(item["juego_id"])
    if not juego:
        return None
    return {
        "id": item["juego_id"],
        "nombre": juego.get("nombre", ""),
        "genero": juego.get("genero", ""),
        "lanzamiento": juego.get("lanzamiento", ""),
        "plataforma": juego.get("plataforma", ""),
        "descripcion": juego.get("descripcion", ""),
        "tengo": item.get("tengo", False),
        "quiero": item.get("quiero", False),
        "jugado": item.get("jugado", False),
        "me_gusta": item.get("me_gusta", False),
        "fecha_agregado": item.get("fecha_agregado", ""),
    }


def listar_juegos_usuario(usuario_id: int):
    """Lista los juegos del usuario con filtro y ordenación; enriquecidos con datos del catálogo.

    Query params: genero (opcional), ordenar (nombre, fecha_lanzamiento, fecha_agregado), orden (asc, desc).

    Args:
        usuario_id: Id del usuario.

    Returns:
        Response: JSON con lista de juegos (cada uno con id, nombre, flags, etc.) y 200;
        404 si el usuario no existe.
    """
    _, status = obtener_usuario(usuario_id)
    if status != 200:
        return jsonify({"error": "usuario no existe"}), 404
    
    items_crudos = _lista_usuario(usuario_id)

    if items_crudos is None:
        return None 

    # items_enriquecidos: list[dict[Unknown, Unknown] | None]

    items_enriquecidos = list(map(_enriquecer_item, items_crudos or []))

    final = list(filter(lambda item: item is not None, items_enriquecidos))
    
    if items_enriquecidos is None:
        return None
    
    # items_ordenados: list[dict[Unknown, Unknown]]
    
    items_ordenados = filtrar_y_ordenar(final, 
                                        genero = request.args.get('genero'),
                                        ordenar = request.args.get('ordenar') or "id",
                                        orden = request.args.get('orden') or "asc",)
    return jsonify(items_ordenados), 200


def _validar_body_agregar_juego():
    """Valida el body JSON de POST para agregar juego.

    Returns:
        (error_response, None) si hay error (400); (None, (juego_id, req)) si es válido.
    """
    if not request.json:
        return (jsonify({"error": "Datos inválidos"}), 400), None
    req = request.json
    for key in ("juego_id", "tengo", "quiero", "jugado", "me_gusta"):
        if key not in req:
            return (jsonify({"error": f"Datos inválidos: falta {key}"}), 400), None
    return None, (str(req["juego_id"]).strip(), req)


def _lista_y_existente(usuario_id: int, juego_id: str) -> tuple[list[dict] | None, dict | None]:
    """Obtiene la lista del usuario y el ítem existente (si el juego ya está en la lista).

    Args:
        usuario_id: Id del usuario.
        juego_id: Q-id del juego.

    Returns:
        (lista, item_existente). lista es None si el usuario no existe;
        item_existente es el dict del ítem si ya está en la lista, sino None.
    """
    if next((u for u in USUARIOS if u["id"] == usuario_id), None) is None:
        return None, None
    lista = LISTAS_JUEGOS.setdefault(usuario_id, [])
    existente = next((i for i in lista if i["juego_id"] == juego_id), None)           # cambio juego_id por id porque sino se rompe
    return lista, existente

# CATALOGO_JUEGOS: dict[str, dict[str, Any]] = {}

def agregar_juego_usuario(usuario_id: int):
    """Agrega un juego a la lista del usuario. El juego debe existir en catálogo o Wikidata.

    Request body (JSON): juego_id (str), tengo, quiero, jugado, me_gusta (bool).

    Args:
        usuario_id: Id del usuario.

    Returns:
        Response: JSON del ítem creado (enriquecido) y 201; 400 si falta campo, 404 si usuario
        o juego no existe, 409 si el juego ya está en la lista.
    """
    errores, req = _validar_body_agregar_juego()

    if errores is not None:
        return errores

    if req is not None:
        
        juego_id = req[0]  

        juego_nuevo = {
            "juego_id": str(juego_id),
            "tengo":  req[1]['tengo'],
            "quiero": req[1]['quiero'],
            "jugado": req[1]['jugado'],
            "me_gusta":  req[1]['me_gusta'],
            "fecha_agregado": datetime.now().isoformat(),
        }
    
        lista, existente = _lista_y_existente(usuario_id, juego_id)
        
        if existente is not None:
            return jsonify({"error": "El juego ya está en la lista"}), 409

        if lista is None:
            return jsonify({"error": "Usuario o juego no encontrado"}), 404
        
        if juego_id not in CATALOGO_JUEGOS:
            return jsonify({"error": "Usuario o juego no encontrado"}), 404

        juego_final = _enriquecer_item(juego_nuevo)

        if juego_final is None:
            return None
        
        LISTAS_JUEGOS[usuario_id].append(juego_nuevo)
        _persist_listas()
        return jsonify(juego_final), 201


def actualizar_juego_usuario(usuario_id: int, juego_id: str):
    """Actualiza los flags (tengo, quiero, jugado, me_gusta) de un ítem de la lista.

    Args:
        usuario_id: Id del usuario.
        juego_id: Q-id del juego en la lista.

    Request body (JSON): campos opcionales tengo, quiero, jugado, me_gusta (bool).

    Returns:
        Response: JSON del ítem actualizado y 200; 404 si usuario o juego en lista no existe.
    """
    lista, _  =_lista_y_existente(usuario_id, juego_id)
    data = request.get_json()

    if juego_id not in CATALOGO_JUEGOS or not lista:
        return jsonify({"error": "Usuario o juego no encontrado"}), 404

    for g in lista: 
        if g["juego_id"] == juego_id:
            g.update({
                "tengo": data.get('tengo', g['tengo']),
                "quiero": data.get('quiero', g['quiero']),
                "jugado": data.get('jugado', g['jugado']),
                "me_gusta": data.get('me_gusta', g['me_gusta']),
            })

            return jsonify(g), 200

def eliminar_juego_usuario(usuario_id: int, juego_id: str):
    """Elimina un juego de la lista del usuario.

    Args:
        usuario_id: Id del usuario.
        juego_id: Q-id del juego a quitar de la lista.

    Returns:
        Response: JSON con mensaje de éxito y 200; 404 si usuario o juego en lista no existe.
    """
    lista, juego =_lista_y_existente(usuario_id, juego_id)

    if juego_id not in CATALOGO_JUEGOS or not lista:
        return jsonify({"error": "Usuario o juego no encontrado"}), 404
    
    if juego is not None:
        LISTAS_JUEGOS[usuario_id].remove(juego)
    # keys = 123 {123, juego=zelda, ...}
    _persist_listas()
    return jsonify({"mensaje" : "Juego eliminado correctamente"}), 200
