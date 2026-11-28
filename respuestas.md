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


# Laboratorio 10 · Respuestas

## Parte C · Medición del caché

Para realizar el experimento utilizamos time.sleep(2) para simular una carga lenta de los datos. Medimos la primera carga y cambiamos seis veces el filtro de Plan.

| Medición | Sin caché | Con caché |
|---|---|---|
| Primera carga | 8.17 s | 4.67 s |
| Cambio de filtro 1 | 2.80 s | 0.34 s |
| Cambio de filtro 2 | 2.70 s | 0.28 s |
| Cambio de filtro 3 | 2.62 s | 0.32 s |
| Cambio de filtro 4 | 2.52 s | 0.29 s |
| Cambio de filtro 5 | 2.39 s | 0.29 s |
| Cambio de filtro 6 | 2.51 s | 0.30 s |
| Promedio al mover el filtro | 2.59 s | 0.30 s |

**Conclusión:** Nos dimos cuenta de que sin caché se vuelven a cargar los datos cada vez que movemos un filtro. Con caché se reutilizan los datos que ya se habían cargado, lo que redujo aproximadamente un 88.3% el tiempo de respuesta.


# Laboratorio 11 · Bitácora de comparación

## 1. ¿Qué les resultó más fácil en Dash que en Streamlit?

En Dash fue más fácil acomodar los elementos del tablero, ya que podemos controlar mejor el tamaño de las tarjetas, los espacios y la distribución de las gráficas.

## 2. ¿Qué les resultó más difícil o más lento?

En Dash se necesita escribir más código para hacer lo mismo que en Streamlit. También hay que tener más cuidado con los paréntesis, los corchetes y los estilos.

## 3. ¿Hay algo de su wireframe original que en Streamlit no pudieron construir y en Dash sí?

Pudimos construir las cuatro pantallas en ambos frameworks, pero en Dash tuvimos más libertad para acomodar los elementos y controlar su apariencia.

## 4. Con lo visto hasta hoy, ¿con cuál se inclinan? ¿Por qué?

Por el momento nos inclinamos por Streamlit porque es más fácil de utilizar y podemos construir un tablero funcional con menos código. Aunque Dash nos permite personalizar más el diseño, todavía nos falta probar los callbacks para tomar una decisión final.


# Laboratorio 12 · Callbacks

## Parte A.3 · Romper las tres reglas a propósito

### 1. Cambiar color por colores en el Input

La aplicación abrió, pero apareció el error "ID not found in layout". Esto pasó porque el identificador colores no existe en el layout y por eso no se mostró el texto del color seleccionado.

### 2. Agregar un segundo Output

Aparecieron los errores "A nonexistent object was used in an Output" e "ID not found in layout". Esto ocurrió porque agregamos una salida llamada salida2 que no existe en la aplicación.

### 3. Cambiar value por options en el Input

No apareció ningún error, pero ahora se mostraban los tres colores disponibles en una lista. Aunque seleccionáramos otro color, el texto seguía siendo el mismo porque options recibe todas las opciones y no el valor seleccionado.


## Parte D.1 · Cierre de la bitácora de comparación

### 1. ¿En cuál de las dos escribieron menos código para el mismo resultado?

En Streamlit, porque podemos crear los filtros, indicadores, gráficas y tablas de una manera más sencilla, sin tener que definir tantos componentes y callbacks.

### 2. ¿En cuál entendieron mejor por qué pasaban las cosas?

En Dash, porque con los callbacks podemos identificar qué elemento recibe la información y cuáles se actualizan cuando cambiamos un filtro.

### 3. ¿Qué les dio más problemas en Streamlit? ¿Y en Dash?

En Streamlit nos costó entender por qué se ejecutaba nuevamente todo el código y cómo funcionaba el caché. En Dash fue más complicado entender la conexión entre los Input y Output, además de los errores que aparecen cuando los identificadores no coinciden.

### 4. Pensando en cómo va a crecer su plataforma, ¿con cuál se quedan y por qué?

Nos quedamos con Streamlit porque nuestro proyecto de LeadSales se enfoca principalmente en analizar datos mediante indicadores, filtros, gráficas y tablas. Podemos desarrollar estas funciones con menos código y facilitar que todos los integrantes del equipo puedan hacer modificaciones. Aunque Dash permite personalizar más el diseño, consideramos que Streamlit cubre nuestras necesidades actuales.
