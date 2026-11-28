# Perfil de los datos

## cancelaciones.csv

- **Filas:** 1,098
- **Columnas:** 10
- **Cuentas distintas (account_id):** 1,050

| Columna | Tipo | % vacíos | Valores distintos | Rango / ejemplo |
|---|---|---|---|---|
| account_id | str | 0.0% | 1,050 | WS-01699, WS-03312, WS-00901 |
| mes | str | 0.0% | 8 | 2026-03-01 → 2026-10-01 |
| fecha | str | 0.0% | 1,098 | 2026-03-01 → 2026-10-31 |
| motivo_etiqueta | str | 0.0% | 6 | Otro motivo, Pausare la operacion de mi empresa temporalmente, He tenido problemas tecnicos con la plataforma |
| motivo_normalizado | str | 0.0% | 6 | OTHER, H8_business_pause, H2_technical_issues |
| detalle_texto | str | 0.0% | 1,075 | CAMBIOS DE WASAP PREFERIMOS NO TENERLO PARA BAJAR EL RIESGO DE BANEO, El plan que contraté no se adapta a mis necesidades, Estamos reestructurando nuestro esquema digital. |
| calidad | str | 0.0% | 2 | valid, low_quality |
| plan | str | 0.0% | 4 | Basic, Professional, Legacy |
| grupo_plan | str | 0.0% | 2 | B&L, WAPI |
| frecuencia_cobro | str | 0.5% | 4 | mensual, trimestral, semestral |

## cobros_partidas.csv

- **Filas:** 48,183
- **Columnas:** 15
- **Cuentas distintas (account_id):** 3,278

| Columna | Tipo | % vacíos | Valores distintos | Rango / ejemplo |
|---|---|---|---|---|
| account_id | str | 0.0% | 3,278 | WS-02054, WS-02241, WS-00037 |
| factura_id | str | 0.0% | 20,126 | FA-016480, FA-008913, FA-011471 |
| fecha_factura | str | 0.0% | 245 | 2026-03-01 → 2026-10-31 |
| mes | str | 0.0% | 8 | 2026-03-01 → 2026-10-01 |
| estado_factura | str | 0.0% | 4 | paid, open, void |
| moneda | str | 0.0% | 2 | MXN, USD |
| concepto | str | 0.0% | 11 | usuarios_extra, plan_base, limite_de_leads |
| cantidad | int64 | 0.0% | 75 | 1.00 → 6,000.00 |
| monto_partida | float64 | 0.0% | 4,777 | -29,725.47 → 95,040.00 |
| es_prorrateo | bool | 0.0% | 2 | 0.00 → 1.00 |
| subtotal_factura | float64 | 0.0% | 2,732 | -22,188.00 → 179,929.71 |
| descuento_factura | float64 | 0.0% | 84 | 0.00 → 32,622.92 |
| impuesto_factura | float64 | 0.0% | 1 | 0.00 → 0.00 |
| total_factura | float64 | 0.0% | 2,794 | -22,188.00 → 179,929.71 |
| pagado_factura | float64 | 0.0% | 2,204 | 0.00 → 112,247.88 |

## facturacion_eventos.csv

- **Filas:** 20,364
- **Columnas:** 5
- **Cuentas distintas (account_id):** 2,863

| Columna | Tipo | % vacíos | Valores distintos | Rango / ejemplo |
|---|---|---|---|---|
| account_id | str | 0.0% | 2,863 | WS-02522, WS-00078, WS-03286 |
| fecha | str | 0.0% | 786 | 2024-09-06 → 2026-10-31 |
| estado_previo | str | 0.0% | 7 | ACTIVE, PAST_DUE, TRIAL |
| estado_nuevo | str | 0.0% | 6 | ACTIVE, PAST_DUE, DELETED |
| tipo_evento | str | 0.0% | 11 | entra_a_morosidad, recupera_el_pago, borrado_tras_cancelar |

## historial_canales_eventos.csv

- **Filas:** 50,393
- **Columnas:** 5
- **Cuentas distintas (account_id):** 3,354

