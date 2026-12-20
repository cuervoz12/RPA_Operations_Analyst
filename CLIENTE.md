# ca Escalamiento de las 7:50 am 

### Para: Direccion de operaciones de producto
### Asunto: P1 - caida de bot de radicacion de cliente A

- Buenos dias, solicito evaluar el aumento de memoria para la instancia ec2 ec2-prod-rpa-03 y confirmar la disponibilidad antes de las 8:00 am el responsable y la hora estimada para la intervencion.
Es urgente porque el bot lleva tres dias fallando y hay 1030 mensajes pendientes y el cliente tiene cierre de facturacion el 21 octubre.
la evidencia muestra agotamiento de memoria RAM y terminacion del proceso Python, necesito confirmar quien realiza la intervencion y la hora estimada, tambien solicito validar el estado de la instacia, RabbitMQ y la base de datos antes de intentar recuperar el bot. 
Desde Operaciones mantendremos el incidente P1 abierto y coordinaremos las validaciones posteriores 


## cb Respuesta a las 8:00 am

### Para: Coordinadora de facturacion - Cliente A
### Asunto: Actualizacion sobre las cuentas pendientes de radicacion

- Buenos dias, Estamos atendiendo el caso con una prioridad alta, identificamos una falla que ejecuta el proceso de radicacion y por eso quedan cuentas pendientes, el equipo de operaciones ya esta coordinando una intervencion sobre el servidor, estamos verificando cuales facturas quedan en radicadas y cuales siguen pendientes para evitar duplicados, entendes la urgencia por el cierre el dia 21, pero lamentamos los incovenientes y estamos haciendo seguimiento al problema, a las 11:00 am les compartire una nueva actualizacion, incluso si todavia no hemos recuperado el servicio.


## cc Reporte a las 11:00 am

### Para: Coordinadora de facturacion - Cliente A
### Asunto: Actualizacion y alternativas para las cuentas pendientes 

- Buenos dias, la direccion de operaciones de producto confirmo que hoy se aumentaria la memoria en el servidor, aunque no sabemos con certeza la hora para esta accion.
Mientras se realiza esta accion, propongo inciar la radicacion manual de las facturas previamente verificadas como pendientes, coordinare con el equipo tecnico que el bot no procese esas mismas facturas hasta completar la conciliacion, para evitar duplicados.
Pueden disponer de las dos personas, pero deben registrar cada factura procesada, su numero de radicacion y el resultado si encuentran diferencias o facturas cuyo estado no se puede confirmar reportar para una revision.
Sobre el posible descuento de los dias sin servicio, no te puedo confirmar si aplica, voy a solicitar la revision al area corespondientede los acuerdos comerciales para darles una respuesta formal, les mandare avances de la radicacion manual y el estado del servidor


### Decisiones tomadas
- Decidi por mi cuenta: proponer la radicacion manual, verificar previamente las facturas pendientes y registrar cada una 
- Consulte a direccion de operaciones de producto: sobre la intervencion del servidor, confirmando el aumento de memoria pero no indico la hora y no tengo la confirmacion de descuentos 
- Lo decidi asi para poder avanzar con el cierre del cliente si arriesgar la duplicidad ni prometer condiciones economicas que no tengo autorizacion de confirmar 
