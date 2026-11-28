from pathlib import Path
import pandas as pd
import plotly.express as px
from dash import Dash, Input, Output, dcc, html, dash_table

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

# Funciones para reutilizar los componentes

def tarjeta(titulo, id_valor):
    return html.Div([html.Div(titulo, style={"fontSize": "14px"}),
                     html.Div(id=id_valor, style={"fontSize": "26px", "fontWeight": "600", "color": TINTA})],
                    style=ESTILO_TARJETA)


def bloque(hijos):
    return html.Div(hijos, style=ESTILO_TARJETA)


def registros(df):
    df = df.astype(object).where(df.notna(), "")
    for col in df.columns:
        df[col] = df[col].map(lambda x: str(x) if isinstance(x, pd.Timestamp) else x)
    return df.to_dict("records")


def tabla(columnas, id):
    return dash_table.DataTable(id=id, columns=[{"name": c, "id": c} for c in columnas],
                                data=[], page_size=8,
                                style_table={"overflowX": "auto"},
                                style_cell={"textAlign": "left", "padding": "8px", "fontFamily": "Arial", "fontSize": "13px"},
                                style_header={"backgroundColor": FONDO, "fontWeight": "bold"})


def filtro(titulo, id, opciones):
    return html.Div([html.Label(titulo), dcc.Dropdown(id=id, options=opciones, value=opciones, multi=True)], style={"marginBottom": "16px"})


# Pantalla 1: Inicio
inicio = html.Div([
    html.H2("Inicio"),
    html.Div([tarjeta("Tickets de soporte", "kpi-tickets"),
              tarjeta("Cuentas con incidencias", "kpi-cuentas"),
              tarjeta("Tickets sin cierre registrado", "kpi-sin-cierre"),
              tarjeta("Sin respuesta humana registrada", "kpi-sin-respuesta")], style=ESTILO_FILA),
    bloque(dcc.Graph(id="grafica-mes")),
    html.Div([bloque(dcc.Graph(id="grafica-estado")),
              bloque([html.H3("Cuentas con más tickets"), tabla(["Cuenta", "Plan", "Tickets"], "tabla-cuentas")])], style=ESTILO_FILA),
    bloque(dcc.Graph(id="grafica-plan")),
    html.Details([html.Summary("Datos de la evolución mensual"), tabla(["Mes", "Tickets"], "tabla-mes")])
], id="pagina-inicio")

# Pantalla 2: Análisis de incidencias
incidencias = html.Div([
    html.H2("Análisis de incidencias"),
    html.Div([tarjeta("Cuentas con tickets recurrentes", "kpi-recurrentes"),
              tarjeta("Tickets sin respuesta humana registrada", "kpi-incidencias-respuesta")], style=ESTILO_FILA),
    html.P("Recurrente = dos o más tickets en el periodo; no implica que sean del mismo problema."),
    bloque([html.H3("Tabla de incidencias por estado"), tabla(["Estado del ticket", "Tickets", "Porcentaje"], "tabla-estado")]),
    bloque([html.H3("Detalle de tickets"), tabla(["ticket_id", "account_id", "abierto_utc", "Estado del ticket"], "tabla-tickets")]),
    html.P("El CSV no contiene categoría, sentimiento ni escalamiento.")
], id="pagina-incidencias", style={"display": "none"})

# Pantalla 3: Vista de cuenta
opciones_cuenta = sorted(datos["account_id"].unique())
vista = html.Div([
    html.H2("Vista de cuenta"),
    html.Label("Cuenta"), dcc.Dropdown(id="filtro-cuenta", options=opciones_cuenta, value=opciones_cuenta[0], clearable=False),
    html.P(id="cuenta-mostrada"),
    html.Div([bloque([html.H3("Datos de la cuenta"), html.Div(id="perfil-cuenta")]),
              bloque([html.H3("Indicadores de soporte"), html.Div(id="soporte-cuenta")])], style=ESTILO_FILA),
    bloque([html.H3("Actividad en el CRM"), dcc.Graph(id="grafica-dias"), dcc.Graph(id="grafica-mensajes")]),
    bloque([html.H3("Historial de tickets"), tabla(["ticket_id", "abierto_utc", "cierre_utc", "Estado del ticket"], "tabla-historial")])
], id="pagina-cuenta", style={"display": "none"})

