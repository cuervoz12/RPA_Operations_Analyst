from pathlib import Path
import re
import csv
from datetime import datetime, timezone, timedelta
from collections import defaultdict

ruta = Path (__file__).resolve().parent / "anexos" / "anexo_a.txt"

# leer archivos
with ruta.open("r", encoding="utf-8-sig") as archivo:
    lineas = archivo.readlines()

#contar los niveles de log
def contar_niveles(lineas):
    niveles = {"DEBUG": 0, "INFO": 0, "WARN": 0, "ERROR": 0, "FATAL": 0}
    patron = r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} UTC\s+(DEBUG|INFO|WARN|ERROR|FATAL)\b"

    for linea in lineas:
        coincidencia = re.match(patron, linea.strip())
        if coincidencia:
            nivel = coincidencia.group(1)
            niveles[nivel] += 1

    return niveles

# Encontrar el primer ERROR y convertir su hora
def primer_error(lineas):
    patron = r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) UTC\s+ERROR\b"

    for linea in lineas:

        coincidencia = re.match(patron, linea)
        if coincidencia:
            fecha = coincidencia.group(1)
            hora_utc = datetime.strptime(fecha, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
            zona_colombia = timezone(timedelta(hours=-5))
            hora_colombia = hora_utc.astimezone(zona_colombia)

            return hora_utc, hora_colombia

    return None

# Dectectar y enmascarar info del paciente
def enmascarar_pacientes(lineas):
    resultado = []
    patron = r"\b(paciente_id|nombre|dx)\s*="
    encabezado = r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} UTC\s+\w+"

    for linea in lineas:

        if re.search(patron, linea, re.IGNORECASE):
            coincidencia = re.match(encabezado, linea)
            prefijo = coincidencia.group() if coincidencia else ""
            linea_segura = (f"{prefijo} " "paciente_id=*** nombre=*** dx=***")

            resultado.append(linea_segura)

    return resultado

#leer anexo b
def leer_anexo_b():
    ruta_b = Path(__file__).resolve().parent / "anexos" / "anexo_b.txt"

    with ruta_b.open("r", encoding="utf-8-sig") as archivo:
        lineas = [ linea.strip() for linea in archivo if linea.strip() and not linea.startswith("#")]

    return list(csv.DictReader(lineas))

# detectar aumentos superiores al 50%
def analizar_duraciones (filas):
    bots = defaultdict(list)
    resultado = []

    # agrupar registro por bot
    for fila in filas:
        bots[fila["bot"]].append(fila)

    for bot, registros in bots.items():

        #orden cronologicamente
        registros.sort(key=lambda fila: fila["fecha"])
        if len(registros) < 4:
            continue

        primeros_tres = registros[:3]
        ultimo_dia = registros[-1]

        #evitar comparar dias sin ejecucion esperada
        if any(int(f["ejecuciones_esperadas"]) == 0 for f in primeros_tres + [ultimo_dia]):
            continue
        promedio = sum(float(fila["duracion_promedio_min"]) for fila in primeros_tres) / 3
        duracion_final = float(ultimo_dia["duracion_promedio_min"])

        #evitar division por cero
        if promedio == 0:
            continue
        aumento = (duracion_final - promedio) / promedio * 100
        if aumento > 50:
            resultado.append({"bot": bot, "promedio_inicial": promedio, "duracion_final": duracion_final, "aumento": aumento})

    return resultado

# detectar dias con tasa de existo inferior al 100%
def analizar_ejecuciones (filas):
    resultado = []

    for fila in filas:
        esperados = int(fila["ejecuciones_esperadas"])
        tasa_exito = float(fila["tasa_exito"].replace("%", ""))

        if esperados > 0 and tasa_exito < 100:
            resultado.append({"bot": fila["bot"], "fecha": fila["fecha"], "tasa_exito": tasa_exito, "errores": int(fila["ejecuciones_error"])})

    return resultado

# leer anexo C
def leer_anexo_c():
    ruta_c = Path(__file__).resolve().parent / "anexos" / "anexo_c.txt"

    with ruta_c.open("r", encoding="utf-8-sig") as archivo:
        return archivo.readlines()

