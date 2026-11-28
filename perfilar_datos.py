"""Perfila los CSV de datos/ y escribe docs/perfil_datos.md.

Se corre desde la raiz del repositorio:  python perfilar_datos.py
"""
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).parent
CARPETA_DATOS = RAIZ / "datos"
SALIDA = RAIZ / "docs" / "perfil_datos.md"


def parece_fecha(serie):
    nombre = serie.name.lower()
    return nombre.startswith("fecha") or nombre.endswith("_utc") or nombre == "mes"


def perfilar(ruta):
    datos = pd.read_csv(ruta, low_memory=False)
    lineas = [f"## {ruta.name}", ""]
    lineas.append(f"- **Filas:** {len(datos):,}")
    lineas.append(f"- **Columnas:** {datos.shape[1]}")
    if "account_id" in datos.columns:
        lineas.append(f"- **Cuentas distintas (account_id):** {datos['account_id'].nunique():,}")
    lineas.append("")
    lineas.append("| Columna | Tipo | % vacíos | Valores distintos | Rango / ejemplo |")
    lineas.append("|---|---|---|---|---|")

    for col in datos.columns:
        serie = datos[col]
        vacios = serie.isna().mean() * 100
        distintos = serie.nunique()
        if parece_fecha(serie):
            fechas = pd.to_datetime(serie, errors="coerce", utc=True, format="mixed")
            rango = f"{fechas.min():%Y-%m-%d} → {fechas.max():%Y-%m-%d}" if fechas.notna().any() else ""
        elif pd.api.types.is_numeric_dtype(serie):
            rango = f"{serie.min():,.2f} → {serie.max():,.2f}" if serie.notna().any() else ""
        else:
            ejemplos = serie.dropna().astype(str).value_counts().head(3).index.tolist()
            rango = ", ".join(ejemplos)
        lineas.append(f"| {col} | {serie.dtype} | {vacios:.1f}% | {distintos:,} | {rango} |")

    lineas.append("")
    return lineas, datos


def main():
    archivos = sorted(CARPETA_DATOS.glob("*.csv"))
    if not archivos:
        raise SystemExit("No hay archivos .csv en datos/")

    contenido = ["# Perfil de los datos", ""]
    columnas_por_archivo = {}

    for ruta in archivos:
        lineas, datos = perfilar(ruta)
        contenido.extend(lineas)
        columnas_por_archivo[ruta.name] = datos

    # --- Candidatas a llave ---
    contenido.append("## Columnas que pueden servir de llave")
    contenido.append("")
    contenido.append("Columnas `_id` y en cuántos archivos aparecen. "
                     "Una llave sirve si no tiene vacíos; si se repite dentro del archivo, "
                     "al unir hay que agrupar primero.")
    contenido.append("")
    contenido.append("| Columna | Archivos donde aparece | ¿Única en cada archivo? |")
    contenido.append("|---|---|---|")
    candidatas = sorted({c for d in columnas_por_archivo.values() for c in d.columns if c.endswith("_id")})
    for col in candidatas:
        donde = [n for n, d in columnas_por_archivo.items() if col in d.columns]
        unica = [f"{n}: {'sí' if columnas_por_archivo[n][col].is_unique else 'no'}" for n in donde]
        contenido.append(f"| {col} | {len(donde)} | {'; '.join(unica)} |")
    contenido.append("")

    SALIDA.parent.mkdir(exist_ok=True)
    SALIDA.write_text("\n".join(contenido), encoding="utf-8")
    print(f"Perfil escrito en {SALIDA.relative_to(RAIZ)} ({len(archivos)} archivos)")


if __name__ == "__main__":
    main()
