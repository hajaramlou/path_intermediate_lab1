# Evidencias de mi práctica

## Identificación

- **Nombre:** Hajar Amlou Knidel
- **Fecha:** 30/11/2026
- **Versión de Python:** 3.12.10
- **Entorno:** Windows PowerShell

## Comprobaciones realizadas

Durante la práctica preparé el entorno, completé los métodos pendientes y ejecuté las pruebas para comprobar el funcionamiento de la aplicación.

| Comprobación | Resultado obtenido | Evidencia |
|---|---|---|
| Pruebas en la copia del fork | 20 pruebas superadas en 0,08 segundos. | `tests/test_lab.py` y `tests/test_limites_adicionales.py`. |
| Ejecución del CLI en la carpeta original | El programa procesó 3 incidencias sintéticas. | `output/predictions.json`, generado en esa carpeta. |
| Revisión del JSON generado | Observé tres predicciones con identificador, categoría, confianza, prioridad y explicación. | `output/predictions.json`, generado en la carpeta original. |

Para probar la copia del fork, reutilicé el entorno virtual de la carpeta original e indiqué la carpeta `src` del fork en `PYTHONPATH`:

```powershell
$env:PYTHONPATH = Join-Path (Get-Location).Path "src"
..\path_intermediate_lab1-main\.venv\Scripts\python.exe -m pytest -q
```

También comprobé la ruta del paquete importado y confirmé que correspondía a `path_intermediate_lab1-fork`.

La primera ejecución de las pruebas terminó con 11 fallos y 1 prueba superada. Los fallos se debían a métodos que todavía estaban pendientes de implementar. Después de completar el código y añadir pruebas, la última ejecución terminó con 20 pruebas superadas.

## Casos comprobados

### Caso positivo

La incidencia **FRC-102** corresponde a una transferencia urgente de 12.500 EUR. El programa obtuvo:

- **Categoría:** `transfer_risk`.
- **Confianza:** `0.9538`.
- **Prioridad:** `HIGH`.
- **Motivo de la prioridad:** la incidencia está marcada como urgente.

Este resultado se observó en el JSON generado durante la ejecución en la carpeta original.

### Casos negativos

- Una incidencia con importe `-1` se rechaza mediante `DomainValidationError`. Esto se comprueba en `test_incident_rejects_negative_amount`.
- Una fila del CSV con `urgent=yes` se rechaza mediante `ValueError`, porque solo se aceptan `true` y `false`. Esto se comprueba en `test_csv_repository_rejects_invalid_urgent`.
- También añadí pruebas para comprobar que se rechazan un identificador vacío y una descripción demasiado corta.

### Límites de prioridad

Añadí una prueba parametrizada para comprobar valores próximos a los límites de la política:

| Importe | Urgente | Prioridad comprobada |
|---:|:---:|:---:|
| 999,99 EUR | No | `LOW` |
| 1.000 EUR | No | `MEDIUM` |
| 9.999,99 EUR | No | `MEDIUM` |
| 10.000 EUR | No | `HIGH` |
| 20 EUR | Sí | `HIGH` |

Estos casos están en `test_limites_prioridad`, dentro de `tests/test_limites_adicionales.py`. En el mismo archivo comprobé que el texto `false` del CSV se convierte en el valor booleano `False`.

## Decisiones y limitaciones

**Validación en el dominio.** Las comprobaciones del identificador, la descripción y el importe se realizan al crear una incidencia. De esta manera se evita que una entrada inválida llegue al clasificador.

**Separación entre categoría y prioridad.** La categoría se obtiene del clasificador a partir de la descripción. La prioridad se calcula por separado mediante reglas de importe y urgencia. Esto permite entender por qué se ha asignado cada prioridad.

**Limitación.** El clasificador es didáctico y utiliza datos sintéticos. Su resultado sirve como propuesta para ordenar y revisar incidencias; no sustituye la revisión de una persona ni toma decisiones bancarias.

## Ayuda utilizada y comprensión

Utilicé ChatGPT como apoyo para preparar el entorno, completar y corregir el código, y añadir pruebas. Después comprobé los cambios ejecutando las pruebas y el programa en mi equipo.

El recorrido de una incidencia es el siguiente: primero se lee una fila del CSV y se convierten sus campos. Al crear el objeto `Incident`, se validan los datos. Después, el clasificador propone una categoría y una confianza a partir de la descripción. Por otro lado, la política calcula la prioridad según el importe y la urgencia. El servicio reúne estos datos en una predicción con una explicación y, finalmente, se escribe el resultado en un JSON para su revisión humana.

