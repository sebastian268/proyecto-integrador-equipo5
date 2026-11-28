from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="LeadSales - Soporte", layout="wide")
RUTA = Path(__file__).parent.parent / "datos"

# Lectura de datos con caché
@st.cache_data
def cargar(ruta):
    tickets = pd.read_csv(ruta / "tickets_tiempos.csv", parse_dates=["abierto_utc", "primera_respuesta_persona_utc", "cierre_utc"])
    cuentas = pd.read_csv(ruta / "perfil_cuentas.csv", parse_dates=["fecha_inicio"])
    panel = pd.read_csv(ruta / "panel_mensual.csv")
    filas_antes = len(tickets)
    tickets = tickets.merge(cuentas[["account_id", "plan", "segmento", "estado", "antiguedad_dias"]], on="account_id", how="left", validate="many_to_one")
    print("Tickets antes y después de unir:", filas_antes, "→", len(tickets))
    tickets["Mes"] = tickets["abierto_utc"].dt.strftime("%Y-%m")
    tickets["Sin cierre"] = tickets["cierre_utc"].isna()
    tickets["Sin respuesta humana"] = tickets["primera_respuesta_persona_utc"].isna()
    tickets["Estado del ticket"] = tickets["Sin cierre"].map({True: "Sin cierre registrado", False: "Con cierre registrado"})
    return tickets, panel

try:
    datos, panel = cargar(RUTA)
except FileNotFoundError:
    st.error("Faltan archivos en datos/: tickets_tiempos.csv, perfil_cuentas.csv o panel_mensual.csv.")
    st.stop()

# Menú y filtros: las opciones salen de los CSV
with st.sidebar:
    st.header("Menú")
    pagina = st.radio("Pantalla", ["Inicio", "Análisis de incidencias", "Vista de cuenta", "Alertas y priorización"])
    st.header("Filtros")
    meses = sorted(datos["Mes"].dropna().unique())
    planes = sorted(datos["plan"].dropna().unique())
    segmentos = sorted(datos["segmento"].dropna().unique())
    periodo = st.multiselect("Periodo (meses)", meses, default=meses)
    plan = st.multiselect("Plan", planes, default=planes)
    segmento = st.multiselect("Segmento", segmentos, default=segmentos)

# Un solo filtro principal para todo el tablero
filtrados = datos[(datos["Mes"].isin(periodo)) & (datos["plan"].isin(plan)) & (datos["segmento"].isin(segmento))]
st.title(pagina)
st.caption("LeadSales · Identifica cuentas que necesitan seguimiento y prioriza la atención de soporte. Tickets abiertos de los meses seleccionados; plan y segmento según el perfil de cuenta.")
if filtrados.empty:
    st.warning("No hay datos con esos filtros. Amplía la selección.")
    st.stop()

st.caption("LeadSales · Tickets abiertos en los meses seleccionados. Plan y segmento según el perfil de cuenta.")

# Resúmenes calculados con los tickets filtrados
por_mes = filtrados.groupby("Mes", as_index=False)["ticket_id"].count().rename(columns={"ticket_id": "Tickets"})
por_estado = filtrados.groupby("Estado del ticket", as_index=False)["ticket_id"].count().rename(columns={"ticket_id": "Tickets"})
por_estado["Porcentaje"] = (por_estado["Tickets"] / len(filtrados) * 100).round(1)
por_cuenta = filtrados.groupby(["account_id", "plan"], as_index=False).agg(Tickets=("ticket_id", "count"), Sin_cierre=("Sin cierre", "sum"))
por_cuenta = por_cuenta.sort_values("Tickets", ascending=False)

if pagina == "Inicio":
    c1, c2, c3 = st.columns(3)
    c1.metric("Tickets de soporte", len(filtrados))
    c2.metric("Cuentas con incidencias", filtrados["account_id"].nunique())
    c3.metric("Tickets sin cierre registrado", int(filtrados["Sin cierre"].sum()))
    st.plotly_chart(px.line(por_mes, x="Mes", y="Tickets", markers=True, title="Evolución mensual de tickets"), use_container_width=True)
    izq, der = st.columns(2)
    with izq:
        st.subheader("Incidencias por estado")
        st.plotly_chart(px.bar(por_estado, x="Tickets", y="Estado del ticket", orientation="h", text="Tickets"), use_container_width=True)
    with der:
        st.subheader("Cuentas con más tickets")
        st.dataframe(por_cuenta[["account_id", "plan", "Tickets"]].head(5).rename(columns={"account_id": "Cuenta", "plan": "Plan"}), hide_index=True)
    por_plan = filtrados.groupby("plan", as_index=False)["ticket_id"].count().rename(columns={"plan": "Plan", "ticket_id": "Tickets"})
    st.plotly_chart(px.bar(por_plan, x="Plan", y="Tickets", title="Tickets por plan"), use_container_width=True)
    with st.expander("Datos de la evolución mensual"):
        st.dataframe(por_mes, hide_index=True)

