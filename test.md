docker run --rm -v "/home/max/Documentos/redes/2026-redes-lab1-kickstarter-2_0_0/2026-redes-lab1-kickstarter":/app -w /app -e PYTHONPATH=/app python:3.10-slim bash -c "pip install -q --no-cache-dir -r requirements.txt && python -m pytest tests/ -v --tb=short"
============================= test session starts ==============================
platform linux -- Python 3.10.20, pytest-9.0.2, pluggy-1.6.0 -- /usr/local/bin/python
cachedir: .pytest_cache
rootdir: /app
configfile: pyproject.toml
plugins: requests-mock-1.12.1, cov-7.1.0
collecting ... collected 51 items

tests/test_metrics.py::test_cyclomatic_complexity PASSED                 [  1%]
tests/test_metrics.py::test_static_analysis_ruff FAILED                  [  3%]
tests/test_metrics.py::test_coverage_enforced_by_pytest_cov PASSED       [  5%]
tests/test_private/test_juegos_casos_borde.py::test_agregar_juego_falta_campo_obligatorio_400 SKIPPED [  7%]
tests/test_private/test_juegos_casos_borde.py::test_actualizar_juego_id_inexistente_404 SKIPPED [  9%]
tests/test_private/test_juegos_casos_borde.py::test_eliminar_juego_no_en_lista_404 SKIPPED [ 11%]
tests/test_private/test_juegos_casos_borde.py::test_agregar_juego_id_inexistente_404 SKIPPED [ 13%]
tests/test_private/test_juegos_casos_borde.py::test_ordenar_por_fecha_lanzamiento SKIPPED [ 15%]
tests/test_private/test_sugerencia_por_genero.py::test_sugerencia_con_genero_solo_devuelve_ese_genero SKIPPED [ 17%]
tests/test_private/test_sugerencia_por_genero.py::test_sugerencia_genero_sin_coincidencias_404 SKIPPED [ 19%]
tests/test_public/test_api_auth.py::test_registro_crea_usuario_y_hash FAILED [ 21%]
tests/test_public/test_api_auth.py::test_login_devuelve_token PASSED     [ 23%]
tests/test_public/test_api_auth.py::test_token_permite_acceder_a_su_lista FAILED [ 25%]
tests/test_public/test_api_auth.py::test_token_expirado_rechazado_401 FAILED [ 27%]
tests/test_public/test_api_auth.py::test_no_puedo_modificar_otro_usuario FAILED [ 29%]
tests/test_public/test_api_juegos.py::test_listar_juegos_usuario_vacio FAILED [ 31%]
tests/test_public/test_api_juegos.py::test_agregar_juego_usuario FAILED  [ 33%]
tests/test_public/test_api_juegos.py::test_agregar_juego_duplicado_409 FAILED [ 35%]
tests/test_public/test_api_juegos.py::test_listar_juegos_con_filtro_orden FAILED [ 37%]
tests/test_public/test_api_juegos.py::test_listar_juegos_orden_desc FAILED [ 39%]
tests/test_public/test_api_juegos.py::test_actualizar_juego_usuario FAILED [ 41%]
tests/test_public/test_api_juegos.py::test_eliminar_juego_usuario FAILED [ 43%]
tests/test_public/test_api_juegos.py::test_listar_juegos_otro_usuario FAILED [ 45%]
tests/test_public/test_api_juegos.py::test_listar_juegos_usuario_inexistente_404 FAILED [ 47%]
tests/test_public/test_api_juegos.py::test_agregar_juego_usuario_inexistente_404 FAILED [ 49%]
tests/test_public/test_api_juegos.py::test_agregar_juego_usuario_fallo_wikidata_404 FAILED [ 50%]
tests/test_public/test_api_sugerencia.py::test_sugerencia_devuelve_nombre_y_descripcion FAILED [ 52%]
tests/test_public/test_api_sugerencia.py::test_sugerencia_404_sin_juegos_que_tenga FAILED [ 54%]
tests/test_public/test_api_sugerencia.py::test_sugerencia_usuario_inexistente_404 FAILED [ 56%]
tests/test_public/test_api_usuarios.py::test_listar_usuarios_vacio_o_con_datos PASSED [ 58%]
tests/test_public/test_api_usuarios.py::test_crear_usuario PASSED        [ 60%]
tests/test_public/test_api_usuarios.py::test_crear_usuario_sin_nombre_400 PASSED [ 62%]
tests/test_public/test_api_usuarios.py::test_obtener_usuario PASSED      [ 64%]
tests/test_public/test_api_usuarios.py::test_obtener_usuario_404 FAILED  [ 66%]
tests/test_public/test_api_usuarios.py::test_actualizar_usuario_404 FAILED [ 68%]
tests/test_public/test_api_usuarios.py::test_actualizar_usuario_body_invalido_400 PASSED [ 70%]
tests/test_public/test_api_usuarios.py::test_eliminar_usuario_404 FAILED [ 72%]
tests/test_public/test_api_usuarios.py::test_actualizar_usuario PASSED   [ 74%]
tests/test_public/test_api_usuarios.py::test_eliminar_usuario FAILED     [ 76%]
tests/test_public/test_api_wikidata.py::test_health_ok PASSED            [ 78%]
tests/test_public/test_api_wikidata.py::test_listar_juegos_devuelve_catalogo PASSED [ 80%]
tests/test_public/test_api_wikidata.py::test_juegos_fuente_wikidata_fallo_502 FAILED [ 82%]
tests/test_public/test_api_wikidata.py::test_juegos_fuente_wikidata_puebla_catalogo FAILED [ 84%]
tests/test_public/test_api_wikidata.py::test_juegos_busqueda_local FAILED [ 86%]
tests/test_public/test_api_wikidata.py::test_obtener_juego_por_id FAILED [ 88%]
tests/test_public/test_api_wikidata.py::test_juegos_filtro_genero_orden_desc PASSED [ 90%]
tests/test_public/test_api_wikidata.py::test_obtener_juego_por_id_404 FAILED [ 92%]
tests/test_public/test_api_wikidata.py::test_juegos_ordenar_por_lanzamiento PASSED [ 94%]
tests/test_public/test_api_wikidata.py::test_juegos_ordenar_por_genero PASSED [ 96%]
tests/test_public/test_api_wikidata.py::test_juegos_ordenar_por_id PASSED [ 98%]
tests/test_public/test_api_wikidata.py::test_obtener_juego_por_id_fallo_wikidata_404 FAILED [100%]
ERROR: Coverage failure: total of 60 is less than fail-under=70


