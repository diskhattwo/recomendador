# Informe


## Parte 1 - Jugando con APIs (curl)

### Ejemplo 1 — Búsqueda de entidades en Wikidata
```bash
curl -A "LabRedes2026/1.0" "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=zelda&language=es&format=json" | python3 -m json.tool
```

#### Preguntas guía: 
- ¿Qué valor aparece en la clave `searchinfo.search`? 

    En la clave `searchinfo.search` aparece el valor `"zelda"` especificado en la consulta de curl.

```json
{
    "searchinfo": {
        "search": "zelda"
    },
    ...
}
```

- En la lista search, elegí un resultado que parezca un videojuego: ¿cuál es su ***id
(Q-id), label y description***?

```json
{
    ...
    "search": [ 
        ...
        {
            "id": "Q2571225",
            "title": "Q2571225",
            "pageid": 2481100,
            "concepturi": "http://www.wikidata.org/entity/Q2571225",
            "repository": "wikidata",
            "url": "//www.wikidata.org/wiki/Q2571225",
            "display": {
                "label": {
                    "value": "Zelda",
                    "language": "en"
                },
                "description": {
                    "value": "Israeli poet (1914\u20131984)",
                    "language": "en"
                }
            },
            "label": "Zelda",
            "description": "Israeli poet (1914\u20131984)",
            "match": {
                "type": "label",
                "language": "es",
                "text": "Zelda"
            }
        },
        ...
    ],
    ...
}
```

Los parametros ***id (Q-id)***, ***label*** y ***desription*** del videojuego son: 
```json 
"id": "Q2571225"
"label": "Zelda"
"description": "Israeli poet (1914\u20131984)"
```

### Ejemplo 2 — Obtener una entidad por ID
```bash
curl -A "LabRedes2026/1.0" "https://www.wikidata.org/w/api.php?action=wbgetentities&ids=Q12395&format=json&props=labels|descriptions|claims" | python3 -m json.tool
```
#### Preguntas guía: 
- Dentro de `entities.<QID>.labels`, ¿qué ***value*** aparece para el idioma ***es*** y para ***en***?

    Tanto para el idioma ***en*** como ***es*** aparece el valor:
```json
"value": "The Legend of Zelda"
```

- Dentro de `entities.<QID>.descriptions`, ¿qué descripción en ***es*** te devuelve para ese juego?

    La descripcion que se devuelve para ***es*** es la siguiente:

```json
...
"es": {
    "language": "es",
    "value": "videojuego de 1986"
},
...
```

### Ejemplo 3 — Búsqueda con otro término y límite
```bash
curl -A "LabRedes2026/1.0" "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=mario&language=es&limit=5&format=json" | python3 -m json.tool
```

#### Preguntas guía: 
- ¿Cuántos elementos hay en la lista `search` cuando usás `limit=5`? 

    Dentro de la lista `search` habran unicamente *5 elementos* gracias al `limit=5`.

- ¿Encontrás en los resultados algún videojuego de la saga Mario? ¿Cuál es su **id** y su **description**?

    Dentro de los resultados se puede encontrar el siguiente elemento:

```json
...
{
    "id": "Q4803535",
    "title": "Q4803535",
    "pageid": 4590001,
    "concepturi": "http://www.wikidata.org/entity/Q4803535",
    "repository": "wikidata",
    "url": "//www.wikidata.org/wiki/Q4803535",
    "display": {
        "label": {
            "value": "Mario",
            "language": "en"
        },
        "description": {
            "value": "media franchise",
            "language": "en"
        }
    },
    "label": "Mario",
    "description": "media franchise",
    "match": { 2 términos
```bash
curl -A "LabRedes2026/1.0" "https://www.wikidata.org/w/api.php?action=wbsearchentities&sear
        "type": "label",
        "language": "es",
        "text": "Mario"
    }
}
...
```

El **id** y **description** correspondiente estan dados por:
```json
    "id": "Q4803535",
    "description": "media franchise"
