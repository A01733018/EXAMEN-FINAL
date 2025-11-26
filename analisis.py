import streamlit as st
import pandas as pd
import plotly.express as px


#Aquí se pone la funcion de style=text-align:center y el titulo para que salga centrado. 
def app():
    st.markdown("<h1 style='text-align:center;'>Visualizaciones y comparacion</h1>", unsafe_allow_html=True)
    
    #Se cargan los datos 
    df = pd.read_csv("data/exam_data.csv")

#creacion de filtros en el sidebar 
    st.sidebar.subheader("Filtros")

    #Se crea el multiselect para que podamos elegir varias opciones 
    #unique nos ayuda a que no se repitan los valores en la tabla en caso de que existan 
    manager = st.sidebar.multiselect(
        "Selecciona Manager",
        df["Manager"].unique(),
        default=df["Manager"].unique()
    )
    #Se crea el multiselect para que podamos elegir varias opciones 
    #unique nos ayuda a que no se repitan los valores en la tabla en caso de que existan 
    categoria = st.sidebar.multiselect(
        "Filtra por categoría",
        df["Category"].unique(),
        default=df["Category"].unique()
    )

    #En este se pone un condicional diciendo en que parte del DF se encuentra cada información.
    df1 = df[(df["Manager"].isin(manager)) & (df["Category"].isin(categoria))]

    #Creación de la scatter, metodo usado en actividades con el profe alfredo. 
    fig = px.scatter(
        df1,
        title="Avance vs Presupuesto (K$)", #Título
        y="PercentComplete",#eje y 
        x="BudgetThousands", #eje x
        color="State", #los puntos del scatter tendran un diferente color por cada variable de la columna state.
        hover_data=["ProjectName", "Manager", "Category"], #al pasar el mouse, aparecera la información de estas columnas, las cuales son las faltantes. 
        
    )

    st.plotly_chart(fig, use_container_width=True)

    #Se muestra la gráfica. Se ajusta al ancho de la pantalla.