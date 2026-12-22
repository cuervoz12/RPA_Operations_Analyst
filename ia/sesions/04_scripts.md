# Sesión 04 - scripts

Herramienta: ChatGPT
Modalidad: Chat

## Usuario

Mira ahora tengo que hacer codigo ahora acuta tambien como desarollador de software y ayudame a realziar este codigo PARTE 4 · CÓDIGO Y PRUEBAS (1 hora)

Escribe un script que lea los anexos A, B y C y te entregue un resumen útil para el turno. De preferencia en Python; puedes usar otro lenguaje si lo dices en el README. Usa solo la biblioteca estándar, sin instalar paquetes.

El script debe hacer cinco cosas:
1. Del Anexo A: contar las líneas por nivel (DEBUG, INFO, WARN, ERROR, FATAL) y mostrar el primer ERROR con su hora en UTC y en hora de Colombia.
2. Del Anexo A: encontrar las líneas que traen datos de pacientes y mostrarlas enmascaradas. En la salida no puede aparecer ningún nombre, documento ni diagnóstico completo.
3. Del Anexo B: listar los bots cuya duración promedio del último día sube más de 50% frente al promedio de sus primeros tres días.
4. Del Anexo B: listar los días con tasa de éxito por debajo de 100%, sin contar los días en que no se esperaba ninguna ejecución.
5. Del Anexo C: listar las colas de trabajo con mensajes esperando y ningún consumidor, y las colas dead-letter con más de 100 mensajes.

Incluye pruebas automáticas: al menos tres, y una de ellas tiene que comprobar que el enmascaramiento no deja pasar ningún nombre, documento ni diagnóstico.

Entrega el script, las pruebas, SALIDA.txt con lo que imprimió al correrlo y un README.md de máximo 10 líneas con los comandos para correr el script y las pruebas, y dónde espera los anexos.

No buscamos código bonito. Buscamos que funcione, que lo entiendas y que puedas cambiarlo en vivo en la entrevista.

## ChatGPT

Vamos a desarrollar la parte 4 como si estuviéramos construyendo una pequeña herramienta de soporte para un equipo RPA.

Mi propuesta es hacerla en Python, sin instalar ninguna librería. Usaremos únicamente re, csv, datetime, pathlib y unittest, que vienen con Python.

Hay una decisión importante de seguridad: el script no va a imprimir los datos originales de pacientes y luego intentar ocultarlos. Va a detectar esas líneas y sustituir los campos sensibles antes de mostrarlas. Así reducimos el riesgo de que un nombre, documento o diagnóstico termine en SALIDA.txt.
1. Estructura del proyecto
Vamos a agregar estos archivos a tu repositorio:
prueba-rpa/
│
├── anexos/                 # No se sube a GitHub
│   ├── anexo_a.log
│   ├── anexo_b.csv
│   └── anexo_c.txt
│
├── tests/
│   └── test_resumen.py
│
├── resumen_turno.py
├── SALIDA.txt
├── README.md
├── DIAGNOSTICO.md
├── TRIAGE.md
└── .gitignore
El programa leerá los anexos desde anexos/, generará el resumen por consola y tú guardarás esa salida en SALIDA.txt.

It seems like I can’t do more advanced data analysis right now. Please try again later.

No pude volver a ejecutar la herramienta para terminar la corrección y verificar el paquete. No quiero entregarte un código diciendo que pasó las pruebas cuando todavía hay una prueba fallando.

Hasta ahora:
- El script está creado.
- Hay cinco pruebas automáticas.
- Cuatro pruebas pasan.
- Una prueba de enmascaramiento necesita corregirse.
- SALIDA.txt todavía debe generarse con los anexos originales completos.
Cuando me lo vuelvas a pedir, retomamos desde esa corrección y verificamos las cinco pruebas antes de incorporarlo a tu repositorio.

