# 1. Que paso? 

## La linea de tiempo
- El anexo A registra zonas horarias en UTC. Colombia esta detras de esta zona por 5 horas y en el anexo C tambien presenta el UTC y la igualdad en la zona horaria de Colombia. Ahora el anexo B muestra fechas y horas programadas pero no especifica la zona horaria respectiva para la actividad 

| Fecha y hora UTC | Hora Colombia | Evento |
| :--- | :--- | :--- |
| 17 oct., 01:50:02 | 16 oct., 20:50:02 | Se inicia bot_radicacion_eps, ejecucion 8841. |
| 17 oct., 01:50:11 | 16 oct., 20:50:11 | El bot recibe un lote de 1842 facturas. |
| 17 oct., 02:09:31 | 16 oct., 21:09:31 | Se registran datos sensibles de pacientes en logs DEBUG. |
| 17 oct., 02:14:08 | 16 oct., 21:14:08 | La memoria alcanza el 91 % (14.6 de 16 GB). |
| 17 oct., 02:18:52 | 16 oct., 21:18:52 | El bot lleva 780 facturas procesadas; el ritmo comienza a disminuir. |
| 17 oct., 02:22:40 | 16 oct., 21:22:40 | La memoria alcanza el 96 % (15.4 de 16 GB). |
| 17 oct., 02:24:17 | 16 oct., 21:24:17 | El portal EPS presenta una respuesta de 8.4 segundos, frente a un p50 habitual de 1.2 segundos. |
| 17 oct., 02:26:03 | 16 oct., 21:26:03 | El bot llega a 812 facturas y su ritmo cae a 11 facturas por minuto. |
| 17 oct., 02:29:58 | 16 oct., 21:29:58 | La memoria alcanza el 99 % (15.9 de 16 GB). |
| 17 oct., 02:31:14 | 16 oct., 21:31:14 | El sistema operativo termina el proceso Python por falta de memoria (Out of memory). |
| 17 oct., 02:31–03:02 | 16 oct., 21:31–22:02 | El supervisor intenta reiniciar el proceso, pero se presentan errores de conexion con la base de datos. |
| 17 oct., 03:02:49 | 16 oct., 22:02:49 | Se alcanza el maximo de reintentos. El bot termina en estado FAILED con 812 de 1842 facturas radicadas. |
| 19 oct., 07:15 | 19 oct., 07:15 | El cliente A informa que no aparecen radicadas las cuentas de los dias anteriores y advierte sobre el cierre de facturacion del 21 de octubre. |
| 19 oct., 07:20 | 19 oct., 07:20 | El anexo C registra 1030 mensajes pendientes en la cola de radicacion y cero consumidores. |


El anexo A registra el mismo fallo se registra 18 y 19 de octubre 



## Cual es la causa raiz? 
- Una causa inmediata de que este proceso falle es el agotamiento de la memoria de RAM en el equipo donde se ejecuta en la parte de ec2-prod-rpa-03 esto pudo ocasionar que el proceso encargado de ejecutar bot_radicacion_eps diera fallas 

Evidencia que respalda  las causas pueden ser:
- Memoria RAM aumenta de forma exponencial del 91% al 96% hasta llegar al 99%
- El proceso de python tenia aproximadamente 15 GB de memoria al momento de su terminacion
- El kernel registra un Out of memory: Killed process 
- La ejecucion termina en 812 de las 1842 facturas procesadas 

### Nota: 
- No podemos terminar con estos anexos si exactamente es una fuga de memoria, acumalacion de tareas en segundo plano demasiados grandes o otros procesos que consuman recursos, no confirmo que sea una fuga de memoria porque no tenemos todo el panorama para ver los procesos ni el acceso al codigo o sistema para comprobarlo  


# Que hallazgos pertenence al mismo incidente y cuales son independientes? 

- EL primer indicente es la caida de bot_radicacion_eps del cliente A del nivel elite donde incoorpora 
. Aumento de memoria y terminacion del proceso 
. decadencion del ritmo de procesamiento
. intentos fallidos a la conexion y timeouts posteriores a la base de datos
. ejecuciones fallidas del 17 al 19 de octubre del anexo B
. los 1030 mensajes pendientes y 0 consumidos segun el anexo C
. El reclamo de la coordinadora de facturacion 
Estos son del mismo indicente porque corresponde el mismo bot y al mismo proceso de radicacion que deja las facturas pendientes 

