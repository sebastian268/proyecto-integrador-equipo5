 Acuerdos de trabajo - Equipo N
## Convención de mensajes de commit
Los mensajes empiezan con un verbo en presente y dicen qué cambió.
Ejemplo: Agrega guion de entrevista para el cliente
## Antes de trabajar
Siempre hacer git pull antes de empezar y antes de subir.

## Responsabilidades
Omar López: Opciones del usuario
Esteban Osuna: Investigación y Definición.
Santiago Castellanos: Prototipado y diseño.
Sebastián Acosta: Prueba e implementación


## Flujo de trabajo con ramas
Nadie sube cambios directamente a main.
Cada tarea se trabaja en su propia rama, con el prefijo del area:
ux/ ui/ app/ docs/
Todo cambio entra a main mediante un Pull Request.
Cada PR lo revisa al menos un integrante distinto de quien lo abrio.
Antes de crear una rama: git switch main y git pull.