Listo en la carpeta anexos va a tener 3 txt donde va a leer los datos y vamos a relizar lo que pide la prueba
Se cambió a 6.2 Sol Media para una tarea más complejaConfiguración
Los modelos avanzados ayudan a ChatGPT a hacer más para ti, pero podrías alcanzar tus límites de uso antes.
Listo. Desarrollé el código completo de la Parte 4, adaptado para leer los tres anexos en formato .txt, utilizando únicamente la biblioteca estándar de Python.
1. Descarga el código
parte4_rpa_txt.zip
Script, pruebas automáticas, README, salida y .gitignore.
5 de 5 pruebas aprobadas
Sin dependencias externas
2. Organiza tu repositorio
Descomprime el ZIP e incorpora los archivos dentro de tu proyecto:
prueba-rpa/
├── anexos/
│   ├── anexo_a.txt
│   ├── anexo_b.txt
│   └── anexo_c.txt
├── tests/
│   └── test_resumen.py
├── resumen_turno.py
├── SALIDA.txt
├── README.md
├── .gitignore
├── DIAGNOSTICO.md
├── TRIAGE.md
└── CLIENTE.md
Los anexos debes agregarlos tú localmente. No están incluidos en el ZIP.
3. Entiende cómo funciona el código
Dividí el programa en funciones para que puedas entenderlas y modificarlas durante la entrevista.
Función	Responsabilidad
analizar_logs()	Cuenta los niveles y encuentra el primer ERROR.
enmascarar_paciente()	Oculta los datos sensibles.
leer_ejecuciones()	Lee el Anexo B mediante csv.DictReader.
analizar_duraciones()	Detecta aumentos superiores al 50%.
analizar_ejecuciones()	Identifica días con ejecuciones fallidas.
analizar_colas()	Detecta colas bloqueadas y DLQ.
generar_resumen()	Construye el informe final.
main()	Lee los tres archivos y ejecuta el programa.
El programa funciona de la siguiente manera:
#chatgpt-mermaid-_r_2qd_{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;fill:rgb(237, 237, 237);}@keyframes edge-animation-frame{from{stroke-dashoffset:0;}}@keyframes dash{to{stroke-dashoffset:0;}}#chatgpt-mermaid-_r_2qd_ .edge-animation-slow{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 50s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_2qd_ .edge-animation-fast{stroke-dasharray:9,5!important;stroke-dashoffset:900;animation:dash 20s linear infinite;stroke-linecap:round;}#chatgpt-mermaid-_r_2qd_ .error-icon{fill:rgb(48, 48, 48);}#chatgpt-mermaid-_r_2qd_ .error-text{fill:rgb(237, 237, 237);stroke:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2qd_ .edge-thickness-normal{stroke-width:1px;}#chatgpt-mermaid-_r_2qd_ .edge-thickness-thick{stroke-width:3.5px;}#chatgpt-mermaid-_r_2qd_ .edge-pattern-solid{stroke-dasharray:0;}#chatgpt-mermaid-_r_2qd_ .edge-thickness-invisible{stroke-width:0;fill:none;}#chatgpt-mermaid-_r_2qd_ .edge-pattern-dashed{stroke-dasharray:3;}#chatgpt-mermaid-_r_2qd_ .edge-pattern-dotted{stroke-dasharray:2;}#chatgpt-mermaid-_r_2qd_ .marker{fill:rgb(175, 175, 175);stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2qd_ .marker.cross{stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2qd_ svg{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:16px;}#chatgpt-mermaid-_r_2qd_ p{margin:0;}#chatgpt-mermaid-_r_2qd_ .label{font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2qd_ .cluster-label text{fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2qd_ .cluster-label span{color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2qd_ .cluster-label span p{background-color:transparent;}#chatgpt-mermaid-_r_2qd_ .label text,#chatgpt-mermaid-_r_2qd_ span{fill:rgb(237, 237, 237);color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2qd_ .node rect,#chatgpt-mermaid-_r_2qd_ .node circle,#chatgpt-mermaid-_r_2qd_ .node ellipse,#chatgpt-mermaid-_r_2qd_ .node polygon,#chatgpt-mermaid-_r_2qd_ .node path{fill:rgb(9, 23, 44);stroke:rgb(31, 78, 148);stroke-width:1px;}#chatgpt-mermaid-_r_2qd_ .rough-node .label text,#chatgpt-mermaid-_r_2qd_ .node .label text,#chatgpt-mermaid-_r_2qd_ .image-shape .label,#chatgpt-mermaid-_r_2qd_ .icon-shape .label{text-anchor:middle;}#chatgpt-mermaid-_r_2qd_ .node .katex path{fill:#000;stroke:#000;stroke-width:1px;}#chatgpt-mermaid-_r_2qd_ .rough-node .label,#chatgpt-mermaid-_r_2qd_ .node .label,#chatgpt-mermaid-_r_2qd_ .image-shape .label,#chatgpt-mermaid-_r_2qd_ .icon-shape .label{text-align:center;}#chatgpt-mermaid-_r_2qd_ .node.clickable{cursor:pointer;}#chatgpt-mermaid-_r_2qd_ .root .anchor path{fill:rgb(175, 175, 175)!important;stroke-width:0;stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2qd_ .arrowheadPath{fill:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2qd_ .edgePath .path{stroke:rgb(175, 175, 175);stroke-width:1px;}#chatgpt-mermaid-_r_2qd_ .flowchart-link{stroke:rgb(175, 175, 175);fill:none;}#chatgpt-mermaid-_r_2qd_ .edgeLabel{background-color:rgb(0, 0, 0);text-align:center;}#chatgpt-mermaid-_r_2qd_ .edgeLabel p{background-color:rgb(0, 0, 0);}#chatgpt-mermaid-_r_2qd_ .edgeLabel rect{opacity:0.5;background-color:rgb(0, 0, 0);fill:rgb(0, 0, 0);}#chatgpt-mermaid-_r_2qd_ .labelBkg{background-color:rgba(0, 0, 0, 0.5);}#chatgpt-mermaid-_r_2qd_ .cluster rect{fill:rgb(48, 48, 48);stroke:rgba(255, 255, 255, 0.15);stroke-width:1px;}#chatgpt-mermaid-_r_2qd_ .cluster text{fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2qd_ .cluster span{color:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2qd_ div.mermaidTooltip{position:absolute;text-align:center;max-width:200px;padding:2px;font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";font-size:12px;background:rgb(48, 48, 48);border:1px solid rgba(255, 255, 255, 0.15);border-radius:2px;pointer-events:none;z-index:100;}#chatgpt-mermaid-_r_2qd_ .flowchartTitleText{text-anchor:middle;font-size:18px;fill:rgb(237, 237, 237);}#chatgpt-mermaid-_r_2qd_ rect.text{fill:none;stroke-width:0;}#chatgpt-mermaid-_r_2qd_ .icon-shape,#chatgpt-mermaid-_r_2qd_ .image-shape{background-color:rgb(0, 0, 0);text-align:center;}#chatgpt-mermaid-_r_2qd_ .icon-shape p,#chatgpt-mermaid-_r_2qd_ .image-shape p{background-color:rgb(0, 0, 0);padding:2px;}#chatgpt-mermaid-_r_2qd_ .icon-shape .label rect,#chatgpt-mermaid-_r_2qd_ .image-shape .label rect{opacity:0.5;background-color:rgb(0, 0, 0);fill:rgb(0, 0, 0);}#chatgpt-mermaid-_r_2qd_ .label-icon{display:inline-block;height:1em;overflow:visible;vertical-align:-0.125em;}#chatgpt-mermaid-_r_2qd_ .node .label-icon path{fill:currentColor;stroke:revert;stroke-width:revert;}#chatgpt-mermaid-_r_2qd_ .node .neo-node{stroke:rgb(31, 78, 148);}#chatgpt-mermaid-_r_2qd_ [data-look="neo"].node rect,#chatgpt-mermaid-_r_2qd_ [data-look="neo"].cluster rect,#chatgpt-mermaid-_r_2qd_ [data-look="neo"].node polygon{stroke:url(#chatgpt-mermaid-_r_2qd_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2qd_ [data-look="neo"].swimlane.cluster rect{filter:none;}#chatgpt-mermaid-_r_2qd_ [data-look="neo"].node path{stroke:url(#chatgpt-mermaid-_r_2qd_-gradient);stroke-width:1px;}#chatgpt-mermaid-_r_2qd_ [data-look="neo"].node .outer-path{filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2qd_ [data-look="neo"].node .neo-line path{stroke:rgb(31, 78, 148);filter:none;}#chatgpt-mermaid-_r_2qd_ [data-look="neo"].node circle{stroke:url(#chatgpt-mermaid-_r_2qd_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2qd_ [data-look="neo"].node circle .state-start{fill:#000000;}#chatgpt-mermaid-_r_2qd_ [data-look="neo"].icon-shape .icon{fill:url(#chatgpt-mermaid-_r_2qd_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2qd_ [data-look="neo"].icon-shape .icon-neo path{stroke:url(#chatgpt-mermaid-_r_2qd_-gradient);filter:drop-shadow( 1px 2px 2px rgba(185,185,185,1));}#chatgpt-mermaid-_r_2qd_ .node text{font-size:14px;font-weight:600;letter-spacing:normal;fill:rgb(153, 206, 255);}#chatgpt-mermaid-_r_2qd_ .edgeLabels text{font-size:13px;font-weight:600;letter-spacing:-0.08px;fill:rgb(153, 206, 255);}#chatgpt-mermaid-_r_2qd_ .node tspan[font-weight="normal"],#chatgpt-mermaid-_r_2qd_ .edgeLabels tspan[font-weight="normal"]{font-weight:600;}#chatgpt-mermaid-_r_2qd_ .edgeLabel .label rect{opacity:1;rx:13px;ry:13px;fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-width:1px;}#chatgpt-mermaid-_r_2qd_ .node rect,#chatgpt-mermaid-_r_2qd_ .node circle,#chatgpt-mermaid-_r_2qd_ .node ellipse,#chatgpt-mermaid-_r_2qd_ .node polygon,#chatgpt-mermaid-_r_2qd_ .node path{fill:rgb(0, 40, 77);stroke:rgba(255, 255, 255, 0.1);stroke-width:1px;}#chatgpt-mermaid-_r_2qd_ .node rect{rx:16px;ry:16px;}#chatgpt-mermaid-_r_2qd_ .mermaid-decision .label-container{fill:rgb(0, 14, 26);stroke:rgb(26, 62, 95);stroke-dasharray:2,2;}#chatgpt-mermaid-_r_2qd_ .edgePaths .flowchart-link{stroke:rgb(175, 175, 175);stroke-width:1px;stroke-linecap:round;stroke-linejoin:round;}#chatgpt-mermaid-_r_2qd_ .marker{fill:rgb(175, 175, 175);stroke:rgb(175, 175, 175);}#chatgpt-mermaid-_r_2qd_ :root{--mermaid-font-family:-apple-system-body,ui-sans-serif,-apple-system,system-ui,"Segoe UI",Helvetica,"Apple Color Emoji",Arial,sans-serif,"Segoe UI Emoji","Segoe UI Symbol";}mainLeer Anexo ALeer Anexo BLeer Anexo CAnalizar logs y ocultar datossensiblesAnalizar duración y ejecucionesAnalizar colasGenerar resumenSALIDA.txt
4. Ejecuta el programa
Abre la terminal de VS Code desde la raíz del proyecto:
python resumen_turno.py
Para guardar el resultado:
python resumen_turno.py > SALIDA.txt
5. Ejecuta las pruebas automáticas
python -m unittest discover -s tests -v
Verifiqué las siguientes pruebas:
5/5
Pruebas aprobadas
100% de las pruebas ejecutadas
Conteo de niveles y conversión horaria
Enmascaramiento de nombres, documentos y diagnósticos
Aumento de duración superior al 50%
Exclusión de días sin ejecuciones programadas
Clasificación de colas y límites de DLQ
6. Resultados obtenidos
Indicador	Resultado
DEBUG	2
INFO	20
WARN	4
ERROR	12
FATAL	1
Líneas de pacientes detectadas	2
Aumento de duración en autorizaciones	100%
Mensajes de radicación pendientes sin consumidores	1030
Mensajes en DLQ de facturación	3200
Importante: ejecuté el programa sobre una reconstrucción anonimizada de los anexos compartidos, conservando los datos necesarios para el análisis. Debes regenerar SALIDA.txt con tus archivos originales. Los 187 errores omitidos que menciona el extracto se indican por separado y no se cuentan como líneas físicamente presentes.