```

### Ejemplo 4 — Búsqueda con 2 términos
```bash
curl -A "LabRedes2026/1.0" "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=amores%20perros&language=es&format=json" | python3 -m json.tool
```
    
Se hace una busqueda con espacios incluyendo 2 términos con lenguaje español. Un resultado obtenido es el siguiente:

```json
{
    "searchinfo": {
        "search": "amores perros"
    },
    "search": [
        {
            "id": "Q474098",
            "title": "Q474098",
            "pageid": 446907,
            "concepturi": "http://www.wikidata.org/entity/Q474098",
            "repository": "wikidata",
            "url": "//www.wikidata.org/wiki/Q474098",
            "display": {
                "label": {
                    "value": "Amores perros",
                    "language": "en"
                },
                "description": {
                    "value": "2000 film by Alejandro Gonz\u00e1lez I\u00f1\u00e1rritu",
                    "language": "en"
                }
            },
            "label": "Amores perros",
            "description": "2000 film by Alejandro Gonz\u00e1lez I\u00f1\u00e1rritu",
            "match": {
                "type": "label",
                "language": "es",
                "text": "Amores perros"
            }
        },
        ...
    ],
    "success": 1
}

```

### Ejemplo 5 — Obtener claims por ID y ID de propiedad
```bash
curl -A "LabRedes2026/1.0" "https://www.wikidata.org/w/api.php?action=wbgetclaims&entity=Q1669142&property=P12134&format=json" | python3 -m json.tool
```

Segun Wikidata un claim es una unidad básica de información estructurada que describe una característica de una entidad. En la consulta se busca el claim con ID=P12134 para la entidad con ID=Q1669142. El resultado es el siguiente:

```json
{
    "claims": {
        "P12134": [
            {
                "mainsnak": {
                    "snaktype": "value",
                    "property": "P12134",
                    "hash": "77e6b1e73f2e44bfb74a1fa4dc6d39fd0e9eefce",
                    "datavalue": {
                        "value": "tapper",
                        "type": "string"
                    },
                    "datatype": "external-id"
                },
                "type": "statement",
                "id": "Q1669142$7abd540d-434b-87c0-ad70-0bce6c74f525",
                "rank": "normal"
            }
        ]
    }
}