# Pantalla 4: Alertas y priorización
priorizacion = html.Div([
    html.H2("Alertas y priorización"),
    html.Div([tarjeta("Cuentas con alerta", "kpi-alertas"), tarjeta("Alta prioridad", "kpi-prioridad")], style=ESTILO_FILA),
    bloque([html.H3("Tabla de cuentas priorizadas"), tabla(["Cuenta", "Plan", "Tickets", "Sin cierre", "Prioridad", "Señales"], "tabla-alertas")]),
    html.Div([bloque([html.H3("Razón de la alerta"), html.P("Dos o más tickets o al menos un ticket sin cierre. Prioridad alta si cumple ambas condiciones.")]),
              bloque([html.H3("Acción sugerida"), html.P("Revisar la cuenta, contactar o monitorear.")])], style=ESTILO_FILA),
    html.P("Reglas de ejemplo para el laboratorio; no son alertas oficiales de LeadSales.")
], id="pagina-alertas", style={"display": "none"})

app = Dash(__name__)
app.title = "LeadSales - Soporte"
app.layout = html.Div([
    html.H1("LeadSales - Soporte", style={"color": TINTA}),
    html.P("Laboratorio 12 · Los filtros actualizan los datos mediante un callback."),
    html.Div([
        html.Div([html.H3("Filtros"), filtro("Periodo (meses)", "filtro-periodo", meses),
                  filtro("Plan", "filtro-plan", planes), filtro("Segmento", "filtro-segmento", segmentos),
                  html.Div(id="aviso-vacio")], style={**ESTILO_TARJETA, "flex": "0 0 230px"}),
        html.Div([dcc.Tabs(id="pantalla", value="inicio", children=[
            dcc.Tab(label="Inicio", value="inicio"),
            dcc.Tab(label="Análisis de incidencias", value="incidencias"),
            dcc.Tab(label="Vista de cuenta", value="cuenta"),
            dcc.Tab(label="Alertas y priorización", value="alertas")
        ]), inicio, incidencias, vista, priorizacion], style={"flex": "1", "minWidth": "0"})
    ], style={**ESTILO_FILA, "alignItems": "flex-start", "flexWrap": "nowrap"})
], style=ESTILO_PAGINA)