## Usuario 

La mejor forma es que vamos por partes vamos a relizar por partes primero vamos a realizar estos anexos 1. Del Anexo A: contar las líneas por nivel (DEBUG, INFO, WARN, ERROR, FATAL) y mostrar el primer ERROR con su hora en UTC y en hora de Colombia.
2. Del Anexo A: encontrar las líneas que traen datos de pacientes y mostrarlas enmascaradas. En la salida no puede aparecer ningún nombre, documento ni diagnóstico completo.

## ChatGPT 

Perfecto. Vamos a trabajar como desarrolladores de software, implementando y probando cada requisito antes de continuar con el siguiente.

Por ahora trabajaremos únicamente con el Anexo A.
1. Estructura inicial
prueba-rpa/
├── anexos/
│   ├── anexo_a.txt
│   ├── anexo_b.txt
│   └── anexo_c.txt
└── resumen_turno.py
2. Leer el archivo
Primero necesitamos abrir el archivo y leer sus líneas.
from pathlib import Pathruta = Path(__file__).resolve().parent / "anexos" / "anexo_a.txt"with ruta.open("r", encoding="utf-8-sig") as archivo:    lineas = archivo.readlines()
- Path: permite gestionar rutas de archivos.
- with: garantiza que el archivo se cierre después de leerlo.
- readlines(): devuelve una lista con las líneas del archivo.
3. Contar los niveles del log
Vamos a utilizar expresiones regulares y un diccionario.
import redef contar_niveles(lineas):    niveles = {        "DEBUG": 0,        "INFO": 0,        "WARN": 0,        "ERROR": 0,        "FATAL": 0    }    patron = r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} UTC\s+(DEBUG|INFO|WARN|ERROR|FATAL)\b"    for linea in lineas:        coincidencia = re.match(patron, linea)        if coincidencia:            nivel = coincidencia.group(1)            niveles[nivel] += 1    return niveles
¿Por qué utilizar una expresión regular en lugar de buscar simplemente la palabra ERROR? Porque esa palabra podría aparecer dentro del mensaje de un log cuyo nivel realmente sea INFO.

