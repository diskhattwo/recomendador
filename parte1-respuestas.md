# PARTE 1

## Ejemplo 1 — Búsqueda de entidades en Wikidata
```bash
curl -A "LabRedes2026/1.0" "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=zelda&language=es&format=json" | python3 -m json.tool
```

### Preguntas guía: 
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

## Ejemplo 2 — Obtener una entidad por ID
```bash
curl -A "LabRedes2026/1.0" "https://www.wikidata.org/w/api.php?action=wbgetentities&ids=Q12395&format=json&props=labels|descriptions|claims" | python3 -m json.tool
```
### Preguntas guía: 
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

## Ejemplo 3 — Búsqueda con otro término y límite
```bash
curl -A "LabRedes2026/1.0" "https://www.wikidata.org/w/api.php?action=wbsearchentities&search=mario&language=es&limit=5&format=json" | python3 -m json.tool
```

### Preguntas guía: 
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

## Ejemplo 4 — Búsqueda con 2 términos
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

## Ejemplo 5 — Obtener claims por ID y ID de propiedad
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

