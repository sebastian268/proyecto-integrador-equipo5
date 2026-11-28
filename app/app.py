import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Tablero de soporte", layout="wide")

# Datos inventados para el laboratorio 9
mensual = pd.DataFrame({
    "Mes": ["Mar", "Abr", "May", "Jun", "Jul", "Ago"],
    "Tickets": [110, 125, 118, 146, 152, 149]
})
categorias = pd.DataFrame({
    "Categoría": ["Acceso", "Errores", "Facturación", "Configuración", "Otros"],
    "Tickets": [240, 200, 155, 120, 85]
})
categorias["Porcentaje"] = (categorias["Tickets"] / 800 * 100).round(1)
cuentas = pd.DataFrame({
    "Cuenta": ["Cuenta 01", "Cuenta 02", "Cuenta 03", "Cuenta 04", "Cuenta 05"],
    "Plan": ["Pro", "Enterprise", "Básico", "Pro", "Enterprise"],
    "Tickets": [95, 82, 76, 63, 51]
})
tickets = pd.DataFrame({
    "Fecha": ["05/08/2026", "12/08/2026", "20/08/2026"],
    "Categoría": ["Acceso", "Errores", "Facturación"],
    "Título": ["Problema de acceso", "Error en el CRM", "Duda de facturación"],
    "Sentimiento": ["Negativo", "Negativo", "Neutral"],
    "Resolución": ["Escalado", "Pendiente", "Resuelto"]
})

# Menú y filtros (todavía no modifican los datos)
with st.sidebar:
    st.header("Menú")
    pagina = st.radio("Pantalla", ["Inicio", "Análisis de incidencias", "Vista de cuenta", "Alertas y priorización"])
    st.header("Filtros")
    periodo = st.selectbox("Periodo", ["Marzo - agosto 2026", "Agosto 2026"])
    plan = st.selectbox("Plan", ["Todos", "Básico", "Pro", "Enterprise"])
    segmento = st.selectbox("Segmento", ["Todos", "Pequeña empresa", "Mediana empresa", "Grande"])

if pagina == "Inicio":
    st.title("Inicio")
    c1, c2, c3 = st.columns(3)
    c1.metric("Tickets de soporte", 800)
    c2.metric("Cuentas con incidencias", 125)
    c3.metric("Tickets sin resolución aparente", 90)

    figura = px.line(mensual, x="Mes", y="Tickets", markers=True, title="Evolución mensual de tickets")
    st.plotly_chart(figura)

    izquierda, derecha = st.columns(2)
    with izquierda:
        st.subheader("Incidencias por categoría")
        barras = px.bar(categorias, x="Tickets", y="Categoría", orientation="h", text="Tickets")
        st.plotly_chart(barras)
    with derecha:
        st.subheader("Cuentas con más tickets")
        st.dataframe(cuentas, hide_index=True)

    with st.expander("Datos de la evolución mensual"):
        st.dataframe(mensual, hide_index=True)

elif pagina == "Análisis de incidencias":
    st.title("Análisis de incidencias")
    c1, c2 = st.columns(2)
    c1.metric("Incidencias recurrentes", 45)
    c2.metric("Tickets escalados", 30)
    st.subheader("Tabla de incidencias por categoría")
    st.dataframe(categorias, hide_index=True)
    st.subheader("Detalle de tickets")
    st.dataframe(tickets[["Título", "Sentimiento", "Resolución"]], hide_index=True)

elif pagina == "Vista de cuenta":
    st.title("Vista de cuenta")
    st.selectbox("Cuenta", cuentas["Cuenta"])
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Datos de la cuenta")
        st.write("Plan: Pro")
        st.write("Segmento: Mediana empresa")
        st.write("Estado: Activa")
        st.write("Antigüedad: 12 meses")
    with c2:
        st.subheader("Indicadores de soporte")
        st.write("Tickets: 95")
        st.write("Escalados: 8")
        st.write("Sentimiento predominante: Negativo")
    actividad = pd.DataFrame({
        "Mes": mensual["Mes"],
        "Días activos": [20, 22, 18, 15, 12, 10],
        "Mensajes": [35, 38, 32, 28, 25, 20]
    })
    st.plotly_chart(px.line(actividad, x="Mes", y=["Días activos", "Mensajes"], markers=True, title="Actividad en el CRM"))
    st.subheader("Historial de tickets")
    st.dataframe(tickets[["Fecha", "Categoría", "Título", "Resolución"]], hide_index=True)

else:
    st.title("Alertas y priorización")
    c1, c2 = st.columns(2)
    c1.metric("Cuentas con alerta", 25)
    c2.metric("Alta prioridad", 8)
    alertas = pd.DataFrame({
        "Cuenta": ["Cuenta 01", "Cuenta 02", "Cuenta 03"],
        "Plan": ["Pro", "Enterprise", "Básico"],
        "Señales": ["Incidencias repetidas", "Escalamiento", "Caída de actividad"],
        "Prioridad": ["Alta", "Alta", "Media"]
    })
    st.subheader("Tabla de cuentas priorizadas")
    st.dataframe(alertas, hide_index=True)
    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Razón de la alerta")
        st.write("Incidencias repetidas, escalamiento o caída de actividad.")
    with c2:
        st.subheader("Acción sugerida")
        st.write("Revisar la cuenta, contactar o monitorear.")