Resultado esperado:
DEBUG

2
INFO

20
WARN

4
ERROR

12
FATAL

1
Estos conteos corresponden a las líneas presentes, sin sumar las 187 líneas omitidas del extracto.
4. Encontrar el primer ERROR y convertir su hora
Utilizaremos la biblioteca datetime.
from datetime import datetime, timezone, timedeltadef primer_error(lineas):    patron = r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) UTC\s+ERROR\b"    for linea in lineas:        coincidencia = re.match(patron, linea)        if coincidencia:            fecha = coincidencia.group(1)            hora_utc = datetime.strptime(                fecha, "%Y-%m-%d %H:%M:%S"            ).replace(tzinfo=timezone.utc)            zona_colombia = timezone(timedelta(hours=-5))            hora_colombia = hora_utc.astimezone(zona_colombia)            return hora_utc, hora_colombia    return None
Resultado esperado:
Hora UTC02:31:14
17 de octubre de 2026
Hora Colombia21:31:14
16 de octubre de 2026
5. Detectar y enmascarar datos de pacientes
En el Anexo A identificamos tres campos sensibles:
- paciente_id: documento.
- nombre: nombre del paciente.
- dx: diagnóstico.
Por seguridad, propongo ocultar todo el contenido de las líneas sensibles, conservando únicamente la fecha, hora y nivel.
def enmascarar_pacientes(lineas):    resultado = []    patron = r"\b(paciente_id|nombre|dx)\s*="    encabezado = r"^\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2} UTC\s+\w+"    for linea in lineas:        if re.search(patron, linea, re.IGNORECASE):            coincidencia = re.match(encabezado, linea)            prefijo = coincidencia.group() if coincidencia else ""            linea_segura = (                f"{prefijo} "                "paciente_id=*** nombre=*** dx=***"            )            resultado.append(linea_segura)    return resultado
Ejemplo con datos ficticios:
Antes del enmascaramientopaciente_id=99999999 nombre="Persona Ejemplo" dx=ABC123
Después del enmascaramientopaciente_id=*** nombre=*** dx=***
6. Ejecutar las funciones
Finalmente, al terminar de escribir las funciones, agrega:
print("=== ANALISIS DEL ANEXO A ===")print("\nCantidad de logs por nivel:")for nivel, cantidad in contar_niveles(lineas).items():    print(f"{nivel}: {cantidad}")print("\nPrimer ERROR:")error = primer_error(lineas)if error:    print(f"Hora UTC: {error[0]}")    print(f"Hora Colombia: {error[1]}")else:    print("No se encontraron errores")print("\nLineas de pacientes enmascaradas:")for linea in enmascarar_pacientes(lineas):    print(linea)
Ejecuta:
python resumen_turno.py
Nuestro plan de desarrollo
- [x] Lectura del Anexo A.
- [x] Conteo de niveles.
- [x] Conversión de UTC a hora Colombia.
- [x] Enmascaramiento de pacientes.
- [ ] Verificar la ejecución con tu archivo.
- [ ] Crear pruebas automáticas del Anexo A.
- [ ] Realizar commit.
- [ ] Continuar con el Anexo B.
- [ ] Continuar con el Anexo C.
Esta versión es una implementación didáctica para el formato conocido del Anexo A; todavía falta verificarla en tu repositorio y crear sus pruebas. No avancemos al Anexo B hasta comprobar que estas primeras funciones funcionan correctamente.

