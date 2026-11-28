# Decisión de framework

**Equipo:** Equipo 5 · La Estrella Roja de Querétaro
**Socio formador:** LeadSales (reto Churn Engine)
**Qué tiene que lograr la plataforma:** que el equipo KAM de LeadSales pueda consultar los tickets de soporte, detectar cuentas con incidencias y priorizar el seguimiento de cuentas con señales de fricción, como apoyo a la retención.

## 1. Matriz de decisión

Peso del 1 al 3, calificación del 1 al 5, puntaje = peso × calificación.

| Criterio | Peso | Streamlit (cal.) | Streamlit (pts) | Dash (cal.) | Dash (pts) | En qué nos basamos |
|---|---|---|---|---|---|---|
| Velocidad de construcción | 3 | 5 | 15 | 3 | 9 | En el Lab 9 construimos el tablero en Streamlit; en Dash primero hicimos el layout (Lab 11) y después conectamos los filtros (Lab 12). |
| Control del layout | 2 | 3 | 6 | 5 | 10 | Con flex en Dash las proporciones quedaron más parecidas al wireframe; en Streamlit dependemos de `st.columns` y `st.tabs`. |
| Perfil del equipo | 3 | 5 | 15 | 3 | 9 | En Streamlit el tablero se entiende con menos código; en Dash tuvimos que revisar el orden de los callbacks y los identificadores de los componentes. |
| Interactividad | 2 | 3 | 6 | 5 | 10 | Nuestro wireframe pide filtros que recalculan todo, y eso lo hacen bien los dos. Dash gana si quisiéramos clic en una gráfica para filtrar otra. |
| Mantenimiento | 2 | 4 | 8 | 3 | 6 | El script de Streamlit se lee de arriba abajo; en Dash hay que entender el layout y el callback por separado. |
| **Total** | | | **50** | | **44** | |

## 2. Framework elegido

**Streamlit**, con 6 puntos de diferencia.

**Por qué:** la diferencia viene de velocidad y perfil del equipo, que son los dos criterios con más peso porque nos quedan pocas semanas y no todos programamos igual de cómodos. Dash ganó en layout e interactividad, pero nuestro tablero se basa en filtros que recalculan indicadores y gráficas, y eso ya lo resolvimos en Streamlit con menos código. También pesó que cualquiera del equipo pueda entrarle al código si quien lo escribe no puede la semana de la entrega.

**Qué sacrificamos:** el control fino del layout y la facilidad de conectar clics de una gráfica con otros componentes. Lo compensamos acomodando el wireframe con `st.columns`, `st.tabs` y `st.expander`, y usando filtros en la barra lateral en lugar de clics sobre las gráficas.

## 3. Hallazgos del perfil de datos

1. **Volumen y periodo:** son nueve archivos. `tickets_tiempos.csv` tiene 13,535 tickets de 2,360 cuentas; `perfil_cuentas.csv` tiene 3,526 filas y `panel_mensual.csv` tiene 23,226. Los tickets abarcan del 1 de marzo al 31 de octubre de 2026 y el panel cubre esos ocho meses. Ampliamos el periodo original del wireframe para incluir los datos disponibles.
2. **Vacíos:** hay 1,968 tickets (14.5%) sin fecha de cierre y 2,207 (16.3%) sin fecha de primera respuesta humana. Los mostramos como registros faltantes, no como prueba de que el problema siga abierto o no haya sido atendido.
3. **Datos que faltan:** en `tickets_tiempos.csv` no están la categoría de la incidencia, el sentimiento ni el escalamiento. Adaptamos esas partes del wireframe a los estados de cierre y la respuesta humana registrada. La recurrencia se define como dos o más tickets en el periodo y no implica que sean del mismo problema. Las prioridades son reglas propuestas, no alertas oficiales ni predicciones de churn.

## 4. Reparto del trabajo de esta semana

Propuesta basada en los integrantes del documento del equipo; confirmar la distribución antes de entregar.

| Integrante | Tarea concreta |
|---|---|
| Jorge Esteban Osuna Álvarez | Revisar la gráfica mensual de tickets y su correspondencia con el wireframe. |
| Omar López Robles | Validar la tabla de cuentas priorizadas y los criterios de alerta. |
| Sebastián Acosta Marín | Revisar las columnas de actividad mensual y validar los indicadores de soporte. |
| Santiago Castellanos Saavedra | Integrar la aplicación, comprobar los filtros, limpiar el repositorio y documentar cómo ejecutarla. |

## 5. Unión de archivos

- **Columna llave:** `account_id`, presente en los nueve archivos. En `perfil_cuentas.csv` es única (3,526 cuentas sin identificadores vacíos).
- **Filas antes del merge:** 13,535 tickets. **Filas después:** 13,535 tickets. Todos tienen un perfil asociado.
- Dentro de `cargar()` hacemos un `left merge` de los tickets con el perfil y usamos `validate="many_to_one"` para evitar duplicados. El panel mensual se consulta aparte por cuenta y mes, porque unirlo solamente por cuenta multiplicaría los tickets.
- El filtro de plan tiene cuatro valores; también usamos periodo y segmento. Los tres indicadores de Inicio son tickets de soporte, cuentas con incidencias y tickets sin cierre registrado. Las gráficas y tablas conservan la estructura del wireframe.

El perfil completo se genera ejecutando `python perfilar_datos.py` desde la raíz.