- El segundo incidente es la facturacion electronica del cliente B del nivel Critical 
. tasa del exito del 92% desde el 15 de octubre 
. los 3200 mensajes de la cola de q.facturacion.electronica.dlq 
. El error de BUSINESS_RULE_INVALID_NIT que no conindecen entre el NIT del prestador y el registro de la EPS 
Lo considero independiente del problema de memoria ya que son mensajes que muestran errores de logica de negocio y no un error de ejecucion de memoria 

- El tercer incidente son los informes internos - DSI nivel standard 
. fallos repetidos en el bot de bot_informes_internos
. los 18 mensajes en q.informes.internos.dlq.
. el error de TEMPLATE_RENDER_ERROR donde no se encuentra la plantilla resumen_v2
Es un problema independiente ya que que es un error relacionado con un plantilla utiliza por el proceso

- hallazos del bot_autorizaciones del cliente A del nivel elite
. el bot conserva un 100% de exito pero la duracion aumenta considero que debe ser revisado de forma independiente podria existir una relacion con los problemas presentes pero es una hipotesis no un hecho

# Que parece un problema y no lo es, y que no lo parece y si lo es?

- lo que parece un problema y no lo es: 
. bot_kardex_medicamentos: presenta cero ejecutaciones a pesar que estar programado para ejecutarse lunes a verines, el 17 y 18 donde preseta cero ejecutasiones esos dias fuerons sabados y domingo entonces no son fallos
. bot_autorizaciones: tasa de exito del 100% lo cual podria parecer que funciona pero su duracion se duplico si puede presentar un sintoma de degradacion

- lo que no parece un problema pero si lo es:
. Los logs de DEBUG representa informacion y diagnosticos de pacientes aunque el proceso sigue su circulacion puede presentar una fuga de informacion sensible que se debe evitar 
. la cola de autorizacion: la cola de tien 268 mensajes, 4 sin confirmar y 2 consumidos a pesar de estas estadisticas la acumulacion merece tener un seguimiento
. la cola de radicacion y facturacion: la gran cantidad de mensajes listos y la nula cantidad de consumidores el procesos esta fallando 
. El bot de EPS: su tiempo de respuesta se degrada antes de la caida del bot, es importante investigar, aunque no se puede confirmar que cause esa anomalia en la memoria

# como lo comprobe? 

- comprobacion 1 el agotamiento de la memoria en bot_radicacion_eps
. la hipotesis el bot dejo de procesar facturas porque ec2-prod-rpa-03 se quedo sin memoria lo comprobe con el registro de uso de memoria, el avance del procesamiento y el evento registrado por el kernel 
. lo probe viendo la memoria pasa de 91% a 99%, el ritmo de procesamiento bajo, el kernel registro un out of memory y mato el proceso y la ejecucion termino en 812 de 1842 facturas 
la hipotesis queda confirmada para una causa inmediata, la razon mas interna del consumo excesivo de memoria requiere mas investigacion 

- comprobacion 2 causa de los mensajes en la facturacion
. los problemas de la facturacion pueden estar fallando por un problema de logica de negocio o del bot
. lo probe viendo revisando los codigos de errores y detalles de los mensajes del anexo c ademas del resumento de la cola 
. los resultados son mensajes con el mismo codigo BUSINESS_RULE_INVALID_NIT, indicar del NIT no conincide con el registro ante la EPS y el resumen que los 3200 mensajes tienen ese mismo error y pertenecen a un solo cliente 
la evidencia apunta a una inconsistencia de datos o regla de negocio, no una falla de memoria se requiere validar con el cliente datos antes de seguir un proceso

- Validaciones adiciones:
para indentificar el consumo de memoria revisar:
. consumo de RAM por proceso  durante la ejecucion
. procesos que estaban activos simultaneamente en la instacion ec2
. comportamiento de la memoria cada vez que ejecuta una factura
. objetos y recursos se liberan correctamente despues de cada operacion
. tiempos de respuestas del portal EPS y la base de datos
. tambien revisar los logs del 18 y 19 para confirmar si la secuencia de eventos es identica 

### Conclusion: 
el indicente principal afecta al cliente A es la caida del bot_radicacion_eps por agotamiento de memoria RAM, sin embargo los anexos muestran otros problemas independientes de facturacion, informes y rendimiento que tambien requieren seguimiento no se deben agrupar todos estos errores en una misma linea. 