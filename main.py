import streamlit as st
import home
import analisis

st.set_page_config(
    page_title="Dashboard Multipágina",
    layout="wide"
)

#Creacion del sidebar 
with st.sidebar:
    # Encabezado estilo sección
    st.markdown("Inicio")

    # Radio ÚNICO (solo muestra una opción activa)
    page = st.radio(
        "",
        [" Home", "Análisis de Proyectos"],
        label_visibility="collapsed",  # Oculta el nombre del radio
    )


if page == " Home":
    home.app()

elif page == "Análisis de Proyectos":
    analisis.app()
