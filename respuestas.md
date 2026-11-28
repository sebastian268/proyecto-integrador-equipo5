# Laboratorio 9 · Respuestas

## Parte B · El experimento del contador

### Predicción (antes de guardar)

Creemos que si presionamos el botón cinco veces el contador va a ir subiendo de uno en uno hasta llegar a 5.

### Resultado

El contador se queda en 1 sin importar cuántas veces se presione el botón. En la terminal aparece el mensaje del `print` cada vez que lo presionamos.

### 1. ¿Por qué el contador nunca pasa de 1?

Porque cada vez que se presiona el botón Streamlit vuelve a correr todo el archivo desde la primera línea. Eso incluye `contador = 0`, entonces el valor se reinicia antes de sumar. Como el botón solo regresa `True` en esa ejecución, el resultado siempre es 0 + 1 = 1.

### 2. ¿Dónde tendría que guardarse el valor para conservarse?

En algún lugar que no se borre cuando el script se vuelve a ejecutar, o sea fuera de las variables normales del script. Tendría que ser algo que Streamlit mantenga guardado entre una interacción y otra para cada usuario, como una especie de memoria de la sesión.

## Parte C · Verificación contra el wireframe

| Pregunta | Sí / No |
|---|---|
| ¿Los bloques están en el mismo orden vertical que en el wireframe? | Sí |
| ¿Los filtros están en el mismo lugar que los diseñaron? | No |
| ¿La cantidad de indicadores coincide con el diseño? | Sí |
| ¿Hay algo en el wireframe que no supieron construir con st.columns, st.tabs o st.expander? | No |

Colocamos los filtros en la barra lateral para cumplir con los requisitos del laboratorio. Mantuvimos las cuatro pantallas, los indicadores, las gráficas y las tablas de nuestro diseño original.