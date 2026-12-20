# Aletar preventiva de memoria RAM

### Encontre 
- El consumo de la memoria aumento de 91% al 99% antes de terminar el proceso python por agotamiento de memoria

### Porque lo elegi 
- Afecta el bot del elite, detectar esta anomalia permite identificar posibles riesgos antes de tener una interrupcion en el  servidor

### Que implemente
- Una funcion que analiza el registro de la memoria y genera una advertencia desde el 90% y alertas criticas desde el 95%

### Como lo probe 
- Compare las alertas generadas del anexo A y ejecute la prueba unitaria que verificas los limites 

### Que falta 
- validar la infraestructura, monitoreo en tiempo real y automatizar las notificaciones, el script analiza no realiza cambios 