```

## Parte 3 - API de usuarios

Ejemplos del funcionamiento de los *endpoints de usuario* con `curl`. Usamos el **swagger** para facilitar la ejecucion de consultas.

### Crear usuario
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

#### Caso excepcional - Datos de usuario invalidos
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

### Obtener usuario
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

#### Caso excepcional - Usuario no existe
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

### Actualizar usuario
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

#### Caso excepcional - Usuario no existe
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

### Eliminar usuario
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
#### Caso excepcional - Usuario no existe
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

### Listar usuarios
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

## Descripción de módulos

### Modulo auth.py

Los usuarios pueden crearse arbitrariamente solo con un nombre, o registrarse con username, nombre y password. El modulo auth.py se encarga de esto ultimo. 

El endpoint `/auth/registro` (**POST**) se encarga de recibir estos argumentos en un body **JSON** para registrar un usuario al sistema. 

Luego se puede utilizar el endpoint `/auth/login` (**POST**), que recibe un body **JSON** con argumentos *username* y *password*. Este ultimo endpoint devuelve un ***token*** vinculado al *id del usuario* que se utiliza para autentificarse y habilitar operaciones de *actualizar y eliminar el usuario*, y *agregar, eliminar o modificar un juego a la lista de ese usuario*.

### Modulo juegos.py

Archivo que permite al usuario listar (**GET**), agregar (**POST**), actualizar (**PUT**) y eliminar (**DELETE**) juegos que se encuentren asociados al mismo, estos juegos provienen de la **Wikidata** y serán almacenados en la base de datos de cada usuario.

juegos.py implementa los endpoints para que el usuario pueda listar (**GET**), agregar (**POST**), actualizar (**PUT**) y eliminar (**DELETE**) juegos de su lista personal (no de todo el catálogo proveniente de **Wikidata**). Los juegos son listados, agregados, actualizados y eliminados a través del **JSON** obtenido/mandado por los endpoints. El usuario cuando quiera listar sus juegos puede decidir en el orden que estos serán plasmados en el cuerpo del mensaje, esto es posible por los query params en la URL:

- `.?genero=acción` (filtra por género, en este caso acción).

- `.?ordenar=fecha_lanzamiento` (los ordena según su fecha de lanzamiento, nombre o fecha que se agregó el juego).

- `.?orden=desc` (ordena esa fechas de manera descendente o ascendente).

Los juegos listados serán plasmados en el **JSON** con el formato que nos brinda *_enriquecer_item*

### Modulo sugerencias.py

La funcion principal del modulo consiste en la eleccion aleatoria de un juego perteneciente a la lista general de juegos de un usuario. Opcionalmente, se pueden filtrar aquellos juegos que pertenezcan a un determinado genero solicitado.

El endpoint asociado es la ruta /usuarios/{user_id}/sugerencia, donde se puede agregar el parametro de consulta `?genero=...`. Este parametro se utiliza para el filtrado opcional de juegos de tal genero.

El modulo devuelve un **JSON** con la informacion detallada del juego elegido o un **error 404** en caso de que el usuario no exista o este no tenga juegos asignados a su lista general.

### Modulo usuarios.py
En este modulo se encuentran las funciones necesarias para crear, actualizar y eliminar un usuario mediante los endpoints `/usuarios` (**POST**), `/usuarios/<int:usuario_id>` (**PUT**) y `/usuarios/<int:usuario_id>` (**DELETE**) respectivamente, asi como para obtener un usuario en `/usuarios/<int:usuario_id>` (**GET**) y listar los usuarios existentes en `/usuarios` (**GET**). Los endpoints de crear y actualizar usuario reciben un body **JSON** en el cual solo se debe agregar el nombre.

### Modulo wikidata.py

En *wikidata.py* están las funciones para implementar el obtener juegos de **Wikidata** y agregarlos al catálogo local (base de datos del servidor), listar los juegos existentes en el catálogo y obtener un juego según su id.

Con la ruta `/juegos` se puede buscar un juego en **Wikidata** según un *string dado (opcional)* o listar los juegos que hay en el catálogo local, permitiendo filtrar y ordenar. Para lograr esto, nos fijamos si se *especificó o no* la búsqueda en **Wikidata**, de ser el caso que no, se devuelve el catálogo filtrado por nombre. Si se especificó que la fuente es **Wikidata**, se va buscar según ese string, filtrando para que queden solo los elementos que sean juegos (eso se verifica con la propiedad  P31, esta debe ser P7889, es decir, videojuego), se recolecta la información necesaria (nombre, plataforma, género, etc), se mapea y guarda en el catálogo, devolviendo una lista filtrada y ordenada con los juegos encontrados. Si no se especifica la fuente se asume que es local y si no se manda un string para la búsqueda se devuelve todo el catálogo.

Con la ruta `/juegos/<id>`, dado un id se devuelve el juego que posee tal id, si el juego no existe en el catálogo se busca en **Wikidata**, se obtiene toda la entidad y se verifica que sea un juego (P31 = P7889), una vez que tenemos su información, lo mapeamos y guardamos en el catálogo.

## Metodología de trabajo en equipo
La metodologia para el trabajo en el proyecto fue la recomendada por la catedra. Las tareas se asignaron de la siguiente manera:

- (1) **Usuarios y store**: Máximo Miranda
- (2) **Lista de juegos y filtros**: Yamila Oneto
- (3) **Sugerencias**: Marco Pagano
- (4) **Wikidata**: Sofia Jerez
- (5) **Integración grupalmente**


## Video y presentacion

[link al video](https://drive.google.com/file/d/1-GEae_EmcUVw6q5q0j4gc48s8hHtSggf/view?usp=sharing) y a la [presentacion](https://drive.google.com/file/d/16KcBnoFyFhmFr3PI8SlvTsWWx1mzioq7/view?usp=sharing) utilizada

## Glosario

- **Flask**: framework minimalista escrito en **Python** para la creación y el desarrollo de aplicaciones web y **APIs** con rapidez, flexibilidad y seguridad.

- **Werkzeug**: colección de bibliotecas para la creación de aplicaciones web con la interfaz **WSGI** (Web Server Gateway Interface). Dentro del proyecto se utiliza la librería `security` para implementar la seguridad correspondiente a la autenticación de usuarios.

- **Swagger**: conjunto de herramientas que ayuda en la implementación del diseño, documentación, pruebas y consumos de la **API REST** durante el desarrollo de la aplicación web.

- **API REST**: *interfaz de programación de aplicaciones* (**API**) que utiliza los principios del estilo arquitectónico de *transferencia de estado representacional* (**REST**). Con ella se logra que un cliente pueda comunicarse con un servidor para obtener o manipular recursos. Se utilizan operaciones como **GET**, **PUT**, **POST** y **DELETE**.

- **Recurso**: entidad identificada por una *URL* (p. ej. un usuario, una lista de juegos). En **REST**, las operaciones se aplican sobre recursos.

- **CRUD**: acrónimo de *Create, Read, Update, Delete*. Representan las operaciones fundamentales en la manipulación de elementos persistentes en una base de datos.

- **Operacion REST**: aquellas acciones que se pueden realizar sobre un recurso. Como respuesta se devuelven códigos de estado que indican el resultado de la operación. Utilizan los metodos del protocolo **HTTP** para definir el motivo de la interacción:

    - **GET**: obtención de un recurso existente.
    - **PUT**: modificación de recurso existente.
    - **POST**: creación de nuevo recurso.
    - **DELETE**: borrado de recurso.

- **Códigos de estado HTTP**: códigos de respuesta que indican el resultado de una **operación REST**. Se clasifican en 5 clases principales que van desde los valores **1xx al 5xx**. Los conjuntos de valores representan los siguientes resultados:

    - **Códigos 1xx** (*Informativos*): la solicitud fue recibida y el proceso continua.
    - **Códigos 2xx** (*Éxito*): la acción fue recibida, entendida y aceptada correctamente.
    - **Códigos 3xx** (*Redirecciones*): el cliente debe tomar una acción adicional para completar la petición. 
    - **Códigos 4xx** (*Error del cliente*): la solicitud tiene sintaxis incorrecta o no pudo completarse.
    - **Códigos 5xx** (*Error del servidor*): el servidor falló y no pudo completar la solicitud.

- **Endpoint**: *URL* (ruta) que expone una operación de la **API**; típicamente un método **HTTP** sobre un path (ej. GET /usuarios). 

- **Idempotencia**: una operación es idempotente si ejecutarla varias veces *produce el mismo resultado* que una vez (ej. GET no cambia estado; PUT de un mismo cuerpo suele ser idempotente).

- **Contrato de API**: especificación que define métodos, rutas, cuerpos y respuestas esperadas. Se utiliza como referencia para el desarrollo de la aplicación.

- **Proxy**: intermediario que funciona como puente para la comunicación entre el cliente, el servidor y la Internet. Nuestra API actúa como cliente frente a Wikidata y como servidor frente al usuario; ante fallos de la API externa devolvemos 502 (Bad Gateway).

**Claim (Wikidata)**: unidad básica de información compuesta por un par *propiedad-valor* (ej. P136: genero) que describe un elemento. Es la estructura que la API consume para obtener los metadatos de los juegos.

- **Cobertura de Tests**: métrica utilizada para indicar el *porcentaje de código fuente ejecutado* durante la corrida de un conjunto de tests.

- **Complejidad Ciclomática**: métrica utilizada para indicar la *complejidad de un programa*. Se basa en la medida de la cantidad de caminos independientes posibles dentro de la ejecución del código. Se busca la menor complejidad posible para mejorar la eficiencia del programa. Se limita para asegurar o ayudar a que los programas necesiten menos recursos a la hora de ejecutarse.

- **Linters**: herramientas de análisis sintáctico para la deteccion de *malas prácticas y errores de sintaxis* sobre el código desarrollado.

- **Docker**: herramienta que permite la creación, ejecución y empaquetado de aplicaciones mediante imágenes y contenedores digitales que facilitan la portabilidad y uso de las mismas.

- **Health Check**: diagnóstico para la evaluación del rendimiento y disponibilidad de la aplicación en estado de ejecución.

- **Timeout**: tiempo de espera máximo para la obtención de una respuesta por parte del servidor antes de la interrupción de la conexión.

- **Variables de Entorno**: pares clave-valor configurados en el entorno del sistema operativo de un contenedor para modificar el comportamiento de las aplicaciones sin alterar su código fuente. Dentro del proyecto las usamos principalmente para el modo de ejecución de **Flask** (ej. FLASK_DEBUG=1) y para indicar el **User-Agent** (ej. WIKIDATA_USER_AGENT=LabRedes2026/1.0) en la comunicación con **Wikidata**.

- **Hash de contraseña**: resultado de aplicar un algoritmo criptográfico unidireccional a una contraseña en texto plano. Se utiliza para almacenar credenciales de forma segura en la base de datos, permitiendo la autenticación mediante la comparación de hashes en lugar de comparar el texto original.

- **Token**: unidad de valor utilizada para la autenticación de usuarios en la interacción con la aplicación web. Se utilizan *hashes de contraseña* para hacer mas robusta la seguridad de la autenticación.

- **TTL**: (*'Time to Live'*) es un valor numérico que define el tiempo máximo de persistencia de un elemento en la base de datos. Principalmente se utiliza para la definición del *tiempo de vida de un token*.

## Preguntas conceptuales y reflexión

Los tests son utiles a la hora de verificar el **comportamiento de los modulos**, ya que nos ayuda a ver si este es el esperado es el obtenido. Pensar en la **cobertura** nos asegura que hayamos probado todas las funcionalidades que nos otorga el modulo a testear, las bifurcaciones, los casos borde y posibles comportamientos inesperados.

**Docker** nos permite generar un entorno de trabajo portable que sea utilizado por todos los del grupo **sin preocuparse por dependencias, sistema operativo, entorno**, etc.

A la hora de **debuggear** se utilizaron printeos/salidas por consola de variables para verificar el contenido de estas y para indicar los flujo que podria tomar el modulo.

## Decisiones de diseño

Una decisión de diseño que me permitió tener complejidad ciclomatica adecuada y poder tener más control del flujo de información fue utilizar otras funciones para verificar condiciones que devuelven **códigos HTTP** o que devuelven los elementos que necesitaba en cada momento, un ejemplo seria que en *_lista_usuario* utilice solo la segunda parte de la tupla obtenida de *obtener_usuario(usuario_id)* para corroborar que existe ese usuario y poder listar sus juegos, es decir, traslade un status conveniente de una función a otra.

Dentro de los tests privados de sugerencias se tomo la decision de hacer llamadas a busquedas de juegos a **Wikidata** para lograr integracion. Los tests tardan unos segundos en ejecutarse debido a que se hacen las llamadas con *client* a **Wikidata** para agregar los juegos al catalogo.

## Autenticación básica

### Cómo implementaste el hashing de contraseña (qué librería usaste)

Para implementar la autentificacion, se necesito primero implementar un hashing de contraseña. esto es cifrar la contraseña provista por el usuario de manera que no se almacene como texto plano. Para ello se utilizo **Werkzeug**, que es una libreria para **WSGI**. **WSGI** es un "*protocolo*" que se asegura de que nuestra aplicacion web pueda comunicarse con nuestro servidor.

### Cómo funciona la expiración de tokens.
Los *token de usuario* se le asignan a uno previamente registrado cuando este inicia sesion en el sistema. ademas de asignar un token, se asigna un *tiempo valido antes de que este se expire*. El tiempo de expiracion es de 60 minutos. 

Luego de que este haya expirado, el usuario no podra *modificar* su informacion, *agregar juegos* a su lista ni *eliminar* su usuario. En el caso de que el token del usuario se haya expirado, este puede volver a *iniciar sesion* para que se le asigne un nuevo token valido y un nuevo tiempo de expiracion.

### Cómo probar login y uso del token con curl.
Para probar el login, primero se debe registrar un usuario utilizando el endpoint `/auth/registro`.
con este input:

```bash
curl -X 'POST' \
 'http://localhost:5000/auth/registro' \
 -H 'accept: application/json' \
 -H 'Content-Type: application/json' \
 -d '{
 "username": "hola",
 "nombre": "hola",
 "password": "hola"
}'
```

el output es el siguiente:

```json
{
   "id":1,
   "nombre":"hola"
}
```

lo que significa que el usuario fue registrado correctamente.

Luego se debe iniciar sesion con el endpoint `/auth/login`. tomando el ejemplo anterior, este seria el input:

```bash
curl -X 'POST' \
 'http://localhost:5000/auth/login' \
 -H 'accept: application/json' \
 -H 'Content-Type: application/json' \
 -d '{
 "username": "hola",
 "password": "hola"
}'
```

el output es el siguiente:

```json
{
   "token":"fb14cbc4227949eea0d46faf7ce897d0"
}
```

el login se realizo correctamente y ese es el *token asignado a mi usuario*.

Un ejemplo de uso del token es *utilizarlo para cambiar mi nombre de usuario*:

```bash
curl -X 'PUT' \
 'http://localhost:5000/usuarios/1' \
 -H 'accept: application/json' \
 -H 'Content-Type: application/json' \
 -H 'Authorization: Token fb14cbc4227949eea0d46faf7ce897d0' \
 -d '{
 "nombre": "max"
}'
```
produce el siguiente output:

```json
{
   "id":1,
   "nombre":"max"
}
```

y en el caso de querer *modificar un usuario_id que no es el asignado al token*, nos salta el siguiente error:

```json
{
 "error": "No autorizado"
}
```

esto ocurre tambien en el caso en el que el token se expira.


## Uso de IA en el proyecto

En este proyecto utilizamos inteligencia artificial en cuestiones relacionadas con el código, más que nada para preguntar dudas del lenguaje, manejo de diccionarios, correcciones de gramática, documentación sobre Wikidata y distintas librerías, y chequear si un bloque de código estaba bien o no. 

Nuestro criterio para aceptar las respuestas recibidas fue el entender lo que estábamos leyendo y que no se contradiga con información que teníamos de antemano.