<p align="center"><img src="assets/demo.gif" alt="Demo de ARA 1218" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="Logo de ARA 1218" width="120"></p>

# ARA 1218 — Asistente de Logística

**Etiquetas doradas de automatización para tus tareas repetitivas de logística — solo en tu máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1218/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1218 automatiza la *planificación* de tareas repetitivas de logística: para cada tarea aportas cuántos minutos toma una ejecución (`minutesPerRun`), cuántas veces se ejecuta por semana (`runsPerWeek`), cuánto de ella es automatizable (`automatablePct`) y su tasa de error (`errorRatePct`). Calcula horas actuales y ahorrables por semana y por mes, una puntuación de prioridad de automatización de 0–100 (hasta 50 por el tiempo ahorrable, con tope de 10 h/semana, hasta 30 por la parte automatizable, hasta 20 por la tasa de error), un ranking de prioridad, errores evitables por semana y una lista de pasos sugerida para las mayores prioridades.

- Panel oscuro premium con etiquetas doradas punteadas de automatización (orificio, código de barras), tarjetas de cristal, píldoras y números grandes
- Haz clic en una etiqueta para ver su lista de pasos sugerida
- Gráfico de horas ahorrables generado por el propio código
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada
- CLI + API JSON local, demo determinista sin conexión

## Interfaz

![ARA 1218](assets/print.png)

## Gráfico generado por el propio código

![gráfico](assets/grafico.svg)

## Cómo ejecutar

Sin dependencias externas. Python 3, solo biblioteca estándar.

```bash
./bin/ara1218 demo
./bin/ara1218 demo --lang es   # en | pt | es
./bin/ara1218 plan exemplo/tarefas.json
./bin/ara1218 grafico assets/grafico.svg
./bin/ara1218 serve   # http://127.0.0.1:12180
make check
```

## Demo determinista

Datos ficticios fijos, fecha de referencia 2026-12-17, totalmente sin conexión:

```text
ARA 1218 — Asistente de Logística (demo, 2026-12-17)
#1 Shipping label printing        ahorrable  10.8 h/semana ·   46.8 h/mes · puntuación 77.8
#2 Freight invoice checking       ahorrable   6.0 h/semana ·   26.0 h/mes · puntuación 54.5
#3 Delivery status emails         ahorrable   5.1 h/semana ·   22.1 h/mes · puntuación 52.2
#4 Route spreadsheet updates      ahorrable  4.38 h/semana ·  18.96 h/mes · puntuación 44.5
#5 Returns sorting log            ahorrable   3.0 h/semana ·   13.0 h/mes · puntuación 34.0
#6 Inventory count sheets         ahorrable  2.06 h/semana ·   8.94 h/mes · puntuación 29.2
6 tareas · ahorrable 31.34 h/semana · 135.81 h/mes · cobertura 76.4%
Lista de pasos de la máxima prioridad: Shipping label printing
  1. Mapear entradas, salidas y responsables
  2. Escribir reglas de decisión y excepciones
  3. Prototipar con ejemplos reales
  4. Ejecutar manual y automatizado en paralelo
  5. Monitorear errores tras la puesta en marcha
  6. Documentar el flujo y formar al equipo
```

## Ejemplo de entrada

Consulta [`exemplo/tarefas.json`](exemplo/tarefas.json):

```json
{"tasks": [{"name": "Shipping label printing", "minutesPerRun": 6,
            "runsPerWeek": 120, "automatablePct": 90, "errorRatePct": 4}]}
```

## API local

| Método | Ruta | Descripción |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1218","porta":12180}` |
| GET | `/api/demo` | plan de la demo determinista |
| POST | `/api/plan` | plan a partir de `{"tasks":[...]}` |

## Pruebas

```bash
make test
make check   # build + pruebas + diff del gráfico byte a byte + demo + ejemplo
```

## Privacidad

Funciona solo en `127.0.0.1:12180`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Esto planifica y estima la automatización localmente a partir de los números que aportas. No ejecuta ninguna integración, no se conecta a transportistas ni sistemas de almacén, y **no** sustituye el análisis de procesos profesional: valida las estimaciones en tu operación real antes de invertir.

## Licencia

MIT © 2026 allyxzs. Consulta [LICENSE](LICENSE).
