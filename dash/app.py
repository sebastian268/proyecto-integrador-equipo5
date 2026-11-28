from pathlib import Path
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, dash_table

# Estilos reutilizables
FONDO = "#F4F6F9"
TINTA = "#14285C"
ESTILO_PAGINA = {"fontFamily": "Arial, sans-serif", "backgroundColor": FONDO,
                 "padding": "24px", "minHeight": "100vh"}
ESTILO_FILA = {"display": "flex", "gap": "16px", "marginBottom": "16px", "flexWrap": "wrap"}
ESTILO_TARJETA = {"flex": "1", "minWidth": "0", "backgroundColor": "white",
                  "borderRadius": "8px", "padding": "16px", "marginBottom": "16px"}

# Los mismos archivos del laboratorio 10
RUTA = Path(__file__).parent.parent / "datos"
datos = pd.read_csv(RUTA / "tickets_tiempos.csv", parse_dates=["abierto_utc", "primera_respuesta_persona_utc", "cierre_utc"])
cuentas = pd.read_csv(RUTA / "perfil_cuentas.csv", parse_dates=["fecha_inicio"])
panel = pd.read_csv(RUTA / "panel_mensual.csv")
datos = datos.merge(cuentas[["account_id", "plan", "segmento", "estado", "antiguedad_dias"]], on="account_id", how="left", validate="many_to_one")
datos["Mes"] = datos["abierto_utc"].dt.strftime("%Y-%m")
datos["Sin cierre"] = datos["cierre_utc"].isna()
datos["Sin respuesta humana"] = datos["primera_respuesta_persona_utc"].isna()
datos["Estado del ticket"] = datos["Sin cierre"].map({True: "Sin cierre registrado", False: "Con cierre registrado"})
meses = sorted(datos["Mes"].dropna().unique())
planes = sorted(datos["plan"].dropna().unique())
segmentos = sorted(datos["segmento"].dropna().unique())

# En esta sesión los datos no cambian al mover los filtros
por_mes = datos.groupby("Mes", as_index=False)["ticket_id"].count().rename(columns={"ticket_id": "Tickets"})
por_estado = datos.groupby("Estado del ticket", as_index=False)["ticket_id"].count().rename(columns={"ticket_id": "Tickets"})
por_estado["Porcentaje"] = (por_estado["Tickets"] / len(datos) * 100).round(1)
por_cuenta = datos.groupby(["account_id", "plan"], as_index=False).agg(Tickets=("ticket_id", "count"), Sin_cierre=("Sin cierre", "sum")).sort_values("Tickets", ascending=False)
por_plan = datos.groupby("plan", as_index=False)["ticket_id"].count().rename(columns={"ticket_id": "Tickets", "plan": "Plan"})
fig_linea = px.line(por_mes, x="Mes", y="Tickets", markers=True, title="Evolución mensual de tickets")
fig_estado = px.bar(por_estado, x="Tickets", y="Estado del ticket", orientation="h", text="Tickets", title="Incidencias por estado")
fig_plan = px.bar(por_plan, x="Plan", y="Tickets", title="Tickets por plan")

# Funciones para reutilizar los componentes del árbol

def tarjeta(titulo, valor, id=None):
    return html.Div([html.Div(titulo, style={"fontSize": "14px"}),
                     html.Div(str(valor), id=id, style={"fontSize": "26px", "fontWeight": "600", "color": TINTA})],
                    style=ESTILO_TARJETA) if id else html.Div([html.Div(titulo), html.Div(str(valor), style={"fontSize": "26px", "color": TINTA})], style=ESTILO_TARJETA)


def bloque(hijos):
    return html.Div(hijos, style=ESTILO_TARJETA)


