import streamlit as st

import pandas as pd

import plotly.express as px
 
st.set_page_config(

    page_title="Análisis financiero",

    layout="wide"

)
 
st.markdown("""
<style>

.block-container {

    padding-top: 2rem;

}
 
h1, h2, h3 {

    color: #111827;

    font-family: Arial, sans-serif;

}
 
.kpi-box {

    background-color: #FFFFFF;

    border-left: 5px solid #374151;

    padding: 18px;

    border-radius: 10px;

    border-top: 1px solid #E5E7EB;

    border-right: 1px solid #E5E7EB;

    border-bottom: 1px solid #E5E7EB;

    height: 120px;

}
 
.kpi-label {

    font-size: 13px;

    color: #6B7280;

    font-weight: 700;

    text-transform: uppercase;

}
 
.kpi-number {

    font-size: 24px;

    color: #111827;

    font-weight: 800;

    margin-top: 12px;

}
</style>

""", unsafe_allow_html=True)
 
st.title("Análisis financiero y económico")

st.write("Evaluación de ingresos, costos, gastos, utilidad operativa y margen operativo.")
 
@st.cache_data

def cargar_datos():

    df = pd.read_csv("indicadores_financieros.csv")

    df["periodo"] = pd.to_datetime(df["periodo"])
 
    df["utilidad_operativa"] = df["ingresos"] - df["costos"] - df["gastos"]

    df["margen_operativo"] = df["utilidad_operativa"] / df["ingresos"]
 
    return df
 
datos = cargar_datos()
 
st.sidebar.header("Filtros")
 
unidades = ["Todas"] + sorted(datos["unidad_negocio"].unique())

unidad = st.sidebar.selectbox("Unidad de negocio", unidades)
 
datos_filtrados = datos.copy()
 
if unidad != "Todas":

    datos_filtrados = datos_filtrados[

        datos_filtrados["unidad_negocio"] == unidad

    ]
 
ingresos = datos_filtrados["ingresos"].sum()

costos = datos_filtrados["costos"].sum()

gastos = datos_filtrados["gastos"].sum()

utilidad = datos_filtrados["utilidad_operativa"].sum()

margen = utilidad / ingresos if ingresos > 0 else 0
 
def moneda_millones(valor):

    return f"$ {valor / 1000000:.2f} M"
 
st.subheader("Resumen financiero")
 
col1, col2, col3, col4, col5 = st.columns(5)
 
with col1:

    st.markdown(f"""
<div class="kpi-box">
<div class="kpi-label">Ingresos</div>
<div class="kpi-number">{moneda_millones(ingresos)}</div>
</div>

    """, unsafe_allow_html=True)
 
with col2:

    st.markdown(f"""
<div class="kpi-box">
<div class="kpi-label">Costos</div>
<div class="kpi-number">{moneda_millones(costos)}</div>
</div>

    """, unsafe_allow_html=True)
 
with col3:

    st.markdown(f"""
<div class="kpi-box">
<div class="kpi-label">Gastos</div>
<div class="kpi-number">{moneda_millones(gastos)}</div>
</div>

    """, unsafe_allow_html=True)
 
with col4:

    st.markdown(f"""
<div class="kpi-box">
<div class="kpi-label">Utilidad</div>
<div class="kpi-number">{moneda_millones(utilidad)}</div>
</div>

    """, unsafe_allow_html=True)
 
with col5:

    st.markdown(f"""
<div class="kpi-box">
<div class="kpi-label">Margen</div>
<div class="kpi-number">{margen:.2%}</div>
</div>

    """, unsafe_allow_html=True)
 
st.markdown("<br>", unsafe_allow_html=True)
 
tab1, tab2, tab3 = st.tabs([

    "Evolución mensual",

    "Comparación por unidad",

    "Datos"

])
 
with tab1:

    st.subheader("Evolución mensual de ingresos, costos, gastos y utilidad")
 
    evolucion = datos_filtrados.groupby("periodo", as_index=False).agg(

        ingresos=("ingresos", "sum"),

        costos=("costos", "sum"),

        gastos=("gastos", "sum"),

        utilidad_operativa=("utilidad_operativa", "sum")

    )
 
    evolucion_larga = evolucion.melt(

        id_vars="periodo",

        value_vars=["ingresos", "costos", "gastos", "utilidad_operativa"],

        var_name="Indicador",

        value_name="Valor"

    )
 
    fig = px.line(

        evolucion_larga,

        x="periodo",

        y="Valor",

        color="Indicador",

        markers=True,

        title="Evolución mensual de indicadores financieros"

    )
 
    fig.update_traces(

        line_width=3,

        marker_size=6

    )
 
    fig.update_layout(

        colorway=["#111827", "#374151", "#6B7280", "#9CA3AF"],

        plot_bgcolor="#FFFFFF",

        paper_bgcolor="#FFFFFF",

        font_color="#111827",

        title_font_color="#111827",

        legend_title="Indicador",

        xaxis_title="Periodo",

        yaxis_title="Valor financiero",

        margin=dict(l=30, r=30, t=60, b=30)

    )
 
    st.plotly_chart(fig, use_container_width=True)
 
    st.markdown("### Lectura analítica")

    st.write(

        "La evolución mensual permite observar si los ingresos crecen de forma estable "

        "y si ese crecimiento se refleja en una mayor utilidad operativa. Si los costos "

        "o gastos aumentan más rápido que los ingresos, el margen puede verse afectado."

    )
 
with tab2:

    st.subheader("Margen operativo por unidad de negocio")
 
    comparacion = datos.groupby("unidad_negocio", as_index=False).agg(

        ingresos=("ingresos", "sum"),

        utilidad_operativa=("utilidad_operativa", "sum")

    )
 
    comparacion["margen_operativo"] = (

        comparacion["utilidad_operativa"] / comparacion["ingresos"]

    )
 
    fig_bar = px.bar(

        comparacion,

        x="unidad_negocio",

        y="margen_operativo",

        text="margen_operativo",

        title="Comparación del margen operativo"

    )
 
    fig_bar.update_traces(

        marker_color="#4B5563",

        texttemplate="%{text:.2%}",

        textposition="outside"

    )
 
    fig_bar.update_layout(

        plot_bgcolor="#FFFFFF",

        paper_bgcolor="#FFFFFF",

        font_color="#111827",

        title_font_color="#111827",

        xaxis_title="Unidad de negocio",

        yaxis_title="Margen operativo",

        margin=dict(l=30, r=30, t=60, b=30)

    )
 
    st.plotly_chart(fig_bar, use_container_width=True)
 
    st.markdown("### Lectura analítica")

    st.write(

        "El margen operativo permite comparar qué unidades son más eficientes. "

        "Una unidad puede tener ingresos altos, pero si sus costos y gastos son elevados, "

        "su rentabilidad puede ser menor."

    )
 
with tab3:

    st.subheader("Base de datos filtrada")

    st.dataframe(datos_filtrados, use_container_width=True)
 