elif pagina == "Análisis de incidencias":
    c1, c2 = st.columns(2)
    c1.metric("Cuentas con tickets recurrentes", int((por_cuenta["Tickets"] >= 2).sum()))
    c2.metric("Tickets sin respuesta humana registrada", int(filtrados["Sin respuesta humana"].sum()))
    st.caption("Recurrente = dos o más tickets en el periodo; no implica que sean del mismo problema.")
    st.subheader("Tabla de incidencias por estado")
    st.dataframe(por_estado, hide_index=True)
    st.subheader("Detalle de tickets")
    st.dataframe(filtrados[["ticket_id", "account_id", "abierto_utc", "Estado del ticket"]], hide_index=True)
    st.caption("El CSV no contiene categoría, sentimiento ni escalamiento.")

elif pagina == "Vista de cuenta":
    cuenta = st.selectbox("Cuenta", sorted(filtrados["account_id"].unique()))
    historial = filtrados[filtrados["account_id"] == cuenta]
    perfil = historial.iloc[0]
    izq, der = st.columns(2)
    with izq:
        st.subheader("Datos de la cuenta")
        st.write("Plan:", perfil["plan"])
        st.write("Segmento:", perfil["segmento"])
        st.write("Estado:", perfil["estado"])
        st.write("Antigüedad en días:", perfil["antiguedad_dias"])
    with der:
        st.subheader("Indicadores de soporte")
        st.write("Tickets:", len(historial))
        st.write("Sin cierre registrado:", int(historial["Sin cierre"].sum()))
        st.write("Sin respuesta humana registrada:", int(historial["Sin respuesta humana"].sum()))
    actividad = panel[(panel["account_id"] == cuenta) & (panel["mes"].isin(periodo))].sort_values("mes")
    st.subheader("Actividad en el CRM")
    if actividad.empty:
        st.info("No hay actividad mensual registrada para esta selección.")
    else:
        st.plotly_chart(px.line(actividad, x="mes", y="dias_activos", markers=True, title="Días activos"), use_container_width=True)
        st.plotly_chart(px.line(actividad, x="mes", y="n_mensajes", markers=True, title="Mensajes"), use_container_width=True)
    st.subheader("Historial de tickets")
    st.dataframe(historial[["ticket_id", "abierto_utc", "cierre_utc", "Estado del ticket"]], hide_index=True)

else:
    alertas = por_cuenta[(por_cuenta["Tickets"] >= 2) | (por_cuenta["Sin_cierre"] > 0)].copy()
    alertas["Prioridad"] = "Media"
    alertas.loc[(alertas["Tickets"] >= 2) & (alertas["Sin_cierre"] > 0), "Prioridad"] = "Alta"
    alertas["Señales"] = "Tickets recurrentes"
    alertas.loc[alertas["Sin_cierre"] > 0, "Señales"] = "Ticket sin cierre"
    alertas.loc[(alertas["Tickets"] >= 2) & (alertas["Sin_cierre"] > 0), "Señales"] = "Recurrentes y sin cierre"
    alertas = alertas.sort_values(["Prioridad", "Tickets"], ascending=[True, False])
    c1, c2 = st.columns(2)
    c1.metric("Cuentas con alerta", len(alertas))
    c2.metric("Alta prioridad", int((alertas["Prioridad"] == "Alta").sum()))
    st.subheader("Tabla de cuentas priorizadas")
    st.dataframe(alertas.rename(columns={"account_id": "Cuenta", "plan": "Plan", "Sin_cierre": "Sin cierre"}), hide_index=True)
    izq, der = st.columns(2)
    with izq:
        st.subheader("Razón de la alerta")
        st.write("Dos o más tickets o al menos un ticket sin cierre registrado. Alta si cumple ambas condiciones.")
    with der:
        st.subheader("Acción sugerida")
        st.write("Revisar la cuenta, contactar o monitorear.")
    st.caption("Reglas de ejemplo para el laboratorio; no son alertas oficiales de LeadSales.")