# Un solo callback para los filtros, las cuatro pantallas y el aviso.
@app.callback(
    Output("kpi-tickets", "children"),
    Output("kpi-cuentas", "children"),
    Output("kpi-sin-cierre", "children"),
    Output("kpi-sin-respuesta", "children"),
    Output("grafica-mes", "figure"),
    Output("grafica-estado", "figure"),
    Output("grafica-plan", "figure"),
    Output("tabla-cuentas", "data"),
    Output("tabla-mes", "data"),
    Output("kpi-recurrentes", "children"),
    Output("kpi-incidencias-respuesta", "children"),
    Output("tabla-estado", "data"),
    Output("tabla-tickets", "data"),
    Output("filtro-cuenta", "options"),
    Output("filtro-cuenta", "value"),
    Output("cuenta-mostrada", "children"),
    Output("perfil-cuenta", "children"),
    Output("soporte-cuenta", "children"),
    Output("grafica-dias", "figure"),
    Output("grafica-mensajes", "figure"),
    Output("tabla-historial", "data"),
    Output("kpi-alertas", "children"),
    Output("kpi-prioridad", "children"),
    Output("tabla-alertas", "data"),
    Output("aviso-vacio", "children"),
    Output("pagina-inicio", "style"),
    Output("pagina-incidencias", "style"),
    Output("pagina-cuenta", "style"),
    Output("pagina-alertas", "style"),
    Input("filtro-periodo", "value"),
    Input("filtro-plan", "value"),
    Input("filtro-segmento", "value"),
    Input("filtro-cuenta", "value"),
    Input("pantalla", "value"),
)
def actualizar(periodo, plan, segmento, cuenta, pantalla):
    # Todos los componentes permanecen en el layout; solo mostramos la pestaña elegida.
    estilos = [{"display": "block" if pantalla == p else "none"} for p in ["inicio", "incidencias", "cuenta", "alertas"]]
    periodo = periodo or []
    plan = plan or []
    segmento = segmento or []
    filtrados = datos[(datos["Mes"].isin(periodo)) & (datos["plan"].isin(plan)) & (datos["segmento"].isin(segmento))]

    if filtrados.empty:
        vacia = px.scatter(title="Sin datos para los filtros seleccionados")
        aviso = html.Div("No hay datos con esos filtros. Amplía la selección.",
                         style={"backgroundColor": "#FFF4E0", "color": "#A35E00", "padding": "12px", "borderRadius": "6px"})
        return ("—", "—", "—", "—", vacia, vacia, vacia, [], [],
                "—", "—", [], [], [], None, "Sin cuenta seleccionada", [], [],
                vacia, vacia, [], "—", "—", [], aviso, *estilos)

    # Los indicadores y las gráficas se calculan con los datos filtrados.
    por_mes = filtrados.groupby("Mes", as_index=False)["ticket_id"].count().rename(columns={"ticket_id": "Tickets"})
    por_estado = filtrados.groupby("Estado del ticket", as_index=False)["ticket_id"].count().rename(columns={"ticket_id": "Tickets"})
    por_estado["Porcentaje"] = (por_estado["Tickets"] / len(filtrados) * 100).round(1)
    por_cuenta = filtrados.groupby(["account_id", "plan"], as_index=False).agg(Tickets=("ticket_id", "count"), Sin_cierre=("Sin cierre", "sum")).sort_values("Tickets", ascending=False)
    por_plan = filtrados.groupby("plan", as_index=False)["ticket_id"].count().rename(columns={"ticket_id": "Tickets", "plan": "Plan"})
    fig_linea = px.line(por_mes, x="Mes", y="Tickets", markers=True, title="Evolución mensual de tickets")
    fig_estado = px.bar(por_estado, x="Tickets", y="Estado del ticket", orientation="h", text="Tickets", title="Incidencias por estado")
    fig_plan = px.bar(por_plan, x="Plan", y="Tickets", title="Tickets por plan")

    # Si la cuenta anterior no coincide con los filtros, seleccionamos la primera disponible.
    opciones = sorted(filtrados["account_id"].unique())
    if cuenta not in opciones:
        cuenta = opciones[0]
    historial = filtrados[filtrados["account_id"] == cuenta]
    perfil = historial.iloc[0]
    datos_perfil = [html.P("Plan: " + str(perfil["plan"])), html.P("Segmento: " + str(perfil["segmento"])),
                    html.P("Estado: " + str(perfil["estado"])), html.P("Antigüedad en días: " + str(perfil["antiguedad_dias"]))]
    soporte = [html.P("Tickets: " + str(len(historial))), html.P("Sin cierre registrado: " + str(int(historial["Sin cierre"].sum()))),
               html.P("Sin respuesta humana registrada: " + str(int(historial["Sin respuesta humana"].sum())))]
    actividad = panel[(panel["account_id"] == cuenta) & (panel["mes"].isin(periodo))].sort_values("mes")
    fig_dias = px.line(actividad, x="mes", y="dias_activos", markers=True, title="Días activos")
    fig_mensajes = px.line(actividad, x="mes", y="n_mensajes", markers=True, title="Mensajes")

    # Mismas reglas de priorización que en Streamlit.
    alertas = por_cuenta[(por_cuenta["Tickets"] >= 2) | (por_cuenta["Sin_cierre"] > 0)].copy()
    alertas["Prioridad"] = "Media"
    alertas.loc[(alertas["Tickets"] >= 2) & (alertas["Sin_cierre"] > 0), "Prioridad"] = "Alta"
    alertas["Señales"] = "Tickets recurrentes"
    alertas.loc[alertas["Sin_cierre"] > 0, "Señales"] = "Ticket sin cierre"
    alertas.loc[(alertas["Tickets"] >= 2) & (alertas["Sin_cierre"] > 0), "Señales"] = "Recurrentes y sin cierre"
    alertas = alertas.sort_values(["Prioridad", "Tickets"], ascending=[True, False])

    return (
        len(filtrados), filtrados["account_id"].nunique(), int(filtrados["Sin cierre"].sum()), int(filtrados["Sin respuesta humana"].sum()),
        fig_linea, fig_estado, fig_plan,
        registros(por_cuenta[["account_id", "plan", "Tickets"]].head(5).rename(columns={"account_id": "Cuenta", "plan": "Plan"})), registros(por_mes),
        int((por_cuenta["Tickets"] >= 2).sum()), int(filtrados["Sin respuesta humana"].sum()), registros(por_estado),
        registros(filtrados[["ticket_id", "account_id", "abierto_utc", "Estado del ticket"]]),
        opciones, cuenta, "Cuenta seleccionada: " + cuenta, datos_perfil, soporte, fig_dias, fig_mensajes,
        registros(historial[["ticket_id", "abierto_utc", "cierre_utc", "Estado del ticket"]]),
        len(alertas), int((alertas["Prioridad"] == "Alta").sum()),
        registros(alertas.rename(columns={"account_id": "Cuenta", "plan": "Plan", "Sin_cierre": "Sin cierre"})), None, *estilos
    )


if __name__ == "__main__":
    app.run(debug=True, port=8050)
