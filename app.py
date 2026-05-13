import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="Calculadora Renta Variable",
    page_icon="📊",
    layout="centered"
)

st.title("📊 Calculadora de Rendimiento")
st.subheader("Fondos de inversión de renta variable")

st.markdown('''
### Metodología utilizada

Esta calculadora usa:

- Base anual de **360 días**
- Rendimiento del periodo
- Rendimiento anualizado compuesto

### Fórmulas

**Rendimiento del periodo**

`((Precio final + Distribuciones) / Precio inicial) - 1`

**Rendimiento anualizado compuesto**

`(1 + Rendimiento periodo) ^ (360 / días) - 1`
''')

st.divider()

precio_inicial = st.number_input(
    "Precio inicial",
    min_value=0.000001,
    format="%.6f"
)

fecha_inicial = st.date_input(
    "Fecha inicial",
    value=datetime.today()
)

precio_final = st.number_input(
    "Precio final",
    min_value=0.000001,
    format="%.6f"
)

fecha_final = st.date_input(
    "Fecha final",
    value=datetime.today()
)

distribuciones = st.number_input(
    "Distribuciones / dividendos recibidos",
    min_value=0.0,
    value=0.0,
    format="%.6f",
    help="Si el fondo no tuvo distribuciones, deja este campo en 0."
)

st.divider()

if st.button("Calcular rendimiento"):

    dias = (fecha_final - fecha_inicial).days

    if dias <= 0:
        st.error("La fecha final debe ser posterior a la fecha inicial.")

    else:
        rendimiento_periodo = ((precio_final + distribuciones) / precio_inicial) - 1

        rendimiento_anualizado = (1 + rendimiento_periodo) ** (360 / dias) - 1

        st.success("Cálculo realizado correctamente")

        st.markdown("## Resultados")

        col1, col2, col3 = st.columns(3)

        col1.metric("Días transcurridos", f"{dias}")

        col2.metric("Rendimiento periodo", f"{rendimiento_periodo:.4%}")

        col3.metric("Rendimiento anualizado", f"{rendimiento_anualizado:.4%}")

        st.divider()

        st.markdown("### Detalle del cálculo")

        detalle = f'''
Datos utilizados:
Precio inicial: {precio_inicial:.6f}
Fecha inicial: {fecha_inicial}
Precio final: {precio_final:.6f}
Fecha final: {fecha_final}
Distribuciones: {distribuciones:.6f}
Días transcurridos: {dias}

Rendimiento del periodo:
(({precio_final:.6f} + {distribuciones:.6f}) / {precio_inicial:.6f}) - 1

= {rendimiento_periodo:.6%}

Rendimiento anualizado compuesto:
(1 + {rendimiento_periodo:.6%}) ^ (360 / {dias}) - 1

= {rendimiento_anualizado:.6%}
'''

        st.code(detalle)

        st.info(
            "Nota: el rendimiento anualizado compuesto no implica que el fondo mantendrá "
            "ese rendimiento durante todo el año; solo expresa el rendimiento observado "
            "como una tasa anual equivalente."
        )
