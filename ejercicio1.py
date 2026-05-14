import platform
from datetime import datetime

import psutil


SISTEMAS_OPERATIVOS = {
    "1": {
        "nombre": "Windows 11",
        "ram_gb": 4,
        "disco_gb": 64,
        "cpu_nucleos": 2,
        "cpu_ghz": 1.0,
        "descripcion_cpu": "CPU de 64 bits con 2 nucleos o mas a 1 GHz",
    },
    "2": {
        "nombre": "Windows 10",
        "ram_gb": 2,
        "disco_gb": 32,
        "cpu_nucleos": 1,
        "cpu_ghz": 1.0,
        "descripcion_cpu": "Procesador a 1 GHz o superior",
    },
    "3": {
        "nombre": "Ubuntu Desktop 24.04 LTS",
        "ram_gb": 4,
        "disco_gb": 25,
        "cpu_nucleos": 2,
        "cpu_ghz": 2.0,
        "descripcion_cpu": "Procesador de doble nucleo a 2 GHz o superior",
    },
    "4": {
        "nombre": "Debian 12",
        "ram_gb": 2,
        "disco_gb": 10,
        "cpu_nucleos": 1,
        "cpu_ghz": 1.0,
        "descripcion_cpu": "Procesador compatible de 1 GHz o superior",
    },
    "5": {
        "nombre": "Linux Mint 22",
        "ram_gb": 2,
        "disco_gb": 20,
        "cpu_nucleos": 1,
        "cpu_ghz": 1.0,
        "descripcion_cpu": "Procesador moderno compatible x86_64",
    },
}


def bytes_a_gb(cantidad_bytes):
    return round(cantidad_bytes / (1024 ** 3), 2)


def obtener_frecuencia_cpu_ghz():
    frecuencia = psutil.cpu_freq()

    if frecuencia is None:
        return 0

    return round(frecuencia.max / 1000, 2)


def analizar_equipo():
    memoria = psutil.virtual_memory()
    disco = psutil.disk_usage("/")

    return {
        "sistema_actual": platform.system(),
        "version_actual": platform.version(),
        "arquitectura": platform.machine(),
        "ram_gb": bytes_a_gb(memoria.total),
        "ram_disponible_gb": bytes_a_gb(memoria.available),
        "disco_total_gb": bytes_a_gb(disco.total),
        "disco_libre_gb": bytes_a_gb(disco.free),
        "cpu_nucleos": psutil.cpu_count(logical=False) or psutil.cpu_count(logical=True),
        "cpu_hilos": psutil.cpu_count(logical=True),
        "cpu_ghz": obtener_frecuencia_cpu_ghz(),
    }


def mostrar_menu():
    print("\n=== Planificador de instalacion de sistemas operativos ===\n")
    print("Selecciona el sistema operativo que quieres instalar:\n")

    for clave, datos in SISTEMAS_OPERATIVOS.items():
        print(f"{clave}. {datos['nombre']}")


def seleccionar_sistema_operativo():
    while True:
        mostrar_menu()
        opcion = input("\nIntroduce una opcion: ").strip()

        if opcion in SISTEMAS_OPERATIVOS:
            return SISTEMAS_OPERATIVOS[opcion]

        print("\nOpcion no valida. Intentalo de nuevo.")


def comparar_requisitos(equipo, sistema_operativo):
    resultados = {
        "RAM minima": {
            "disponible": equipo["ram_gb"],
            "requerido": sistema_operativo["ram_gb"],
            "unidad": "GB",
            "cumple": equipo["ram_gb"] >= sistema_operativo["ram_gb"],
        },
        "Espacio libre en disco": {
            "disponible": equipo["disco_libre_gb"],
            "requerido": sistema_operativo["disco_gb"],
            "unidad": "GB",
            "cumple": equipo["disco_libre_gb"] >= sistema_operativo["disco_gb"],
        },
        "Nucleos de CPU": {
            "disponible": equipo["cpu_nucleos"],
            "requerido": sistema_operativo["cpu_nucleos"],
            "unidad": "",
            "cumple": equipo["cpu_nucleos"] >= sistema_operativo["cpu_nucleos"],
        },
        "Frecuencia CPU": {
            "disponible": equipo["cpu_ghz"],
            "requerido": sistema_operativo["cpu_ghz"],
            "unidad": "GHz",
            "cumple": equipo["cpu_ghz"] == 0
            or equipo["cpu_ghz"] >= sistema_operativo["cpu_ghz"],
        },
    }

    return resultados


def formatear_estado(cumple):
    if cumple:
        return "CUMPLE"

    return "NO CUMPLE"


def generar_informe(equipo, sistema_operativo, resultados):
    instalacion_viable = all(resultado["cumple"] for resultado in resultados.values())
    fecha = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    lineas = [
        "============================================================",
        " INFORME DE VIABILIDAD DE INSTALACION",
        "============================================================",
        f"Fecha del analisis: {fecha}",
        f"Sistema operativo elegido: {sistema_operativo['nombre']}",
        "",
        "1. Recursos disponibles del equipo",
        "------------------------------------------------------------",
        f"Sistema actual: {equipo['sistema_actual']} {equipo['version_actual']}",
        f"Arquitectura: {equipo['arquitectura']}",
        f"Memoria RAM total: {equipo['ram_gb']} GB",
        f"Memoria RAM disponible: {equipo['ram_disponible_gb']} GB",
        f"Disco total: {equipo['disco_total_gb']} GB",
        f"Espacio libre en disco: {equipo['disco_libre_gb']} GB",
        f"Nucleos fisicos de CPU: {equipo['cpu_nucleos']}",
        f"Hilos de CPU: {equipo['cpu_hilos']}",
        f"Frecuencia maxima CPU detectada: {equipo['cpu_ghz']} GHz",
        "",
        "2. Requisitos minimos del sistema operativo",
        "------------------------------------------------------------",
        f"RAM minima: {sistema_operativo['ram_gb']} GB",
        f"Espacio minimo en disco: {sistema_operativo['disco_gb']} GB",
        f"CPU: {sistema_operativo['descripcion_cpu']}",
        "",
        "3. Comparacion de requisitos",
        "------------------------------------------------------------",
    ]

    for requisito, datos in resultados.items():
        unidad = f" {datos['unidad']}" if datos["unidad"] else ""
        lineas.append(
            f"{requisito}: disponible {datos['disponible']}{unidad} | "
            f"requerido {datos['requerido']}{unidad} | "
            f"{formatear_estado(datos['cumple'])}"
        )

    lineas.extend(
        [
            "",
            "4. Conclusion",
            "------------------------------------------------------------",
        ]
    )

    if instalacion_viable:
        lineas.append(
            "La instalacion o migracion es VIABLE. El equipo cumple los requisitos minimos."
        )
    else:
        lineas.append(
            "La instalacion o migracion NO es viable. El equipo no cumple todos los requisitos minimos."
        )

    return "\n".join(lineas)


def guardar_informe(informe):
    nombre_archivo = "informe_instalacion.txt"

    with open(nombre_archivo, "w", encoding="utf-8") as archivo:
        archivo.write(informe)

    print(f"\nInforme guardado correctamente en: {nombre_archivo}")


def main():
    sistema_operativo = seleccionar_sistema_operativo()
    equipo = analizar_equipo()
    resultados = comparar_requisitos(equipo, sistema_operativo)
    informe = generar_informe(equipo, sistema_operativo, resultados)

    print("\n" + informe)
    guardar_informe(informe)


if __name__ == "__main__":
    main()