#analizar las colas 
def analizar_colas(lineas):
    colas_bloqueadas = []
    colas_dlq = []

    for linea in lineas:

        #finalizar al terminar la tabla de colas
        if linea.strip().startswith("== PARTE 2"):
            break
        campos = linea.split()

        #ignorar encabezado y lineas vacias
        if len(campos) < 4 or not campos[0].startswith("q."):
            continue

        nombre = campos[0]
        mensajes_listos = int(campos[1])
        sin_confirmar = int(campos[2])
        consumidores = int(campos[3])

        #Identificar colas bloqueadas dead-letter
        if nombre.endswith(".dlq"):
            total_mensajes = mensajes_listos + sin_confirmar

            if total_mensajes > 100:
                colas_dlq.append({"cola": nombre, "mensajes": total_mensajes})

        #identificar las colas de trabajo bloqueadas
        elif mensajes_listos > 0 and consumidores == 0:
            colas_bloqueadas.append({"cola": nombre, "mensajes": mensajes_listos, "consumidores": consumidores})

    return colas_bloqueadas, colas_dlq

#parte 5 alerta preventia de memoria
def analizar_memoria(lineas):
    alertas = []

    patron = r"Uso de memoria[^:]*:\s*(\d+(?:\.\d+)?)%"

    for linea in lineas:
        coincidencia = re.search(patron, linea)
        if coincidencia:
            memoria = float(coincidencia.group(1))
            if memoria >= 95:
                estado = "CRITICO"
            elif memoria >= 90:
                estado = "ADVERTENCIA"
            else:
                continue
            alertas.append({"fecha_hora": linea.strip()[:19], "memoria": memoria, "estado": estado})
            
    return alertas

print("=== ANALISIS DEL ANEXO A ===")
print("\nCantidad de logs por nivel:")

for nivel, cantidad in contar_niveles(lineas).items():
    print(f"{nivel}: {cantidad}")

print("\nPrimer ERROR:")
error = primer_error(lineas)

if error:
    print(f"Hora UTC: {error[0]}")
    print(f"Hora Colombia: {error[1]}")
else:
    print("No se encontraron errores")

print("\nLineas de pacientes enmascaradas:")

for linea in enmascarar_pacientes(lineas):
    print(linea)

print("\n=== ANALISIS DEL ANEXO B ===")

filas = leer_anexo_b()
print("\nBots con aumento de duración superior al 50%:")

for bot in analizar_duraciones(filas):
    print( f"{bot['bot']} | "  f"Promedio inicial: {bot['promedio_inicial']:.2f} min | " f"Último día: {bot['duracion_final']:.2f} min | " f"Aumento: {bot['aumento']:.2f}%")

print("\nDías con tasa de éxito inferior al 100%:")

for fila in analizar_ejecuciones(filas):
    print( f"{fila['fecha']} | " f"{fila['bot']} | " f"Éxito: {fila['tasa_exito']:.0f}% | " f"Errores: {fila['errores']}")

print("\n=== ANALISIS DEL ANEXO C ===")

lineas_c = leer_anexo_c()

bloqueadas, dlq = analizar_colas(lineas_c)

print("\nColas de trabajo con mensajes y sin consumidores:")

for cola in bloqueadas:
    print( f"{cola['cola']} | " f"Mensajes: {cola['mensajes']} | " f"Consumidores: {cola['consumidores']}")

print("\nColas Dead-Letter con más de 100 mensajes:")

for cola in dlq:
    print( f"{cola['cola']} | " f"Mensajes: {cola['mensajes']}")

print("\n=== MEJORA: ALERTAS PREVENTIVAS DE MEMORIA ===")

alertas = analizar_memoria(lineas)

for alerta in alertas:
    print(
        f"{alerta['fecha_hora']} UTC | "
        f"Memoria: {alerta['memoria']:g}% | "
        f"Estado: {alerta['estado']}"
    )

if not alertas:
    print("No se encontraron alertas de memoria.")

print("\n=== FIN DEL PROCESO DE EJECUCION  ===")
print()
