# Ejercicio 1 - Planificador de instalacion de sistemas operativos

## Descripcion

Este programa analiza si un equipo cumple los requisitos minimos para instalar un segundo sistema operativo.

La herramienta permite seleccionar un sistema operativo, obtiene informacion real del equipo mediante `psutil` y compara los recursos disponibles con los requisitos minimos definidos en el programa.

## Sistemas operativos incluidos

- Windows 11
- Windows 10
- Ubuntu Desktop 24.04 LTS
- Debian 12
- Linux Mint 22

Los requisitos utilizados se basan en requisitos minimos habituales publicados por los fabricantes o por la documentacion oficial de cada distribucion.

## Requisitos analizados

- Memoria RAM minima.
- Espacio libre en disco.
- Numero de nucleos de CPU.
- Frecuencia aproximada de CPU.

## Librerias utilizadas

- `psutil`: permite consultar informacion del sistema, memoria, disco y CPU.
- `platform`: permite obtener informacion del sistema operativo actual.
- `datetime`: permite incluir fecha y hora en el informe.

## Instalacion

Antes de ejecutar el programa, instala la libreria necesaria:

```bash
pip install -r requirements.txt
```

Tambien puedes instalarla directamente:

```bash
pip install psutil
```

## Uso

Ejecuta el archivo principal:

```bash
python ejercicio1.py
```

Despues, selecciona el sistema operativo que quieres comprobar introduciendo el numero correspondiente.

## Resultado

El programa muestra por pantalla un informe con:

- Recursos disponibles del equipo.
- Requisitos minimos del sistema operativo elegido.
- Comparacion requisito por requisito.
- Conclusion final indicando si la instalacion es viable o no.

Ademas, genera un archivo llamado:

```text
informe_instalacion.txt
```

Este archivo contiene el informe final de viabilidad.
