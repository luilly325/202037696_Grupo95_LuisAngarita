# Sistema integrado de automatización industrial

## Información académica

- Universidad Nacional Abierta y a Distancia - UNAD.
- Programa: Ingeniería Electrónica.
- Curso: Lenguajes Interpretados.
- Código del curso: 202037696.
- Grupo: 95.
- Autor: Luis Antonio Angarita Aldana.
- Actividad: Tarea 5 - Proyecto en GitHub y Artículo de Sustentación Técnica.

## Descripción del proyecto

El proyecto integra tres módulos de simulación industrial desarrollados en Python durante las actividades anteriores del curso. Su propósito es consolidar los algoritmos en un sistema modular, documentado y normalizado bajo el estándar PEP 8.

## Módulos del sistema

| Módulo | Descripción |
|---|---|
| Tarea 2 | Control de caudal en destiladora de bioetanol. |
| Tarea 3 | Consulta segura de registros simulados del sensor BME680. |
| Tarea 4 | Monitoreo y optimización del procesamiento de presión hidráulica. |
| main.py | Menú principal de integración de los módulos. |

## Estructura del repositorio

- tarea_2/control.py
- tarea_3/diccionarios.py
- tarea_4/optimizacion.py
- main.py
- README.md
- .gitignore

## Requisitos

- Python 3.
- Git.
- Visual Studio Code (opcional).

El sistema utiliza bibliotecas estándar de Python y no requiere dependencias externas para su ejecución.

## Ejecución del programa

Ejecutar desde la carpeta principal del repositorio:

```bash
python main.py
```

## Auditoría PEP 8

Se utilizaron las herramientas pycodestyle y autopep8 para identificar y corregir los incumplimientos de estilo.

- Incumplimientos iniciales: 16.
- Incumplimientos finales detectados: 0.
- Longitud máxima de línea: 79 caracteres.

## Resultados de optimización

Resultados obtenidos en Google Colab durante la Tarea 4:

| Indicador | Resultado |
|---|---:|
| Tiempo original | 51,565 µs |
| Tiempo optimizado | 0,796 µs |
| Reducción del tiempo | 98,46 % |

La optimización eliminó las copias innecesarias del historial de presión, conservando la lógica de alertas.

## Alcance

El sistema corresponde a una simulación académica de escenarios industriales independientes, integrados mediante una interfaz común de software. No realiza control directo sobre equipos físicos.
