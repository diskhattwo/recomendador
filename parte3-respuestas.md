# Comandos `curl` de la parte 3 

Ejemplos del funcionamiento de los *endpoints de usuario* con `curl`. Usamos el **swagger** para facilitar la ejecucion de consultas.

## Crear usuario
Se llama al endpoint `/usuarios` usando el metodo **POST** y agregando un cuerpo con el nombre:

```bash
curl -X 'POST' \
  'http://localhost:5000/usuarios' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "nombre": "hola"
}'
```
Como respuesta recibimos el codigo de estado `201 Created` que nos indica que el usuario *fue creado*. Ademas, obtenemos el *cuerpo de respuesta completo*:

```json
{
  "id": 1,
  "nombre": "hola"
}
```

### Caso excepcional - Datos de usuario invalidos
Hacemos la llamada a la creacion de usuario con **datos invalidos**:
```bash
curl -X 'POST' \
  'http://localhost:5000/usuarios' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "nombre": Roberto
}'
```

Obtenemos como codigo de respuesta `400 BAD REQUEST` indicandonos que el *servidor no pudo procesar la consulta*.

## Obtener usuario
Se llama al endpoint `/usuarios/3` usando el metodo **GET**:

```bash
curl -X 'GET' \
  'http://localhost:5000/usuarios/3' \
  -H 'accept: application/json'
```

Obtenemos como respuesta el codigo de estado `200 OK` que indica la solicitud fue aceptada y tuvo exito. Luego se devuelve el *cuerpo de respuesta del usuario solicitado*:

```json
{
  "id": 3,
  "nombre": "marconopaga"
}
```

### Caso excepcional - Usuario no existe
Hacemos una llamada al endpoint con buscando un usuario que no existe:

```bash
curl -X 'GET' \
  'http://localhost:5000/usuarios/777' \
  -H 'accept: application/json'
```

Obtenemos como respuesta el codigo de estado `404 NOT FOUND` indicando que no se encontro el usuario. Ademas, obtenemos una *respuesta del server indicando el error*:

```json
{
  "error": "usuario no existe"
}
```

## Actualizar usuario
Se llama al endpoint `/usuarios/1` con el metodo **PUT** y el *cuerpo con el nuevo nombre para el usuario*:

```bash
curl -X 'PUT' \
  'http://localhost:5000/usuarios/1' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "nombre": "HOLAHOLA"
}'
```
Como respuesta se obtiene el codigo de estado `200 OK` indicando que todo salio bien. Ademas, obtenemos el *cuerpo de respuesta del usuario actualizado*:

```json
{
  "id": 1,
  "nombre": "HOLAHOLA"
}
```

### Caso excepcional - Usuario no existe
Hacemos nuevamente como en el caso excepcional anterior una llamada al endpoint buscando un usuario que no existe:

```bash
curl -X 'PUT' \
  'http://localhost:5000/usuarios/123' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
  "nombre": "HOLAHOLA"
}'
```

Obtenemos nuevamente como respuesta el codigo de estado `404 NOT FOUND` indicando que no se encontro el usuario. Ademas, obtenemos la *respuesta del server indicando el error*:

```json
{
  "error": "usuario no existe"
}
```

## Eliminar usuario
Se llama al endpoint `/usuarios/1` con el metodo **DELETE**

```bash
curl -X 'DELETE' \
  'http://localhost:5000/usuarios/1' \
  -H 'accept: application/json'
```
Como respuesta obtenemos el codigo `200 OK` y un *cuerpo de respuesta indicando que el borrado salio bien*:

```json
{
  "mensaje": "ok"
}
```
### Caso excepcional - Usuario no existe
Hacemos lo mismo con **DELETE** buscando un usuario que no existe:

```bash
curl -X 'DELETE' \
  'http://localhost:5000/usuarios/321' \
  -H 'accept: application/json'
```

Obtenemos nuevamente el codigo de estado `404 NOT FOUND`. Ademas, obtenemos la *respuesta del server indicando el error*:

```json
{
  "error": "usuario no existe"
}
```

## Listar usuarios
Antes de hacer el listado creamos varios usuarios nuevos. Llamamos al endpoint `/usuarios` con el metodo **GET**:

```bash
curl -X 'GET' \
  'http://localhost:5000/usuarios' \
  -H 'accept: application/json'
```
Se obtiene como respuesta el codigo de estado `200 OK` y una lista con *todos los cuerpos de respuesta de cada usuario*:

```json
[
  {
    "id": 3,
    "nombre": "marconopaga"
  },
  {
    "id": 4,
    "nombre": "lalala"
  },
  {
    "id": 5,
    "nombre": "blablabla"
  }
]
```