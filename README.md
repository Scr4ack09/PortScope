# PortScope

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/TCP-22C55E?style=flat-square">
</p>

Escáner TCP sencillo escrito en Python. Comprueba puertos y guarda los que están abiertos.

## Uso

1. Reemplaza `IP_DEL_OBJETIVO` en `PortScope.py` por la dirección o el nombre del equipo que quieras escanear.

```python
TARGET = "IP_DEL_OBJETIVO"
```

2. Ejecuta el programa:

```bash
python PortScope.py
```

Los puertos abiertos se guardarán en `scan_results.txt`.

## Configuración

```python
START_PORT = 1
END_PORT = 1024
OUTPUT_FILE = "scan_results.txt"
TIMEOUT = 0.5
```

## Uso responsable

Utiliza este programa únicamente en tus propios equipos o en sistemas para los que tengas autorización.
