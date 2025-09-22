import plotly.express as px 
import pandas as pd 
import numpy as np 
import streamlit as st 




@st.cache_data
def load_data(path):
    df = pd.read_csv(path)
    return df

st.set_page_config(layout='wide')
df = load_data("iris.csv")
flower_species = df['species'].unique()
st.title("Iris Dashboard")
selection_col_1,selection_col_2 = st.columns(2,vertical_alignment="bottom")
with selection_col_1:
    select_box_flower_species = st.selectbox(label="Escolha uma especie de flor",options=flower_species)
    selected_species = df[df['species'] == select_box_flower_species]
with selection_col_2:
    show_histograms = st.checkbox(label='Mostrar histogramas')

header_col1,header_col2,header_col3,header_col4 = st.columns(4)

#KPI
average_sepal_width = round(selected_species['sepal_width'].mean(),2)
average_sepal_length = round(selected_species['sepal_length'].mean(),2)
average_petal_length = round(selected_species['petal_length'].mean(),2)
average_petal_width = round(selected_species['petal_width'].mean(),2)


with header_col1:
    st.metric(label="Largura média da sépala ",value=average_sepal_width)
with header_col2:
    st.metric(label="Comprimento médio da sépala",value=average_sepal_length)
with header_col3:
    st.metric(label="Comprimento médio da pétala",value=average_petal_length)
with header_col4:
    st.metric(label="Larguma média da pétala",value=average_sepal_width)


map_colors = {'versicolor':'gray','setosa':'gray','virginica':'gray'}
map_colors[select_box_flower_species] = 'blue'

scattet_plot = px.scatter(data_frame=df,x='sepal_length',y='petal_width',size='petal_length',color='species',color_discrete_map=map_colors)


st.plotly_chart(scattet_plot)


histogriograma_petal_length = px.histogram(data_frame=selected_species,x='petal_length')
histogriograma_petal_width = px.histogram(data_frame=selected_species,x='petal_width')
histogriograma_sepal_length = px.histogram(data_frame=selected_species,x='sepal_length')
histogriograma_sepal_width = px.histogram(data_frame=selected_species,x='sepal_width')

if show_histograms:
    col1_historiograma,col2_historiograma,col3_historiograma,col4_historiograma = st.columns(4)
    col1_historiograma.plotly_chart(histogriograma_petal_length)
    col2_historiograma.plotly_chart(histogriograma_petal_width)
    col3_historiograma.plotly_chart(histogriograma_sepal_length)
    col4_historiograma.plotly_chart(histogriograma_sepal_width)
