#L'objectif de ce TP est d'analyser la base de donnée E+C- 
#d'analyser l'ACV grâce à la bibliothèque streamlit
#et de faire une présentation de l'ACV à l'aide de streamlit

#Instruction 
#conda activate TP_IoT
#streamlit run TP_ACV.py

#uploader dans un respo GitHub
#uploader l'app avec le site streamlit

#STEP 1 : Importer les bibliothèques nécessaires
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import time
import pandas as pd
import seaborn as sns
import plotly.express as px

#STEP 2 : Présentation de l'application
st.title("Analyse de Cycle de Vie (ACV) - E+C-")
st.write("Bienvenue dans cette application d'analyse de cycle de vie (ACV) pour les bâtiments E+C-.")
st.write("Cette application vous permettra d'explorer les données d'ACV, de visualiser les impacts environnementaux et de comprendre les résultats de manière interactive.")

#STEP 3 : Charger les données d'ACV du fichier excel
st.subheader("Charger un fichier Excel (.xlsx ou .xls)")
excel_file = st.file_uploader("Choisissez un fichier Excel", type=["xlsx", "xls"])

if excel_file is not None:
    st.success("Fichier Excel téléchargé avec succès !")
    df_excel = pd.read_excel(excel_file)
    df_excel = df_excel.reset_index(drop=True)
    st.subheader("Aperçu des 5 premières lignes du fichier Excel :")
    st.dataframe(df_excel.head())

    # STEP 4 : Plotly scatter plot
    st.subheader("4. Scatter Plot des émissions de gaz à effet de serre")
    y_column = st.selectbox("Choisissez la colonne pour les émissions de gaz à effet de serre (y)", df_excel.columns.tolist())
    if y_column:
        fig = px.scatter(df_excel, x=df_excel.index, y=y_column, title=f"Scatter Plot: Index vs {y_column}")
        st.plotly_chart(fig)