## Usuario 

Listo ahora vamos a resolver 3. Del Anexo B: listar los bots cuya duración promedio del último día sube más de 50% frente al promedio de sus primeros tres días.
4. Del Anexo B: listar los días con tasa de éxito por debajo de 100%, sin contar los días en que no se esperaba ninguna ejecución.

## ChatGPT

Perfecto. Ya terminamos el análisis del Anexo A. Ahora vamos a implementar los requisitos 3 y 4 correspondientes al Anexo B.

Aunque el archivo tiene extensión .txt, su contenido está separado por comas, por lo que podemos utilizar la biblioteca estándar csv.
1. Leer el Anexo B
Agrega estos imports al inicio de tu código:
import csvfrom collections import defaultdict
Después, crea una función para leer el archivo:
def leer_anexo_b():    ruta_b = Path(__file__).resolve().parent / "anexos" / "anexo_b.txt"    with ruta_b.open("r", encoding="utf-8-sig") as archivo:        lineas = [            linea.strip()            for linea in archivo            if linea.strip() and not linea.startswith("#")        ]    return list(csv.DictReader(lineas))
csv.DictReader() convierte cada fila en un diccionario, utilizando los nombres de las columnas como claves.

Esto nos permite acceder a información como:
fila["bot"]fila["fecha"]fila["duracion_promedio_min"]fila["tasa_exito"]fila["ejecuciones_esperadas"]
2. Requisito 3: detectar aumentos de duración superiores al 50%
La lógica será:
1. Agrupar los registros por bot.
2. Ordenarlos por fecha.
3. Calcular el promedio de los primeros tres días.
4. Obtener la duración del último día.
5. Calcular el porcentaje de aumento.
6. Mostrar únicamente los bots que superan el 50%.
La fórmula es:
\[
Aumento=\frac{Duración_{final}-Promedio_{inicial}}{Promedio_{inicial}}\times100
\]
Por ejemplo, en bot_autorizaciones:
DuraciónUmbral del 50%
16 min24 min32 min40 min48 min13 oct14 oct15 oct16 oct17 oct18 oct19 oct
Promedio inicial22 min
Último día44 min
Aumento100%
Código
def analizar_duraciones(filas):    bots = defaultdict(list)    resultado = []    # Agrupar registros por bot    for fila in filas:        bots[fila["bot"]].append(fila)    for bot, registros in bots.items():        # Ordenar cronológicamente        registros.sort(key=lambda fila: fila["fecha"])        if len(registros) < 4:            continue        primeros_tres = registros[:3]        ultimo_dia = registros[-1]        # Evitar comparar días sin ejecución esperada        if any(int(f["ejecuciones_esperadas"]) == 0               for f in primeros_tres + [ultimo_dia]):            continue        promedio = sum(            float(fila["duracion_promedio_min"])            for fila in primeros_tres        ) / 3        duracion_final = float(            ultimo_dia["duracion_promedio_min"]        )        # Evitar divisiones por cero        if promedio == 0:            continue
Conceptos importantes
Código	Función
defaultdict(list)	Agrupa varias filas bajo el mismo nombre de bot.
registros[:3]	Obtiene los primeros tres registros.
registros[-1]	Obtiene el último registro.
float()	Convierte texto a número decimal.
continue	Pasa a la siguiente iteración.
aumento > 50	Aplica estrictamente la condición del enunciado.
3. Requisito 4: detectar días con tasa de éxito inferior al 100%
Aquí debemos tener especial cuidado con los días no programados.

