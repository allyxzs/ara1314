![demo](assets/demo.gif)

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

# ![logo](assets/logo.svg) ARA 1314 · Taller de Museos

> Una mesa educativa que convierte la visita al museo en proyectos prácticos ajustados al público, el tiempo y los materiales.

Interfaz en inglés (predeterminado), portugués y español — usa el selector EN/PT/ES; tu preferencia se guarda en localStorage.

## Qué hace

El Ateliê de Museus ("cria projetos inspirados em museus") puntúa seis proyectos de taller inspirados en museos según público, minutos disponibles, tamaño del grupo, materiales a mano y temas — y arma pasos cronometrados, materiales faltantes, facilitadores y cantidades por participante.

- Seis modelos de proyecto (mosaico, teatro de sombras, detectives de objetos, galería en miniatura, mapa sonoro, estandarte textil)
- Puntuación transparente: temas, cobertura de materiales, tiempo y público
- Plan de pasos cronometrado en tus minutos, facilitadores cada 12 participantes
- Interfaz mesa trilingüe (EN predeterminado / PT / ES), oscura premium, naranja quemado

## Demo determinista (sin conexión, datos ficticios, fecha de referencia 2026-12-17)

```bash
./bin/ara1314 demo
```

```text
ARA 1314 — Museum Atelier (demo, 2026-12-17)
audience teens · 90 minutes · group 24 · facilitators 2
- mosaic-tile        score  87 difficulty 2 missing [none] steps observe 14m > design 18m > make 45m > present 13m
- miniature-gallery  score  84 difficulty 3 missing [none] steps observe 14m > design 22m > build 40m > curate 14m
- object-detectives  score  76 difficulty 1 missing [pencil] steps observe 27m > sketch 27m > hypothesize 22m > present 14m
- textile-banner     score  73 difficulty 2 missing [none] steps observe 14m > design 18m > make 45m > present 13m
- sound-map          score  72 difficulty 1 missing [pencil] steps listen 31m > map 36m > present 23m
- shadow-theatre     score  66 difficulty 2 missing [lamp] steps story 18m > design 18m > build 31m > perform 23m
best mosaic-tile · ready 3/6
```

## Interfaz

![print](assets/print.png)

## Gráfico generado por el propio código

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

```bash
./bin/ara1314 demo
./bin/ara1314 plan exemplo/projeto.json
./bin/ara1314 grafico assets/grafico.svg
./bin/ara1314 serve
./bin/ara1314 --version
```

Luego abre http://127.0.0.1:13140 — solo local, sin red externa, sin telemetría, cero dependencias (solo biblioteca estándar).

## API local

- `GET /api/health` → `{"ok":true,"agente":"ara1314","porta":13140}`
- `GET /api/demo` → el plan de la demo determinista en JSON
- `POST /api/plan` → planifica desde tu briefing `{audience, minutes, group_size, materials, themes}`

## Pruebas

```bash
python3 -m unittest discover -s tests -v
make check
```

Puntuación, escala de tiempo, validación, API HTTP y los tres diccionarios i18n (mismas claves) y los tres README enlazados.

## Privacidad

Todo se ejecuta en tu máquina. Ningún dato sale de ella; sin cuentas, rastreadores ni llamadas externas. Tus archivos solo se leen cuando los pasas por la línea de comandos o los pegas en la página.

## Límites honestos

Apoyo local de planificación con modelos genéricos: adapta las actividades a la colección, el espacio, las normas de seguridad y la accesibilidad de tu museo, supervisando herramientas y materiales según la edad. No sustituye a educadores ni equipos de mediación.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