| Columna | Tipo | % vacíos | Valores distintos | Rango / ejemplo |
|---|---|---|---|---|
| account_id | str | 0.0% | 3,354 | WS-02894, WS-01456, WS-00241 |
| canal | str | 0.0% | 4 | whatsapp_web, facebook, instagram |
| fecha_hora | str | 0.0% | 35,456 | 2026-03-01 → 2026-10-31 |
| evento | str | 0.0% | 3 | desconecta, conecta, conectado_al_inicio |
| fuente | str | 0.0% | 4 | whatsapp-web-service.account_events, meta-messenger-service.meta_pages, estado_al_01mar |

## intervenciones_kam.csv

- **Filas:** 6,436
- **Columnas:** 8
- **Cuentas distintas (account_id):** 1,167

| Columna | Tipo | % vacíos | Valores distintos | Rango / ejemplo |
|---|---|---|---|---|
| toque_id | str | 0.0% | 6,436 | IK-00002, IK-00003, IK-00005 |
| account_id | str | 0.0% | 1,167 | WS-02988, WS-00663, WS-02484 |
| fecha_utc | str | 0.0% | 6,252 | 2026-03-02 → 2026-10-30 |
| responsable_id | str | 0.0% | 3 | RS-01, RS-02, RS-03 |
| rol_responsable_en_fecha | str | 0.0% | 2 | retencion_pre_rebrand, kam |
| canal_del_toque | str | 0.0% | 5 | llamada, correo, nota |
| accion | str | 0.0% | 20 | seguimiento_sin_oferta, sesion_acompanamiento, otra |
| es_correo_plantilla | str | 0.0% | 2 | no, si |

## panel_mensual.csv

- **Filas:** 23,226
- **Columnas:** 20
- **Cuentas distintas (account_id):** 3,526

| Columna | Tipo | % vacíos | Valores distintos | Rango / ejemplo |
|---|---|---|---|---|
| account_id | str | 0.0% | 3,526 | WS-00001, WS-00004, WS-00007 |
| mes | str | 0.0% | 8 | 2026-03-01 → 2026-10-01 |
| estado_en_mes | str | 0.0% | 5 | activa, previo_al_alta, baja_este_mes |
| meses_desde_inicio | int64 | 0.0% | 63 | -5.00 → 57.00 |
| plan | str | 0.0% | 4 | Basic, Legacy, Professional |
| segmento | str | 0.0% | 2 | B&L, WAPI |
| industria | str | 0.0% | 52 | Otro, Comercio al por menor (minoreo), Servicios de salud y Bienestar |
| pais | str | 1.3% | 29 | MX, PE, CO |
| mrr_usd | float64 | 0.0% | 2,951 | 0.00 → 2,218.78 |
| en_morosidad | bool | 0.0% | 2 | 0.00 → 1.00 |
| n_chats | int64 | 0.0% | 4,209 | 0.00 → 89,318.00 |
| n_leads | int64 | 0.0% | 4,198 | 0.00 → 89,317.00 |
| n_mensajes | int64 | 0.0% | 13,702 | 0.00 → 818,307.00 |
| n_entrantes | int64 | 0.0% | 10,532 | 0.00 → 806,289.00 |
| n_salientes | int64 | 0.0% | 10,924 | 0.00 → 478,622.00 |
| dias_activos | int64 | 0.0% | 32 | 0.00 → 31.00 |
| n_tickets_soporte | int64 | 0.0% | 19 | 0.00 → 24.00 |
| n_reuniones | int64 | 0.0% | 11 | 0.00 → 11.00 |
| n_eventos_morosidad | int64 | 0.0% | 8 | 0.00 → 13.00 |
| n_recuperaciones_pago | int64 | 0.0% | 8 | 0.00 → 12.00 |

## perfil_cuentas.csv

- **Filas:** 3,526
- **Columnas:** 28
- **Cuentas distintas (account_id):** 3,526