Por ejemplo, bot_kardex_medicamentos registra un 0% de éxito durante el fin de semana, pero no tenía ejecuciones esperadas. Por lo tanto, no debemos incluirlo como fallo.
Código
def analizar_ejecuciones(filas):    resultado = []    for fila in filas:        esperadas = int(fila["ejecuciones_esperadas"])        tasa_exito = float(            fila["tasa_exito"].replace("%", "")        )        if esperadas > 0 and tasa_exito < 100:            resultado.append({                "bot": fila["bot"],                "fecha": fila["fecha"],                "tasa_exito": tasa_exito,                "errores": int(fila["ejecuciones_error"])            })    return resultado
La condición más importante es:
esperadas > 0 and tasa_exito < 100
Ambas condiciones deben cumplirse para considerar el registro como un día con fallos.
4. Ejecutar las funciones
Agrega al final de tu programa, después de la ejecución del Anexo A:
print("\n=== ANALISIS DEL ANEXO B ===")filas = leer_anexo_b()print("\nBots con aumento de duración superior al 50%:")for bot in analizar_duraciones(filas):    print(        f"{bot['bot']} | "        f"Promedio inicial: {bot['promedio_inicial']:.2f} min | "        f"Último día: {bot['duracion_final']:.2f} min | "        f"Aumento: {bot['aumento']:.2f}%"    )print("\nDías con tasa de éxito inferior al 100%:")for fila in analizar_ejecuciones(filas):    print(        f"{fila['fecha']} | "        f"{fila['bot']} | "        f"Éxito: {fila['tasa_exito']:.0f}% | "        f"Errores: {fila['errores']}"    )
5. Resultados esperados
Según los datos del Anexo B:
Bot	Días con fallos	Tasa de éxito
bot_radicacion_eps	17, 18 y 19	0%
bot_facturacion_electronica	15, 16, 17, 18 y 19	92%
bot_informes_internos	14, 16, 17, 18 y 19	0%
bot_kardex_medicamentos	Ninguno	100% en días programados
bot_autorizaciones	Ninguno	100%
El programa debería encontrar 13 registros diarios con fallos y un solo bot con aumento de duración superior al 50%.

He decidido excluir las comparaciones de duración cuando alguno de los días necesarios no tenía ejecuciones programadas, para evitar utilizar duraciones ficticias de cero minutos. Esto no afecta los resultados de este anexo.
Nuestro progreso
- [x] Anexo A: conteo de niveles.
- [x] Anexo A: conversión horaria.
- [x] Anexo A: enmascaramiento.
- [x] Anexo B: comparación de duraciones.
- [x] Anexo B: detección de días con fallos.
- [ ] Verificar la ejecución del Anexo B.
- [ ] Anexo C: análisis de colas.
- [ ] Pruebas automáticas.
- [ ] Generar SALIDA.txt.
Ejecuta el código y revisamos juntos los resultados antes de continuar con el Anexo C.