=================================== FAILURES ===================================
__________________________ test_static_analysis_ruff ___________________________
tests/test_metrics.py:57: in test_static_analysis_ruff
    assert result.returncode == 0, (
E   AssertionError: Análisis estático (ruff) falló en src/:
E     src/juegos.py:29:22: F401 [*] `datetime.datetime` imported but unused
E     src/juegos.py:29:32: F401 [*] `datetime.timezone` imported but unused
E     src/juegos.py:32:62: F401 [*] `.store._persist_listas` imported but unused
E     src/juegos.py:33:15: F401 [*] `.wikidata` imported but unused
E     src/juegos.py:34:15: F401 [*] `.filtros` imported but unused
E     src/sugerencias.py:24:8: F401 [*] `random` imported but unused
E     src/sugerencias.py:25:19: F401 [*] `flask.request` imported but unused
E     src/wikidata.py:30:8: F401 [*] `requests` imported but unused
E     src/wikidata.py:34:15: F401 [*] `.filtros` imported but unused
E     Found 9 errors.
E     [*] 9 fixable with the `--fix` option.
E     
E   assert 1 == 0
E    +  where 1 = CompletedProcess(args=['/usr/local/bin/python', '-m', 'ruff', 'check', '/app/src', '--output-format=concise'], returncode=1, stdout='src/juegos.py:29:22: F401 [*] `datetime.datetime` imported but unused\nsrc/juegos.py:29:32: F401 [*] `datetime.timezone` imported but unused\nsrc/juegos.py:32:62: F401 [*] `.store._persist_listas` imported but unused\nsrc/juegos.py:33:15: F401 [*] `.wikidata` imported but unused\nsrc/juegos.py:34:15: F401 [*] `.filtros` imported but unused\nsrc/sugerencias.py:24:8: F401 [*] `random` imported but unused\nsrc/sugerencias.py:25:19: F401 [*] `flask.request` imported but unused\nsrc/wikidata.py:30:8: F401 [*] `requests` imported but unused\nsrc/wikidata.py:34:15: F401 [*] `.filtros` imported but unused\nFound 9 errors.\n[*] 9 fixable with the `--fix` option.\n', stderr='').returncode
______________________ test_registro_crea_usuario_y_hash _______________________
tests/test_public/test_api_auth.py:17: in test_registro_crea_usuario_y_hash
    assert r.status_code == 201
E   assert 409 == 201
E    +  where 409 = <WrapperTestResponse streamed [409 CONFLICT]>.status_code
----------------------------- Captured stderr call -----------------------------
INFO:src.app:POST /auth/registro 409 0.9ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 POST /auth/registro 409 0.9ms
____________________ test_token_permite_acceder_a_su_lista _____________________
tests/test_public/test_api_auth.py:37: in test_token_permite_acceder_a_su_lista
    usuario_id = r.get_json()["id"]
E   KeyError: 'id'
----------------------------- Captured stderr call -----------------------------
INFO:src.app:POST /auth/registro 409 1.1ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 POST /auth/registro 409 1.1ms
______________________ test_token_expirado_rechazado_401 _______________________
tests/test_public/test_api_auth.py:60: in test_token_expirado_rechazado_401
    usuario_id = r.get_json()["id"]
E   KeyError: 'id'
----------------------------- Captured stderr call -----------------------------
INFO:src.app:POST /auth/registro 409 0.8ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 POST /auth/registro 409 0.8ms
_____________________ test_no_puedo_modificar_otro_usuario _____________________
tests/test_public/test_api_auth.py:82: in test_no_puedo_modificar_otro_usuario
    user_a = r1.get_json()["id"]
E   KeyError: 'id'
----------------------------- Captured stderr call -----------------------------
INFO:src.app:POST /auth/registro 409 0.8ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 POST /auth/registro 409 0.8ms
_______________________ test_listar_juegos_usuario_vacio _______________________
tests/test_public/test_api_juegos.py:20: in test_listar_juegos_usuario_vacio
    assert resp.status_code == 200
E   assert 501 == 200
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
---------------------------- Captured stderr setup -----------------------------
INFO:src.app:POST /usuarios 201 76.9ms
------------------------------ Captured log setup ------------------------------
INFO     src.app:app.py:113 POST /usuarios 201 76.9ms
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /usuarios/33/juegos 501 0.3ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /usuarios/33/juegos 501 0.3ms
__________________________ test_agregar_juego_usuario __________________________
tests/test_public/test_api_juegos.py:36: in test_agregar_juego_usuario
    assert resp.status_code == 201
E   assert 501 == 201
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
---------------------------- Captured stderr setup -----------------------------
INFO:src.app:POST /usuarios 201 66.7ms
------------------------------ Captured log setup ------------------------------
INFO     src.app:app.py:113 POST /usuarios 201 66.7ms
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /juegos 200 0.2ms
INFO:src.app:POST /usuarios/34/juegos 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /juegos 200 0.2ms
INFO     src.app:app.py:113 POST /usuarios/34/juegos 501 0.2ms
_______________________ test_agregar_juego_duplicado_409 _______________________
tests/test_public/test_api_juegos.py:55: in test_agregar_juego_duplicado_409
    assert r1.status_code == 201
E   assert 501 == 201
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
---------------------------- Captured stderr setup -----------------------------
INFO:src.app:POST /usuarios 201 65.2ms
------------------------------ Captured log setup ------------------------------
INFO     src.app:app.py:113 POST /usuarios 201 65.2ms
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /juegos 200 0.1ms
INFO:src.app:POST /usuarios/35/juegos 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /juegos 200 0.1ms
INFO     src.app:app.py:113 POST /usuarios/35/juegos 501 0.2ms
_____________________ test_listar_juegos_con_filtro_orden ______________________
tests/test_public/test_api_juegos.py:75: in test_listar_juegos_con_filtro_orden
    assert resp.status_code == 200
E   assert 501 == 200
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
---------------------------- Captured stderr setup -----------------------------
INFO:src.app:POST /usuarios 201 71.7ms
------------------------------ Captured log setup ------------------------------
INFO     src.app:app.py:113 POST /usuarios 201 71.7ms
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /juegos 200 0.1ms
INFO:src.app:POST /usuarios/36/juegos 501 0.2ms
INFO:src.app:GET /usuarios/36/juegos 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /juegos 200 0.1ms
INFO     src.app:app.py:113 POST /usuarios/36/juegos 501 0.2ms
INFO     src.app:app.py:113 GET /usuarios/36/juegos 501 0.2ms
________________________ test_listar_juegos_orden_desc _________________________
tests/test_public/test_api_juegos.py:93: in test_listar_juegos_orden_desc
    assert resp.status_code == 200
E   assert 501 == 200
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
---------------------------- Captured stderr setup -----------------------------
INFO:src.app:POST /usuarios 201 68.1ms
------------------------------ Captured log setup ------------------------------
INFO     src.app:app.py:113 POST /usuarios 201 68.1ms
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /juegos 200 0.2ms
INFO:src.app:POST /usuarios/37/juegos 501 0.2ms
INFO:src.app:GET /usuarios/37/juegos 501 0.1ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /juegos 200 0.2ms
INFO     src.app:app.py:113 POST /usuarios/37/juegos 501 0.2ms
INFO     src.app:app.py:113 GET /usuarios/37/juegos 501 0.1ms
________________________ test_actualizar_juego_usuario _________________________
tests/test_public/test_api_juegos.py:117: in test_actualizar_juego_usuario
    assert resp.status_code == 200
E   assert 501 == 200
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
---------------------------- Captured stderr setup -----------------------------
INFO:src.app:POST /usuarios 201 72.0ms
------------------------------ Captured log setup ------------------------------
INFO     src.app:app.py:113 POST /usuarios 201 72.0ms
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /juegos 200 0.2ms
INFO:src.app:POST /usuarios/38/juegos 501 0.2ms
INFO:src.app:PUT /usuarios/38/juegos/Q12395 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /juegos 200 0.2ms
INFO     src.app:app.py:113 POST /usuarios/38/juegos 501 0.2ms
INFO     src.app:app.py:113 PUT /usuarios/38/juegos/Q12395 501 0.2ms
_________________________ test_eliminar_juego_usuario __________________________
tests/test_public/test_api_juegos.py:136: in test_eliminar_juego_usuario
    assert resp.status_code == 200
E   assert 501 == 200
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
---------------------------- Captured stderr setup -----------------------------
INFO:src.app:POST /usuarios 201 72.2ms
------------------------------ Captured log setup ------------------------------
INFO     src.app:app.py:113 POST /usuarios 201 72.2ms
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /juegos 200 0.2ms
INFO:src.app:POST /usuarios/39/juegos 501 0.2ms
INFO:src.app:DELETE /usuarios/39/juegos/Q12395 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /juegos 200 0.2ms
INFO     src.app:app.py:113 POST /usuarios/39/juegos 501 0.2ms
INFO     src.app:app.py:113 DELETE /usuarios/39/juegos/Q12395 501 0.2ms
_______________________ test_listar_juegos_otro_usuario ________________________
tests/test_public/test_api_juegos.py:142: in test_listar_juegos_otro_usuario
    assert resp.status_code == 200
E   assert 501 == 200
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
---------------------------- Captured stderr setup -----------------------------
INFO:src.app:POST /usuarios 201 70.0ms
------------------------------ Captured log setup ------------------------------
INFO     src.app:app.py:113 POST /usuarios 201 70.0ms
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /usuarios/40/juegos 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /usuarios/40/juegos 501 0.2ms
__________________ test_listar_juegos_usuario_inexistente_404 __________________
tests/test_public/test_api_juegos.py:149: in test_listar_juegos_usuario_inexistente_404
    assert resp.status_code == 404
E   assert 501 == 404
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /usuarios/99999/juegos 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /usuarios/99999/juegos 501 0.2ms
__________________ test_agregar_juego_usuario_inexistente_404 __________________
tests/test_public/test_api_juegos.py:163: in test_agregar_juego_usuario_inexistente_404
    assert resp.status_code == 404
E   assert 501 == 404
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /juegos 200 0.1ms
INFO:src.app:POST /usuarios/99999/juegos 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /juegos 200 0.1ms
INFO     src.app:app.py:113 POST /usuarios/99999/juegos 501 0.2ms
________________ test_agregar_juego_usuario_fallo_wikidata_404 _________________
tests/test_public/test_api_juegos.py:181: in test_agregar_juego_usuario_fallo_wikidata_404
    assert resp.status_code == 404
E   assert 501 == 404
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
---------------------------- Captured stderr setup -----------------------------
INFO:src.app:POST /usuarios 201 60.4ms
------------------------------ Captured log setup ------------------------------
INFO     src.app:app.py:113 POST /usuarios 201 60.4ms
----------------------------- Captured stderr call -----------------------------
INFO:src.app:POST /usuarios/41/juegos 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 POST /usuarios/41/juegos 501 0.2ms
________________ test_sugerencia_devuelve_nombre_y_descripcion _________________
tests/test_public/test_api_sugerencia.py:24: in test_sugerencia_devuelve_nombre_y_descripcion
    assert resp.status_code == 200
E   assert 501 == 200
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
----------------------------- Captured stderr call -----------------------------
INFO:src.app:POST /usuarios 201 65.0ms
INFO:src.app:GET /juegos 200 0.2ms
INFO:src.app:POST /usuarios/42/juegos 501 0.2ms
INFO:src.app:GET /usuarios/42/sugerencia 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 POST /usuarios 201 65.0ms
INFO     src.app:app.py:113 GET /juegos 200 0.2ms
INFO     src.app:app.py:113 POST /usuarios/42/juegos 501 0.2ms
INFO     src.app:app.py:113 GET /usuarios/42/sugerencia 501 0.2ms
___________________ test_sugerencia_404_sin_juegos_que_tenga ___________________
tests/test_public/test_api_sugerencia.py:35: in test_sugerencia_404_sin_juegos_que_tenga
    assert resp.status_code == 404
E   assert 501 == 404
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
----------------------------- Captured stderr call -----------------------------
INFO:src.app:POST /usuarios 201 66.6ms
INFO:src.app:GET /usuarios/43/sugerencia 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 POST /usuarios 201 66.6ms
INFO     src.app:app.py:113 GET /usuarios/43/sugerencia 501 0.2ms
___________________ test_sugerencia_usuario_inexistente_404 ____________________
tests/test_public/test_api_sugerencia.py:41: in test_sugerencia_usuario_inexistente_404
    assert resp.status_code == 404
E   assert 501 == 404
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /usuarios/99999/sugerencia 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /usuarios/99999/sugerencia 501 0.2ms
___________________________ test_obtener_usuario_404 ___________________________
tests/test_public/test_api_usuarios.py:41: in test_obtener_usuario_404
    resp = client.get("/usuarios/99999")
/usr/local/lib/python3.10/site-packages/werkzeug/test.py:1162: in get
    return self.open(*args, **kw)
/usr/local/lib/python3.10/site-packages/flask/testing.py:235: in open
    response = super().open(
/usr/local/lib/python3.10/site-packages/werkzeug/test.py:1116: in open
    response_parts = self.run_wsgi_app(request.environ, buffered=buffered)
/usr/local/lib/python3.10/site-packages/werkzeug/test.py:988: in run_wsgi_app
    rv = run_wsgi_app(self.application, environ, buffered=buffered)
/usr/local/lib/python3.10/site-packages/werkzeug/test.py:1264: in run_wsgi_app
    app_rv = app(environ, start_response)
/usr/local/lib/python3.10/site-packages/flask/app.py:1536: in __call__
    return self.wsgi_app(environ, start_response)
/usr/local/lib/python3.10/site-packages/flask/app.py:1514: in wsgi_app
    response = self.handle_exception(e)
/usr/local/lib/python3.10/site-packages/flask/app.py:1511: in wsgi_app
    response = self.full_dispatch_request()
/usr/local/lib/python3.10/site-packages/flask/app.py:919: in full_dispatch_request
    rv = self.handle_user_exception(e)
/usr/local/lib/python3.10/site-packages/flask/app.py:917: in full_dispatch_request
    rv = self.dispatch_request()
/usr/local/lib/python3.10/site-packages/flask/app.py:902: in dispatch_request
    return self.ensure_sync(self.view_functions[rule.endpoint])(**view_args)  # type: ignore[no-any-return]
src/usuarios.py:50: in obtener_usuario
    if not USUARIOS[usuario_id - 1]:
E   IndexError: list index out of range
_________________________ test_actualizar_usuario_404 __________________________
tests/test_public/test_api_usuarios.py:47: in test_actualizar_usuario_404
    resp = client.put("/usuarios/99999", json={"nombre": "X"})
/usr/local/lib/python3.10/site-packages/werkzeug/test.py:1172: in put
    return self.open(*args, **kw)
/usr/local/lib/python3.10/site-packages/flask/testing.py:235: in open
    response = super().open(
/usr/local/lib/python3.10/site-packages/werkzeug/test.py:1116: in open
    response_parts = self.run_wsgi_app(request.environ, buffered=buffered)
/usr/local/lib/python3.10/site-packages/werkzeug/test.py:988: in run_wsgi_app
    rv = run_wsgi_app(self.application, environ, buffered=buffered)
/usr/local/lib/python3.10/site-packages/werkzeug/test.py:1264: in run_wsgi_app
    app_rv = app(environ, start_response)
/usr/local/lib/python3.10/site-packages/flask/app.py:1536: in __call__
    return self.wsgi_app(environ, start_response)
/usr/local/lib/python3.10/site-packages/flask/app.py:1514: in wsgi_app
    response = self.handle_exception(e)
/usr/local/lib/python3.10/site-packages/flask/app.py:1511: in wsgi_app
    response = self.full_dispatch_request()
/usr/local/lib/python3.10/site-packages/flask/app.py:919: in full_dispatch_request
    rv = self.handle_user_exception(e)
/usr/local/lib/python3.10/site-packages/flask/app.py:917: in full_dispatch_request
    rv = self.dispatch_request()
/usr/local/lib/python3.10/site-packages/flask/app.py:902: in dispatch_request
    return self.ensure_sync(self.view_functions[rule.endpoint])(**view_args)  # type: ignore[no-any-return]
src/app.py:132: in wrapper
    return f(*args, **kwargs)
src/app.py:152: in wrapper
    return f(usuario_id, *args, **kwargs)
src/usuarios.py:91: in actualizar_usuario
    if not USUARIOS[usuario_id - 1]:
E   IndexError: list index out of range
__________________________ test_eliminar_usuario_404 ___________________________
tests/test_public/test_api_usuarios.py:62: in test_eliminar_usuario_404
    resp = client.delete("/usuarios/99999")
/usr/local/lib/python3.10/site-packages/werkzeug/test.py:1177: in delete
    return self.open(*args, **kw)
/usr/local/lib/python3.10/site-packages/flask/testing.py:235: in open
    response = super().open(
/usr/local/lib/python3.10/site-packages/werkzeug/test.py:1116: in open
    response_parts = self.run_wsgi_app(request.environ, buffered=buffered)
/usr/local/lib/python3.10/site-packages/werkzeug/test.py:988: in run_wsgi_app
    rv = run_wsgi_app(self.application, environ, buffered=buffered)
/usr/local/lib/python3.10/site-packages/werkzeug/test.py:1264: in run_wsgi_app
    app_rv = app(environ, start_response)
/usr/local/lib/python3.10/site-packages/flask/app.py:1536: in __call__
    return self.wsgi_app(environ, start_response)
/usr/local/lib/python3.10/site-packages/flask/app.py:1514: in wsgi_app
    response = self.handle_exception(e)
/usr/local/lib/python3.10/site-packages/flask/app.py:1511: in wsgi_app
    response = self.full_dispatch_request()
/usr/local/lib/python3.10/site-packages/flask/app.py:919: in full_dispatch_request
    rv = self.handle_user_exception(e)
/usr/local/lib/python3.10/site-packages/flask/app.py:917: in full_dispatch_request
    rv = self.dispatch_request()
/usr/local/lib/python3.10/site-packages/flask/app.py:902: in dispatch_request
    return self.ensure_sync(self.view_functions[rule.endpoint])(**view_args)  # type: ignore[no-any-return]
src/app.py:132: in wrapper
    return f(*args, **kwargs)
src/app.py:152: in wrapper
    return f(usuario_id, *args, **kwargs)
src/usuarios.py:111: in eliminar_usuario
    USUARIOS[usuario_id - 1].popitem()
E   IndexError: list index out of range
____________________________ test_eliminar_usuario _____________________________
tests/test_public/test_api_usuarios.py:82: in test_eliminar_usuario
    assert "mensaje" in resp.get_json()
E   AssertionError: assert 'mensaje' in {'status': 'ok'}
E    +  where {'status': 'ok'} = get_json()
E    +    where get_json = <WrapperTestResponse 16 bytes [200 OK]>.get_json
----------------------------- Captured stderr call -----------------------------
INFO:src.app:POST /usuarios 201 67.2ms
INFO:src.app:DELETE /usuarios/48 200 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 POST /usuarios 201 67.2ms
INFO     src.app:app.py:113 DELETE /usuarios/48 200 0.2ms
____________________ test_juegos_fuente_wikidata_fallo_502 _____________________
tests/test_public/test_api_wikidata.py:31: in test_juegos_fuente_wikidata_fallo_502
    assert resp.status_code == 502
E   assert 200 == 502
E    +  where 200 = <WrapperTestResponse streamed [200 OK]>.status_code
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /juegos 200 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /juegos 200 0.2ms
_________________ test_juegos_fuente_wikidata_puebla_catalogo __________________
tests/test_public/test_api_wikidata.py:46: in test_juegos_fuente_wikidata_puebla_catalogo
    assert any(j.get("nombre") == "Zelda" for j in catalog_list)
E   assert False
E    +  where False = any(<generator object test_juegos_fuente_wikidata_puebla_catalogo.<locals>.<genexpr> at 0x7fbd4200c6d0>)
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /juegos 200 0.2ms
INFO:src.app:GET /juegos 200 0.1ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /juegos 200 0.2ms
INFO     src.app:app.py:113 GET /juegos 200 0.1ms
__________________________ test_juegos_busqueda_local __________________________
tests/test_public/test_api_wikidata.py:55: in test_juegos_busqueda_local
    assert len(data) >= 1
E   assert 0 >= 1
E    +  where 0 = len([])
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /juegos 200 0.2ms
INFO:src.app:GET /juegos 200 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /juegos 200 0.2ms
INFO     src.app:app.py:113 GET /juegos 200 0.2ms
__________________________ test_obtener_juego_por_id ___________________________
tests/test_public/test_api_wikidata.py:68: in test_obtener_juego_por_id
    assert resp.status_code == 200
E   assert 501 == 200
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /juegos/Q9999 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /juegos/Q9999 501 0.2ms
________________________ test_obtener_juego_por_id_404 _________________________
tests/test_public/test_api_wikidata.py:96: in test_obtener_juego_por_id_404
    assert resp.status_code == 404
E   assert 501 == 404
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /juegos/QNOEXISTE 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /juegos/QNOEXISTE 501 0.2ms
_________________ test_obtener_juego_por_id_fallo_wikidata_404 _________________
tests/test_public/test_api_wikidata.py:178: in test_obtener_juego_por_id_fallo_wikidata_404
    assert resp.status_code == 404
E   assert 501 == 404
E    +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
----------------------------- Captured stderr call -----------------------------
INFO:src.app:GET /juegos/QERROR 501 0.2ms
------------------------------ Captured log call -------------------------------
INFO     src.app:app.py:113 GET /juegos/QERROR 501 0.2ms
================================ tests coverage ================================
_______________ coverage: platform linux, python 3.10.20-final-0 _______________

Name                 Stmts   Miss  Cover   Missing
--------------------------------------------------
src/__init__.py          0      0   100%
src/app.py              77     16    79%   77-79, 88, 134-138, 154-157, 234-236
src/auth.py             53     22    58%   29-34, 45, 55-61, 72, 79, 84, 99-107
src/auth_common.py      44     17    61%   35, 43, 48-52, 66, 74, 80-86, 91
src/filtros.py          20     15    25%   42-47, 59-61, 87-92
src/juegos.py           34     17    50%   47, 60-63, 99-105, 119-123
src/store.py           121     30    75%   103-106, 120, 136-137, 174-188, 206, 237-256, 278, 297-314
src/sugerencias.py      19     11    42%   39-42, 55-57, 73-76
src/usuarios.py         31      2    94%   51, 92
src/wikidata.py        110     75    32%   50, 62, 74-79, 91, 104-107, 120-123, 136-156, 175, 187, 199, 211, 223-231, 247-258, 271, 284, 296-306
--------------------------------------------------
TOTAL                  509    205    60%
FAIL Required test coverage of 70% not reached. Total coverage: 59.72%
=========================== short test summary info ============================
FAILED tests/test_metrics.py::test_static_analysis_ruff - AssertionError: Análisis estático (ruff) falló en src/:
  src/juegos.py:29:22: F401 [*] `datetime.datetime` imported but unused
  src/juegos.py:29:32: F401 [*] `datetime.timezone` imported but unused
  src/juegos.py:32:62: F401 [*] `.store._persist_listas` imported but unused
  src/juegos.py:33:15: F401 [*] `.wikidata` imported but unused
  src/juegos.py:34:15: F401 [*] `.filtros` imported but unused
  src/sugerencias.py:24:8: F401 [*] `random` imported but unused
  src/sugerencias.py:25:19: F401 [*] `flask.request` imported but unused
  src/wikidata.py:30:8: F401 [*] `requests` imported but unused
  src/wikidata.py:34:15: F401 [*] `.filtros` imported but unused
  Found 9 errors.
  [*] 9 fixable with the `--fix` option.
  
assert 1 == 0
 +  where 1 = CompletedProcess(args=['/usr/local/bin/python', '-m', 'ruff', 'check', '/app/src', '--output-format=concise'], returncode=1, stdout='src/juegos.py:29:22: F401 [*] `datetime.datetime` imported but unused\nsrc/juegos.py:29:32: F401 [*] `datetime.timezone` imported but unused\nsrc/juegos.py:32:62: F401 [*] `.store._persist_listas` imported but unused\nsrc/juegos.py:33:15: F401 [*] `.wikidata` imported but unused\nsrc/juegos.py:34:15: F401 [*] `.filtros` imported but unused\nsrc/sugerencias.py:24:8: F401 [*] `random` imported but unused\nsrc/sugerencias.py:25:19: F401 [*] `flask.request` imported but unused\nsrc/wikidata.py:30:8: F401 [*] `requests` imported but unused\nsrc/wikidata.py:34:15: F401 [*] `.filtros` imported but unused\nFound 9 errors.\n[*] 9 fixable with the `--fix` option.\n', stderr='').returncode
FAILED tests/test_public/test_api_auth.py::test_registro_crea_usuario_y_hash - assert 409 == 201
 +  where 409 = <WrapperTestResponse streamed [409 CONFLICT]>.status_code
FAILED tests/test_public/test_api_auth.py::test_token_permite_acceder_a_su_lista - KeyError: 'id'
FAILED tests/test_public/test_api_auth.py::test_token_expirado_rechazado_401 - KeyError: 'id'
FAILED tests/test_public/test_api_auth.py::test_no_puedo_modificar_otro_usuario - KeyError: 'id'
FAILED tests/test_public/test_api_juegos.py::test_listar_juegos_usuario_vacio - assert 501 == 200
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_juegos.py::test_agregar_juego_usuario - assert 501 == 201
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_juegos.py::test_agregar_juego_duplicado_409 - assert 501 == 201
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_juegos.py::test_listar_juegos_con_filtro_orden - assert 501 == 200
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_juegos.py::test_listar_juegos_orden_desc - assert 501 == 200
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_juegos.py::test_actualizar_juego_usuario - assert 501 == 200
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_juegos.py::test_eliminar_juego_usuario - assert 501 == 200
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_juegos.py::test_listar_juegos_otro_usuario - assert 501 == 200
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_juegos.py::test_listar_juegos_usuario_inexistente_404 - assert 501 == 404
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_juegos.py::test_agregar_juego_usuario_inexistente_404 - assert 501 == 404
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_juegos.py::test_agregar_juego_usuario_fallo_wikidata_404 - assert 501 == 404
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_sugerencia.py::test_sugerencia_devuelve_nombre_y_descripcion - assert 501 == 200
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_sugerencia.py::test_sugerencia_404_sin_juegos_que_tenga - assert 501 == 404
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_sugerencia.py::test_sugerencia_usuario_inexistente_404 - assert 501 == 404
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_usuarios.py::test_obtener_usuario_404 - IndexError: list index out of range
FAILED tests/test_public/test_api_usuarios.py::test_actualizar_usuario_404 - IndexError: list index out of range
FAILED tests/test_public/test_api_usuarios.py::test_eliminar_usuario_404 - IndexError: list index out of range
FAILED tests/test_public/test_api_usuarios.py::test_eliminar_usuario - AssertionError: assert 'mensaje' in {'status': 'ok'}
 +  where {'status': 'ok'} = get_json()
 +    where get_json = <WrapperTestResponse 16 bytes [200 OK]>.get_json
FAILED tests/test_public/test_api_wikidata.py::test_juegos_fuente_wikidata_fallo_502 - assert 200 == 502
 +  where 200 = <WrapperTestResponse streamed [200 OK]>.status_code
FAILED tests/test_public/test_api_wikidata.py::test_juegos_fuente_wikidata_puebla_catalogo - assert False
 +  where False = any(<generator object test_juegos_fuente_wikidata_puebla_catalogo.<locals>.<genexpr> at 0x7fbd4200c6d0>)
FAILED tests/test_public/test_api_wikidata.py::test_juegos_busqueda_local - assert 0 >= 1
 +  where 0 = len([])
FAILED tests/test_public/test_api_wikidata.py::test_obtener_juego_por_id - assert 501 == 200
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_wikidata.py::test_obtener_juego_por_id_404 - assert 501 == 404
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
FAILED tests/test_public/test_api_wikidata.py::test_obtener_juego_por_id_fallo_wikidata_404 - assert 501 == 404
 +  where 501 = <WrapperTestResponse streamed [501 NOT IMPLEMENTED]>.status_code
=================== 29 failed, 15 passed, 7 skipped in 3.65s ===================