def tabla(df, id):
    # Convertir fechas y valores faltantes para que se vean bien en Dash
    df = df.astype(object).where(df.notna(), "")
    for col in df.columns:
        df[col] = df[col].map(lambda x: str(x) if isinstance(x, pd.Timestamp) else x)
    return dash_table.DataTable(id=id, columns=[{"name": c, "id": c} for c in df.columns],
                                data=df.to_dict("records"), page_size=8,
                                style_table={"overflowX": "auto"},
                                style_cell={"textAlign": "left", "padding": "8px", "fontFamily": "Arial", "fontSize": "13px"},
                                style_header={"backgroundColor": FONDO, "fontWeight": "bold"})


def filtro(titulo, id, opciones):
    return html.Div([html.Label(titulo), dcc.Dropdown(id=id, options=opciones, value=opciones, multi=True)], style={"marginBottom": "16px"})


# Pantalla 1: Inicio
inicio = html.Div([
    html.H2("Inicio"),
    html.Div([tarjeta("Tickets de soporte", len(datos), "kpi-tickets"),
              tarjeta("Cuentas con incidencias", datos["account_id"].nunique(), "kpi-cuentas"),
              tarjeta("Tickets sin cierre registrado", int(datos["Sin cierre"].sum()), "kpi-sin-cierre"),
              tarjeta("Sin respuesta humana registrada", int(datos["Sin respuesta humana"].sum()), "kpi-sin-respuesta")], style=ESTILO_FILA),
    bloque(dcc.Graph(id="grafica-mes", figure=fig_linea)),
    html.Div([bloque(dcc.Graph(id="grafica-estado", figure=fig_estado)),
              bloque([html.H3("Cuentas con más tickets"), tabla(por_cuenta[["account_id", "plan", "Tickets"]].head(5).rename(columns={"account_id": "Cuenta", "plan": "Plan"}), "tabla-cuentas")])], style=ESTILO_FILA),
    bloque(dcc.Graph(id="grafica-plan", figure=fig_plan)),
    html.Details([html.Summary("Datos de la evolución mensual"), tabla(por_mes, "tabla-mes")])
])

# Pantalla 2: Análisis de incidencias
incidencias = html.Div([
    html.H2("Análisis de incidencias"),
    html.Div([tarjeta("Cuentas con tickets recurrentes", int((por_cuenta["Tickets"] >= 2).sum()), "kpi-recurrentes"),
              tarjeta("Tickets sin respuesta humana registrada", int(datos["Sin respuesta humana"].sum()), "kpi-incidencias-respuesta")], style=ESTILO_FILA),
    html.P("Recurrente = dos o más tickets en el periodo; no implica que sean del mismo problema."),
    bloque([html.H3("Tabla de incidencias por estado"), tabla(por_estado, "tabla-estado")]),
    bloque([html.H3("Detalle de tickets"), tabla(datos[["ticket_id", "account_id", "abierto_utc", "Estado del ticket"]], "tabla-tickets")]),
    html.P("El CSV no contiene categoría, sentimiento ni escalamiento.")
])

# Pantalla 3: Vista de cuenta (ejemplo fijo hasta el laboratorio 12)
opciones_cuenta = sorted(datos["account_id"].unique())
cuenta = opciones_cuenta[0]
historial = datos[datos["account_id"] == cuenta]
perfil = historial.iloc[0]
actividad = panel[panel["account_id"] == cuenta].sort_values("mes")
fig_dias = px.line(actividad, x="mes", y="dias_activos", markers=True, title="Días activos")
fig_mensajes = px.line(actividad, x="mes", y="n_mensajes", markers=True, title="Mensajes")
vista = html.Div([
    html.H2("Vista de cuenta"),
    html.Label("Cuenta"), dcc.Dropdown(id="filtro-cuenta", options=opciones_cuenta, value=cuenta, clearable=False),
    html.P("Vista fija de " + cuenta + " en esta sesión.", id="cuenta-mostrada"),
    html.Div([bloque([html.H3("Datos de la cuenta"), html.Div([html.P("Plan: " + str(perfil["plan"])), html.P("Segmento: " + str(perfil["segmento"])), html.P("Estado: " + str(perfil["estado"])), html.P("Antigüedad en días: " + str(perfil["antiguedad_dias"]))], id="perfil-cuenta")]),
              bloque([html.H3("Indicadores de soporte"), html.Div([html.P("Tickets: " + str(len(historial))), html.P("Sin cierre registrado: " + str(int(historial["Sin cierre"].sum()))), html.P("Sin respuesta humana registrada: " + str(int(historial["Sin respuesta humana"].sum())))], id="soporte-cuenta")])], style=ESTILO_FILA),
    bloque([html.H3("Actividad en el CRM"), dcc.Graph(id="grafica-dias", figure=fig_dias), dcc.Graph(id="grafica-mensajes", figure=fig_mensajes)]),
    bloque([html.H3("Historial de tickets"), tabla(historial[["ticket_id", "abierto_utc", "cierre_utc", "Estado del ticket"]], "tabla-historial")])
])

