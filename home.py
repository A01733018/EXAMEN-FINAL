import streamlit as st
import pandas as pd

def app():
    #Aquí se pone la funcion de style=text-align:center y el titulo para que salga centrado. 
    st.markdown("<h1 style='text-align:center;'>Dashboard principal de proyectos</h1>", unsafe_allow_html=True)

    #Se cargan los datos 
    df = pd.read_csv("data/exam_data.csv")
     #Espacio 
    st.write("---")

    

#Filtros de Sidebar 

#metodo usado en airbnb con el profe alfredo 
    st.sidebar.subheader("Filtros")

# sorted nos ayuda a acomodarlos alfabeticamente 
#unique nos ayuda a que no se repitan estos
#tolist lo convierte en lista 
#multiselect: varias opciones 
#slider linea para seleccionar de 0 a 100 
    estado = st.sidebar.multiselect(
        "Estado",
        sorted(df["State"].unique().tolist())
    )

    categoria = st.sidebar.multiselect(
        "Categoría",
        sorted(df["Category"].unique().tolist())
    )

    manager = st.sidebar.multiselect(
        "Manager",
        sorted(df["Manager"].unique().tolist())
    )

    avance_min = st.sidebar.slider(
        "Avance mínimo (%)", 0, 100, 0
    )

#Aplicacion de filtros 
    df2 = df.copy()

    if len(estado) > 0: #se asegura cuantos filtros se seleccionaron 
        df2 = df2[df2["State"].isin(estado)] #Se muestra en donde esta la información.

    if len(categoria) > 0:#se asegura cuantos filtros se seleccionaron
        df2 = df2[df2["Category"].isin(categoria)]#Se muestra en donde esta la información.

    if len(manager) > 0:#se asegura cuantos filtros se seleccionaron
        df2 = df2[df2["Manager"].isin(manager)]#Se muestra en donde esta la información.

    df2 = df2[df2["PercentComplete"] >= avance_min] # que sea igual o mayor que e avance minimo 

#KPIs 
    total = df2.shape[0] #total de lineas que tiene el filtro
    avance_p = round(df2["PercentComplete"].mean(), 2) if total > 0 else 0
    managers_u = df2["Manager"].nunique()
    presupuesto = round(df2["BudgetThousands"].mean(), 2) if total > 0 else 0


#Centra y acomoda los KPIs 
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Proyectos", total)
    c2.metric("Promedio Avance (%)", avance_p)
    c3.metric("Managers Únicos", managers_u)
    c4.metric("Presupuesto Medio", f"{presupuesto}K")
#Espacio 
    st.write("---")

    st.markdown("<hr style='border: 1px solid #e0e0e0;'>", unsafe_allow_html=True)

#Creacion de la tabla 
    st.dataframe(df2, use_container_width=True)
