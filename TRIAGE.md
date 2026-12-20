# Tabla de prioridad

- Para establecer las prioridades, considero el nivel contratado, el impacto operativo, la urgencia y los riegos asociados, como clasificacion incial, propongo Elite P1, critical P2 y Standard P3

| Orden | Hallazgo | Prioridad | Justificacion |
| :---: | :--- | :--- | :--- |
| 1 | Caida de bot_radicacion_eps — Cliente A, Elite | **P1** | El bot lleva tres dias sin completar ejecuciones. Hay 1030 mensajes pendientes y el cliente tiene un cierre de facturacion proximo. |
| 2 | Facturacion electronica — Cliente B, Critical | **P2** | Tiene 3200 mensajes en DLQ desde hace varios dias. El problema afecta la facturacion, pero requiere corregir primero los NIT. |
| 3 | Degradacion de bot_autorizaciones — Cliente A, Elite | **P2** | Aunque tiene 100 % de exito, su duracion paso de 22 a 44 minutos. Es una alerta temprana que puede convertirse en una interrupcion. |
| 4 | Riesgo de exposicion de datos en logs DEBUG | **P2, sujeto a validacion** | Se observan campos de identificacion, nombre y diagnostico. Los datos del anexo son sinteticos, pero en produccion este comportamiento requiere revision y escalamiento de seguridad. |
| 5 | Informes internos — DSI, Standard | **P3** | Tiene 18 mensajes en DLQ por una plantilla faltante. El impacto es interno y no se evidencia una afectacion directa a un cliente externo. |

### Orden de atencion
- Primero buscaria una recuperacion segura del servicio de radicacion de la facturacion del cliente A, Despues atenderia la facturacion y revisar las autorizaciones, el riegos de exposicion de datos sensible se escalaria de forma paralela, y despues atenderia los informes internos sin perder un seguimiento 

## plan de las primeras dos horas 

### 0 - 15 minutos: confirmar incidente y proteger operacion
. confirmar si el bot continua caido
. Revisar el estado de la instancia EC2 y consumo de memoria
. Verificar mensajes pendientes y consumos de RabbitMQ
. verificar facturas procesadas y pendientes para evitar duplicados
. Abrir un ticket P1 y registrar las evidencia
. Escalar al lider tecnico y Direccion de operaciones de producto
. Escalar el riesgo de exposicion de datos sensibles

### 15 - 30 minutos: investigar y coordinar la recuperacion
. Revisar los logs para revisar la ejecucion y confirmar registros procesado y registros fallidos 
. Revisar el consumo de memoria por proceso y posibles procesos concurrentes
. Verificar la conectividad y tiempos de carga con la base de datos 
. Consultar el RPA Developer para revisar comportamiento y determinar si existe una fuga de memoria
. Consultar si hay un procedimiento o respaldo para este caso
- escalamiento: mantener informado al lider tecnico y a direccion de operaciones, se requiere mover o modificar algo montar un ticket a la persona encargada 

### 30 - 60 minutos: recuperar el servicio 
. Ejecutar acciones completadas o autorizadas por el responsable correspondiente
. Si se requiere coordinar los reinicios con Direccion de operaciones de produccion
. Verificar la disponibilidad, conectividad y tiempos de respuesta de la base de datos.
. Si se autoriza una nueva ejecucion, comprobar la forma de evitar la duplicidad de facturas
. Realizar seguimiento a procesos y errores 
- escalamiento: si no se logra recuperar el servicio mantener abierto el incidente P1 y solicitar apoyo a soporte segun la cadena de escalamiento

### 60 - 90 minutos: validar recuperacion y revisar impactos
. confirmar que los bots se ejecutan de forma aceducuda en este caso las facturas 
. comparar las facturas procesadas con las confirmadas por la EPS
. Revisar que no existan duplicados 
. Medir si le consumo de memoria vuelve a subir 
. Informar al cliente el estado real, acciones realizadas y los pendientes
- en consuciencia de esto darle seguimiento a los 3200 mensajes de facturacion, sin procesarlos hasta corregir el problema con NIT

### 90 - 120 minutos: seguimiento y comunicacion 
. confirmar la estabilidad y el correcto procesamiento del servicio
. si continua fallado actualizar el impacto y escalar nuevamente
. mantener informado al cliente y el siguiente paso a seguir
. dejar documentacion de todos los procedimientos realizados y decisiones a tomar
. matener separados los tickets relacionados con facturas, radicacion e informes 

- el resultado esperado tener el incidente de P1 controlado, una recuperacion segura y un plan altenartivo aprobado, el impacto separado y responsable para cada accion


## Que no voy hacer y por que
- modificar el codigo del bot: no tendria autorizacion para relizar estas acciones, los cambios le corresponden al RPA Developer y para eso requiero un ticket
- No reinciar algo por mi cuenta: los reinicios con ec2 o la base de datos se debe coordinar con la direccion de operaciones 
- no procesar las 1842 facturas sin validar su estado: esto podria genera duplicida 
- no procesar los 3200 mensajes de la DLQ de facturacion: ya que se debe primero corregir y verificar los NIT que genera el error
- no desactivar ni eliminar los controles de registro ni los logs: ya que es necesaria para la evidencia e investigar el indicente y mantener la trazabilidad 
- no comprometer una fecha de recuperacion sin respaldo tecnico: porque informar avances y tiempos estimados solo cuando exista respaldo para enunciarlos 
- no cerrar el incidente solo porque el bot volvio a ejecutar: primero hay que verificar que las facturas quedaron correctamente radicadas y que el servicio se mantiene estable 


## La llamada que nadie contesta 

Son las 3 de la mañana. El bot Elite sigue caído, el workaround del runbook no lo resuelve, y ya escalaste al desarrollador, al líder técnico y a la dirección de operaciones. Llevas 40 minutos sin que nadie conteste. El cierre de facturación del cliente es en dos días.

### Que haria
- Matendria el indice P1 abierto, buscando el responsable encargado para comunicarlo 
- Contactar con los canales de emergencias establecidos para este tipo de indicentes
- cuantificar las faturas pendientes de los clientes antes del cierre del cliente
- Informar y consultar a los clientes el estado del bot y informando que estamos trabajando, evaluando alternativas operativas para solucionar el problema
- Consultar si hay respuesta, si existe una posibilidad de ejecutar de manera manual una alternativa con trazabilidad y seguimiento 

###  Que no haria 
- no modificar codigo sin autorizacion 
- no ejecutar acciones o reinicios improvisados
- no procesar facturas de forma masivas sin verificar si ya fueron procesadas 
- no prometer al cliente que el cierre se cumplira sin tener una solucion
- no ocultar o asumir decisiones sin autorizacion 

### Que dejaria registrado
- hora de incidente y tiempo transcurrido sin respuesta
- Personas, areas, canales y resultados obtenidos 
- cantidad de facturas pendientes y estados de la colas 
- Acciones realizadas y alternativas evaluadas
- Decisiones que requieren autorizacion y riesgos

- Mi limite seria tener la responsabilidad de mantener le incidente activo, investigar, escalar y coordinar una solucion segura, no asumiria la responsabilidad de cambiar codigo, infraestructura o informacion de produccion por mi cuenta, la urgencia del cliente no justifica poner en riesgo la integridad de sus facturas o de sus datos.

