"""
Tests que debés implementar: sugerencia con filtro por género.
Completar los tests según el contrato de la API.
"""

import pytest

from conftest import JUEGO_TEST_ID

MINECRAFT_ID = 'Q49740'
STARCRAFT_ID = 'Q165929'
AOE_ID = 'Q220767'

@pytest.fixture
def obtener_juegos_wikidata(client):
    """
    Crea un usuario, obtiene 3 juegos de wikidata y se los asigna al mismo.

    Args:
        client: cliente de prueba para los tests

    Returns:
        uid: id del usuario creado.
    """
    r = client.post("/usuarios", json={"nombre": "Sug"})
    uid = r.get_json()["id"]

    juegos = ["minecraft", "starcraft", f"age%20of%20empires"]
    ids = [MINECRAFT_ID, STARCRAFT_ID, AOE_ID]
    for juego in juegos:
        client.get(f"/juegos?q={juego}&fuente=wikidata")

    for id in ids: 
        client.post(
            f"/usuarios/{uid}/juegos",
            json={
                "juego_id": id,
                "tengo": True,
                "quiero": False,
                "jugado": False,
                "me_gusta": False,
            },
        )
    return uid

def test_sugerencia_con_genero_solo_devuelve_ese_genero(client, obtener_juegos_wikidata):
    # TODO: Sugerencia con ?genero=X solo debe devolver juegos de ese género

    uid = obtener_juegos_wikidata
    r = client.get(f"/usuarios/{uid}/sugerencia?genero=videojuego%20de%20supervivencia")
    
    assert r.status_code == 200
    data = r.get_json()
    
    assert type(data) == dict
    assert "Minecraft" in data["nombre"]
    assert "videojuego de supervivencia" in data["genero"]

def test_sugerencia_devuelve_nombre_y_descripcion(client, rawg_mock):
    """GET /usuarios/<id>/sugerencia devuelve 200 con nombre y descripcion"""
    r = client.post("/usuarios", json={"nombre": "Sug"})
    uid = r.get_json()["id"]
    client.get("/juegos?q=zelda&fuente=wikidata")
    client.post(
        f"/usuarios/{uid}/juegos",
        json={
            "juego_id": JUEGO_TEST_ID,
            "tengo": True,
            "quiero": False,
            "jugado": False,
            "me_gusta": False,
        },
    )
    resp = client.get(f"/usuarios/{uid}/sugerencia")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "nombre" in data
    assert "descripcion" in data

def test_sugerencia_genero_sin_coincidencias_404(client, obtener_juegos_wikidata):
    # TODO: Sin juegos del género pedido debe devolver 404
    uid = obtener_juegos_wikidata
    r = client.get(f"/usuarios/{uid}/sugerencia?genero=sandbox")
    assert r.status_code == 404
    data = r.get_json()
    assert "error" in data
    assert data["error"] == "Usuario no encontrado o sin juegos que cumplan criterio"