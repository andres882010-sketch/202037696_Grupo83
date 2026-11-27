# 202037696_Grupo83

Sistema integrado de supervision de planta industrial.
Curso Lenguajes Interpretados (UNAD, cod. 202037696) - Tarea 5.

## Estructura

| Archivo | Origen | Funcion |
|---|---|---|
| `src/control_baterias.py` | Tarea 2 | Logica de proteccion del banco de baterias |
| `src/registros_sdm630.py` | Tarea 3 | Diccionario anidado y consulta segura del SDM630 |
| `src/servos.py` | Tarea 4 | Conversion optimizada de angulos de servomotores |
| `src/medir_tiempos.py` | Tarea 4 | Medicion original vs. optimizada |
| `src/main.py` | Tarea 5 | Menu que une los tres modulos |

## Uso

    python src/main.py

## Normas de estilo (PEP 8)

- 4 espacios de indentacion
- Variables y funciones en `snake_case`, constantes en `MAYUSCULAS`
- Lineas de maximo 79 caracteres
- Docstring en cada modulo y funcion

## Flujo de trabajo con Git

    git clone <url-del-repo>
    git checkout -b aporte-<nombre>
    git add .
    git commit -m "Agrega modulo de <tarea>"
    git push origin aporte-<nombre>