| Columna | Tipo | % vacíos | Valores distintos | Rango / ejemplo |
|---|---|---|---|---|
| account_id | str | 0.0% | 3,526 | WS-00001, WS-00002, WS-00003 |
| pais | str | 1.3% | 29 | MX, CO, PE |
| industria | str | 0.0% | 52 | Otro, Comercio al por menor (minoreo), Servicios de salud y Bienestar |
| segmento | str | 0.0% | 2 | B&L, WAPI |
| plan | str | 0.0% | 4 | Basic, Legacy, Professional |
| estado | str | 0.0% | 2 | activa, baja |
| fecha_inicio | str | 0.0% | 1,031 | 2022-01-04 → 2026-08-01 |
| fecha_baja | str | 58.4% | 242 | 2026-03-01 → 2026-10-31 |
| precision_fecha_baja | str | 58.4% | 5 | chartmogul_exact, form_exact, billing_exact |
| antiguedad_dias | int64 | 0.0% | 1,083 | 0.00 → 1,761.00 |
| mrr_usd | float64 | 0.0% | 1,960 | 0.00 → 1,656.70 |
| usuarios_permitidos | float64 | 40.8% | 25 | 0.00 → 41.00 |
| usuarios_registrados | float64 | 40.8% | 27 | 0.00 → 41.00 |
| n_owners | float64 | 1.1% | 3 | 0.00 → 2.00 |
| n_admins | float64 | 1.1% | 17 | 0.00 → 19.00 |
| n_vendedores | float64 | 1.1% | 29 | 0.00 → 34.00 |
| n_usuarios_activos | float64 | 1.1% | 32 | 0.00 → 41.00 |
| whatsapp_web_conectado | object | 40.8% | 2 | True, False |
| wapi_conectado | object | 40.8% | 2 | False, True |
| instagram_conectado | object | 40.8% | 2 | False, True |
| facebook_conectado | object | 40.8% | 2 | True, False |
| leadbot_activo | object | 40.8% | 2 | False, True |
| es_coex | object | 0.0% | 2 | False, True |
| moneda_plan | str | 0.3% | 3 | MXN, USD, mixta |
| mrr_perdido_usd | float64 | 69.8% | 614 | 13.99 → 1,614.60 |
| n_workspaces_del_cliente | int64 | 0.0% | 15 | 1.00 → 21.00 |
| volvio_antes_del_corte | str | 58.4% | 2 | no, si |
| fecha_reactivacion | str | 97.2% | 71 | 2026-04-01 → 2026-10-31 |

## resultado_intervencion_por_cuenta.csv

- **Filas:** 2,608
- **Columnas:** 5
- **Cuentas distintas (account_id):** 1,120

| Columna | Tipo | % vacíos | Valores distintos | Rango / ejemplo |
|---|---|---|---|---|
| account_id | str | 0.0% | 1,120 | WS-00904, WS-00438, WS-00599 |
| campo | str | 0.0% | 6 | retention_owner, health_owner, descuento_aplicado_ |
| valor | str | 0.1% | 27 | RS-03, RS-02, RS-01 |
| escrito_utc | str | 0.0% | 1,205 | 2025-08-15 → 2026-10-22 |
| origen | str | 0.0% | 4 | AUTOMATION_PLATFORM, INTEGRATION, CRM_UI |

## tickets_tiempos.csv

- **Filas:** 13,535
- **Columnas:** 6
- **Cuentas distintas (account_id):** 2,360

| Columna | Tipo | % vacíos | Valores distintos | Rango / ejemplo |
|---|---|---|---|---|
| ticket_id | str | 0.0% | 13,535 | TK-00006, TK-00001, TK-00002 |
| account_id | str | 0.0% | 2,360 | WS-03343, WS-00827, WS-01040 |
| abierto_utc | str | 0.0% | 13,488 | 2026-03-01 → 2026-10-31 |
| primera_respuesta_utc | str | 0.5% | 13,406 | 2026-03-01 → 2026-10-31 |
| primera_respuesta_persona_utc | str | 16.3% | 10,891 | 2026-03-01 → 2026-10-31 |
| cierre_utc | str | 14.5% | 9,563 | 2026-03-02 → 2026-10-31 |

## Columnas que pueden servir de llave

Columnas `_id` y en cuántos archivos aparecen. Una llave sirve si no tiene vacíos; si se repite dentro del archivo, al unir hay que agrupar primero.

| Columna | Archivos donde aparece | ¿Única en cada archivo? |
|---|---|---|
| account_id | 9 | cancelaciones.csv: no; cobros_partidas.csv: no; facturacion_eventos.csv: no; historial_canales_eventos.csv: no; intervenciones_kam.csv: no; panel_mensual.csv: no; perfil_cuentas.csv: sí; resultado_intervencion_por_cuenta.csv: no; tickets_tiempos.csv: no |
| factura_id | 1 | cobros_partidas.csv: no |
| responsable_id | 1 | intervenciones_kam.csv: no |
| ticket_id | 1 | tickets_tiempos.csv: sí |
| toque_id | 1 | intervenciones_kam.csv: sí |