## Usuario

Perfecto. Vamos con el último requisito del script: analizar las colas de RabbitMQ del Anexo C.

A diferencia del Anexo B, este archivo no tiene formato CSV. Sus columnas están separadas por espacios.
1. Entender los datos
Cola	Mensajes listos	Sin confirmar	Consumidores
q.radicacion.eps	1030	0	0
q.facturacion.electronica	14	1	2
q.facturacion.electronica.dlq	3200	0	0
q.autorizaciones	268	4	2
q.kardex	0	0	1
q.informes.internos.dlq	18	0	0
Debemos aplicar dos condiciones:
- Colas de trabajo: mensajes listos mayores a cero y ningún consumidor.
- Colas DLQ: nombre terminado en .dlq y más de 100 mensajes.
2. Leer el Anexo C
Agrega esta función a tu script:
def leer_anexo_c():    ruta_c = Path(__file__).resolve().parent / "anexos" / "anexo_c.txt"    with ruta_c.open("r", encoding="utf-8-sig") as archivo:        return archivo.readlines()


3. Analizar las colas
Utilizaremos split() para separar las columnas por espacios.
def analizar_colas(lineas):    colas_bloqueadas = []    colas_dlq = []    for linea in lineas:        # Finalizar al terminar la tabla de colas        if linea.strip().startswith("== PARTE 2"):            break        campos = linea.split()        # Ignorar encabezados, comentarios y líneas vacías        if len(campos) < 4 or not campos[0].startswith("q."):            continue        nombre = campos[0]        mensajes_listos = int(campos[1])        sin_confirmar = int(campos[2])        consumidores = int(campos[3])        # Identificar las colas Dead-Letter        if nombre.endswith(".dlq"):            total_mensajes = mensajes_listos + sin_confirmar            if total_mensajes > 100:                colas_dlq.append({                    "cola": nombre,                    "mensajes": total_mensajes                })        # Identificar las colas de trabajo bloqueadas        elif mensajes_listos > 0 and consumidores == 0:            colas_bloqueadas.append({                "cola": nombre,                "mensajes": mensajes_listos,                "consumidores": consumidores            })    return colas_bloqueadas, colas_dlq


4. ¿Cómo funciona el código?
Cuando utilizamos split() sobre una línea como esta:
q.radicacion.eps    1030    0    0    2 dias 9 horas


Python genera la siguiente lista:
["q.radicacion.eps", "1030", "0", "0", "2", "dias", "9", "horas"]


Por eso podemos acceder directamente a las primeras cuatro posiciones.
Posición	Información
campos[0]	Nombre de la cola.
campos[1]	Mensajes listos.
campos[2]	Mensajes sin confirmar.
campos[3]	Consumidores.
La decisión de sumar mensajes listos y mensajes sin confirmar para las DLQ busca representar todos los mensajes presentes en la cola. En este anexo no cambia el resultado porque sus DLQ tienen cero mensajes sin confirmar.
5. Ejecutar las funciones
Agrega esto al final de tu programa, después del análisis del Anexo B:
print("\n=== ANALISIS DEL ANEXO C ===")lineas_c = leer_anexo_c()bloqueadas, dlq = analizar_colas(lineas_c)print("\nColas de trabajo con mensajes y sin consumidores:")for cola in bloqueadas:    print(        f"{cola['cola']} | "        f"Mensajes: {cola['mensajes']} | "        f"Consumidores: {cola['consumidores']}"    )print("\nColas Dead-Letter con más de 100 mensajes:")for cola in dlq:    print(        f"{cola['cola']} | "        f"Mensajes: {cola['mensajes']}"    )


6. Resultado esperado
=== ANALISIS DEL ANEXO C ===

Colas de trabajo con mensajes y sin consumidores:
q.radicacion.eps | Mensajes: 1030 | Consumidores: 0

Colas Dead-Letter con más de 100 mensajes:
q.facturacion.electronica.dlq | Mensajes: 3200


7. ¿Por qué las demás colas no aparecen?
Cola	Motivo de exclusión
Facturación electrónica	Tiene consumidores activos.
Autorizaciones	Tiene dos consumidores activos.
Kardex	No tiene mensajes pendientes.
Informes internos DLQ	Tiene 18 mensajes, no supera los 100.
Estado del desarrollo
Requisitos implementados
5/5

 Conteo de niveles y primer ERROR.

 Enmascaramiento de pacientes.

 Aumento de duración de bots.

 Días con tasa de éxito inferior al 100%.

 Análisis de colas RabbitMQ.

