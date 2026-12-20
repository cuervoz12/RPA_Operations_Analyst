# BITACORA - USO DE INTELIGENCIA ARTIFICAL

### Herramientas utilizadas
- Utilice ChatGPT mediante su interfaz de chat con herramientas de apoyo para el analisis tecnico, la revision de documentacion y el desarollo de los scripts en python, no le otorgue acceso directo al repositorio ni a la infraestructura de produccion.

### Tareas delegadas y metodologias
- Dividi el uso de IA en diferentes etapas

. Diagnostico: Revision, causa y relacion entre incidentes
. Triage: revision de prioridades, riesgos y propuestas de atencion
. Comunicacion: apoyo de revision, redaccion de mensajes tecnicos y a clientes
. Desarollo: apoyo de construccion y revision de scripts de analisis 
. Pruebas: diseño de pruebas unitarias

La IA la utilice como apoyo tecnico y punto de vista, manteniendo la responsabilidad en la decisiones y las entregas 

### Verificacion de las entregas
- Para el diagnostico y el triage, observe las conclusiones con los registros de los anexos y los impactos operativos 
- En el desarollo ejecute el script localmente y compare manualmente los resultados con los datos de los anexos
- Tambien pruebas unitarias para ver el comportamiento de las funciones, incluyendo el enmascaramiento de la informacion sensible, conversion horaria y condiciones de clasificacion

### Errores y limitaciones de la IA
- Algunas repuestas fueron redundantes y requieron mas contexto o soluciones mas concretas
- Una version inical del codigo generado por la IA, genero un fallo debido a la declaracion de variables en el codigo
- Tambien detecte errores y correcion del uso de readline() por readlines() y de strftime() por strptime().
Esto puede mostrar que no todos los casos las respuestas son las correctas 

### Decisiones tomadas de manera autonoma 
- Planteamiento de hipotesis sobre el agotamiento de memoria.
- Considere la necesidad de plantear tambien observar si hay otros procesos concurrentes y consumo de recursos
- Decidi desarollar el codigo por etapas, analizando cada anexo individualmente
- Utilizar la IA como medio de hipotesis, analisis y desarollos

### Tratamiento de datos de los pacientes
- Para las pruebas unitarias utilice datos genericos e inventados, reconozco que inicialmente comparti algunos datos sinteticos sin anonimizar completamente debido a mi desconocimiento de ciertos criterios de protección de informacion sensible posteriormente revise las conversaciones destinadas al repositorio publico y retire los anexos originales La carpeta anexos/ esta excluida mediante .gitignore. esta experiencia me permitio comprender la importancia de anonimizar la informacion antes de compartirla con una IA

## Tres reglas
1. Delegar tareas, no responsabilidades: un agente puede analizar los logs previamente revisados por una persona, generar codigo, proponer diagnosticos, preparar documentacion y diseñar pruebas
2. Nunca delegar decisiones criticas sin supervision humana: un agente no debe modificar reglas de negocio ni infraestructura de produccion, reprocesar facturas, alterar datos clinicos ni ejecutar acciones sin autorizacion y controles
3. verificar antes de actuar: toda propuesta debe tener una evidencia, procedimiento, permiso, pruebas y impactos para tener una integridad y privacidad de los pacientes