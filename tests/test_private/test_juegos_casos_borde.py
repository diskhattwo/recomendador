"""
Tests que debés implementar: casos borde de la lista de juegos.
Contrato: POST con juego_id (id del catálogo). Completar según openapi.yaml.
"""

import pytest
from conftest import JUEGO_TEST_ID

@pytest.fixture
def usuario_id(client):
    r = client.post("/usuarios", json={"nombre": "UsuarioBorde"})
    assert r.status_code == 201
    return r.get_json()["id"]


def test_agregar_juego_falta_campo_obligatorio_400(client, usuario_id):
    # TODO: POST sin un campo obligatorio (ej. juego_id) debe devolver 400
    resp = client.post(f"/usuarios/{usuario_id}/juegos", json={"juego_id" : JUEGO_TEST_ID, "tengo" : True, "quiero" : True})
    assert resp.status_code == 400

#   "juego_id": "string",
#   "tengo": true,
#   "quiero": true,
#   "jugado": true,
#   "me_gusta": true

def test_actualizar_juego_id_inexistente_404(client, usuario_id):
    # TODO: PUT /usuarios/<id>/juegos/Q99999 (no en lista) debe devolver 404
    resp = client.put(f"/usuarios/{usuario_id}/juegos/Q99999", json={"jugado": True, "me_gusta": True},)
    assert resp.status_code == 404


def test_eliminar_juego_no_en_lista_404(client, usuario_id):
    # TODO: DELETE /usuarios/<id>/juegos/<juego_id> con juego no en la lista debe devolver 404
    resp = client.delete(f"/usuarios/{usuario_id}/juegos/Q99999", json={"jugado": True, "me_gusta": True},)
    assert resp.status_code == 404


def test_agregar_juego_id_inexistente_404(client, usuario_id):
    # TODO: POST con juego_id que no existe en catálogo ni Wikidata debe devolver 404
    resp = client.post(f"/usuarios/{usuario_id}/juegos", json={"juego_id": '&&&&', "tengo": True, "quiero" : True, "jugado" : True, "me_gusta" : True},)
    assert resp.status_code == 404


def test_ordenar_por_fecha_lanzamiento(client, usuario_id):
    # TODO: GET juegos con ordenar=fecha_lanzamiento debe devolver ordenado
    #2017
    client.get("/juegos?q=zelda&fuente=wikidata")
    client.post(
        f"/usuarios/{usuario_id}/juegos",
        json= {
            "juego_id": JUEGO_TEST_ID,
            "tengo": True,
            "quiero": False,
            "jugado": False,
            "me_gusta": False,
        },
    )
    # 1986
    client.get("/juegos?q=Minecraft&fuente=wikidata")
    client.post( 
        f"/usuarios/{usuario_id}/juegos",
        json= {
            "juego_id": 'Q49740',
            "tengo": True,
            "quiero": False,
            "jugado": False,
            "me_gusta": False,
        },
    )

    resp = client.get(f"/usuarios/{usuario_id}/juegos?ordenar=fecha_lanzamiento&orden=asc")
    juegos = resp.get_json()
    assert len(juegos) == 2
    assert juegos[0].get('lanzamiento') <= juegos[1].get('lanzamiento') 