Pendientes de entrega Verificar la ejecución completa.

 Crear pruebas unitarias con unittest.

 Generar SALIDA.txt.

 Documentar README.md y realizar commits.


Una vez compruebes que funciona el Anexo C en tu computador, pasaremos a las pruebas unitarias con unittest, que son el siguiente requisito obligatorio de la Parte 4.

## Usuario

Listo ahora vamos a realizar las pruebas automaticas  es lo siguiente Incluye pruebas automáticas: al menos tres, y una de ellas tiene que comprobar que el enmascaramiento no deja pasar ningún nombre, documento ni diagnóstico.

Perfecto. Ahora vamos a realizar las pruebas unitarias utilizando unittest, que forma parte de la biblioteca estándar de Python. No necesitamos instalar nada.

Aunque la prueba técnica exige mínimo tres pruebas, recomiendo hacer seis para comprobar todos los requisitos.
1. Preparar el script principal
Actualmente tienes las funciones y los print() en resumen_turno.py.

Debemos colocar la lectura de archivos y la ejecución de las funciones dentro de:
def main():    # Lectura de archivos    # Ejecución del Anexo A    # Ejecución del Anexo B    # Ejecución del Anexo C
Y al final del archivo:
if __name__ == "__main__":    main()
¿Por qué? Porque las pruebas necesitan importar tus funciones sin ejecutar automáticamente todo el programa ni leer los anexos originales.

Las definiciones de las funciones deben permanecer fuera de main().
2. Crear la carpeta de pruebas
Tu repositorio debe quedar así:
prueba-rpa/
├── anexos/
│   ├── anexo_a.txt
│   ├── anexo_b.txt
│   └── anexo_c.txt
├── tests/
│   └── test_resumen.py
├── resumen_turno.py
└── README.md
3. ¿Qué vamos a comprobar?
Prueba	Resultado esperado
Conteo de niveles	Cuenta correctamente cada nivel.
Primer ERROR	Identifica el error y convierte su hora a Colombia.
Enmascaramiento	No expone nombres, documentos ni diagnósticos.
Duración	Detecta aumentos superiores al 50%.
Tasa de éxito	Ignora días sin ejecuciones programadas.
Colas RabbitMQ	Identifica colas bloqueadas y DLQ mayores a 100 mensajes.
4. Código de las pruebas automáticas
Dentro de tests/test_resumen.py, escribe:
import unittestfrom resumen_turno import (    contar_niveles,    primer_error,    enmascarar_pacientes,    analizar_duraciones,    analizar_ejecuciones,    analizar_colas)class TestResumenTurno(unittest.TestCase):    # Prueba 1: contar niveles    def test_contar_niveles(self):        lineas = [            "2026-10-17 01:00:00 UTC INFO Inicio",            "2026-10-17 01:01:00 UTC DEBUG Procesando",            "2026-10-17 01:02:00 UTC WARN Advertencia",            "2026-10-17 01:03:00 UTC ERROR Fallo",            "2026-10-17 01:04:00 UTC ERROR Fallo",            "2026-10-17 01:05:00 UTC FATAL Detenido"        ]        resultado = contar_niveles(lineas)        esperado = {            "DEBUG": 1,            "INFO": 1,            "WARN": 1,            "ERROR": 2,            "FATAL": 1        }
5. Entender las funciones de unittest
Método	Para qué sirve
assertEqual(a, b)	Comprueba que dos valores sean iguales.
assertNotIn(a, b)	Comprueba que un valor no esté presente.
assertIn(a, b)	Comprueba que un valor esté presente.
assertGreater(a, b)	Comprueba que un valor sea mayor que otro.
La prueba más importante en nuestro caso es la de enmascaramiento. Verificamos tanto la ausencia de datos sensibles como la presencia de los campos enmascarados, evitando que la prueba pase incorrectamente si la función devuelve una lista vacía.
6. Ejecutar las pruebas
Desde la terminal de VS Code, ubicado en la raíz del proyecto:
python -m unittest discover -s tests -v
El resultado esperado es:
test_analizar_colas ... ok
test_analizar_duraciones ... ok
test_analizar_ejecuciones ... ok
test_contar_niveles ... ok
test_enmascaramiento ... ok
test_primer_error ... ok

----------------------------------------------------------------------
Ran 6 tests

OK
7. ¿Por qué utilizamos datos ficticios?
- No dependemos de los anexos originales.
- Podemos publicar las pruebas en GitHub.
- No exponemos información sensible.
- Podemos reproducir los resultados en cualquier computador.
Nota: adapté estas pruebas a los nombres y estructuras de retorno de las funciones que hemos desarrollado juntos. Todavía no las he ejecutado contra tu versión actual del código.

Ejecuta las pruebas y compárteme el resultado. Si alguna falla, la depuramos antes de hacer el commit.