# Pantalla 4: Alertas y priorización (reglas de ejemplo del Lab 10)
alertas = por_cuenta[(por_cuenta["Tickets"] >= 2) | (por_cuenta["Sin_cierre"] > 0)].copy()
alertas["Prioridad"] = "Media"
alertas.loc[(alertas["Tickets"] >= 2) & (alertas["Sin_cierre"] > 0), "Prioridad"] = "Alta"
alertas["Señales"] = "Tickets recurrentes"
alertas.loc[alertas["Sin_cierre"] > 0, "Señales"] = "Ticket sin cierre"
alertas.loc[(alertas["Tickets"] >= 2) & (alertas["Sin_cierre"] > 0), "Señales"] = "Recurrentes y sin cierre"
alertas = alertas.sort_values(["Prioridad", "Tickets"], ascending=[True, False])
priorizacion = html.Div([
    html.H2("Alertas y priorización"),
    html.Div([tarjeta("Cuentas con alerta", len(alertas), "kpi-alertas"), tarjeta("Alta prioridad", int((alertas["Prioridad"] == "Alta").sum()), "kpi-prioridad")], style=ESTILO_FILA),
    bloque([html.H3("Tabla de cuentas priorizadas"), tabla(alertas.rename(columns={"account_id": "Cuenta", "plan": "Plan", "Sin_cierre": "Sin cierre"}), "tabla-alertas")]),
    html.Div([bloque([html.H3("Razón de la alerta"), html.P("Dos o más tickets o al menos un ticket sin cierre. Prioridad alta si cumple ambas condiciones.")]),
              bloque([html.H3("Acción sugerida"), html.P("Revisar la cuenta, contactar o monitorear.")])], style=ESTILO_FILA),
    html.P("Reglas de ejemplo para el laboratorio; no son alertas oficiales de LeadSales.")
])

# Árbol de componentes. Los filtros tienen id para el siguiente laboratorio.
app = Dash(__name__)
app.title = "LeadSales - Soporte"
app.layout = html.Div([
    html.H1("LeadSales - Soporte", style={"color": TINTA}),
    html.P("Laboratorio 11 · Los filtros todavía no modifican los datos."),
    html.Div([
        html.Div([html.H3("Filtros"), filtro("Periodo (meses)", "filtro-periodo", meses),
                  filtro("Plan", "filtro-plan", planes), filtro("Segmento", "filtro-segmento", segmentos)],
                 style={**ESTILO_TARJETA, "flex": "0 0 230px"}),
        html.Div(dcc.Tabs(id="pantalla", value="inicio", children=[
            dcc.Tab(label="Inicio", value="inicio", children=inicio),
            dcc.Tab(label="Análisis de incidencias", value="incidencias", children=incidencias),
            dcc.Tab(label="Vista de cuenta", value="cuenta", children=vista),
            dcc.Tab(label="Alertas y priorización", value="alertas", children=priorizacion)
        ]), style={"flex": "1", "minWidth": "0"})
    ], style={**ESTILO_FILA, "alignItems": "flex-start", "flexWrap": "nowrap"})
], style=ESTILO_PAGINA)

if __name__ == "__main__":
    app.run(debug=True, port=8050)