## Autoevaluación

He valorado cada subcriterio con todos sus puntos o con cero, según la evidencia disponible. Esta valoración es provisional y está pendiente de revisión por el profesor.

| Área y subcriterio | Puntos concedidos | Evidencia: archivo, prueba o ejecución | Mejora necesaria |
|---|---:|---|---|
| Dominio: ambas entidades son dataclasses congeladas | 4/4 | `src/frc_incidents/domain.py`: `@dataclass(frozen=True)` en `Incident` y `Prediction`. | — |
| Dominio: rechazo de ID vacío y descripción corta | 4/4 | `domain.py` y `test_incident_rechaza_datos_invalidos`. | — |
| Dominio: rechazo de importe negativo | 4/4 | `domain.py` y `test_incident_rejects_negative_amount`. | — |
| Dominio: confianza y prioridad válidas | 3/3 | `domain.py` y `test_prediction_rejects_invalid_confidence_and_priority`. | — |
| CSV: carga de tres incidencias tipadas | 5/5 | `IncidentCsvRepository.load`, `data/incidents.csv` y ejecución del CLI. | — |
| CSV: validación de urgencia y conversión de `false` | 5/5 | `_as_bool`, `test_csv_repository_rejects_invalid_urgent` y `test_csv_convierte_false_a_booleano`. | — |
| CSV: carga del entrenamiento y validaciones de dominio | 5/5 | `TrainingCsvRepository.load` e `IncidentCsvRepository.load` en `repositories.py`. | — |
| Clasificador: uso de `fit` y `predict` | 5/5 | Entrenamiento en `cli.py` y llamada a `predict` en `IncidentClassificationService.classify`. | — |
| Clasificador: categoría no vacía y confianza válida | 5/5 | `test_classifier_tokenizes_and_predicts` y JSON generado en la ejecución local. | — |
| Prioridad: urgencia o importe de al menos 10.000 EUR | 5/5 | `PriorityPolicy.calculate` y `test_limites_prioridad`. | — |
| Prioridad: niveles `MEDIUM` y `LOW` | 5/5 | `PriorityPolicy.calculate` y `test_limites_prioridad`. | — |
| Prioridad: límites y urgencia con importe bajo | 5/5 | `test_limites_prioridad` en `tests/test_limites_adicionales.py`. | — |
| Servicio: dependencias y delegación | 5/5 | `IncidentClassificationService.__init__` y `classify` en `service.py`. | — |
| Servicio: identificador, orden y cantidad | 5/5 | `classify_all` y las tres entradas observadas en el JSON. | — |
| Servicio: explicaciones coherentes | 5/5 | `classify` en `service.py` y explicaciones observadas en el JSON. | — |
| CLI: procesamiento de los tres registros | 5/5 | Ejecución del CLI y `test_cli_processes_all_incidents`. | — |
| Exportación: JSON UTF-8 y creación de carpeta | 5/5 | `JsonPredictionWriter.write`, prueba del escritor y JSON generado en la ejecución local. | — |
| Pruebas: suite proporcionada sin desactivar aserciones | 5/5 | Comparación de `tests/test_lab.py` con la versión recién clonada del fork, ignorando espacios finales y saltos de línea; ejecución de la suite: `20 passed`. | — |
| Pruebas: límites y rechazo de urgencia inválida | 5/5 | `test_limites_prioridad` y `test_csv_repository_rejects_invalid_urgent`. | — |
| Comprensión: categoría, prioridad e invariante | 4/4 | Apartados «Decisiones y limitaciones» y «Ayuda utilizada y comprensión». | — |
| Entrega: comandos, resultados reales y ayuda | 3/3 | Apartados «Comprobaciones realizadas» y «Ayuda utilizada y comprensión». | — |
| Entrega: datos sintéticos, limitación y decisión humana | 3/3 | Apartados «Decisiones y limitaciones» y «Ayuda utilizada y comprensión». | — |

**Puntuación bruta provisional:** 100/100.

**Controles críticos:** queda pendiente revisar los archivos que se van a entregar para comprobar que no contienen datos reales ni secretos. El CLI procesó los tres registros y generó el JSON en la ejecución local de la carpeta original.

**Nota de autoevaluación:** 100/100 provisional, sujeta a la comprobación de los controles críticos y a la revisión del profesor.

**Una evidencia lograda:** la ejecución de `pytest` en la copia del fork mostró `20 passed`; además, el CLI procesó tres incidencias en la carpeta original.

**Próxima acción:** ejecutar el CLI en la copia del fork, revisar los archivos de entrega y subir la solución mediante commit y push.
