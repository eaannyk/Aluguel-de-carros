import streamlit as st
from datetime import datetime

st.image("logo.png")
st.sidebar.title("ANNY DRIVE- locomotora de veículos para mulheres")
carro = st.sidebar.selectbox("Selecione o seu veículo: ", ["Maserati Gran Turismo S", "Porshe Carrera GT", "BMW i8", "Civic G10", "McLaren P1"])
valores_diarias = {"Maserati Gran Turismo S":15.000, "Porshe Carrera GT":250.000, "BMW i8":12.000, "Civic G10":2000.0, "McLaren P1":500.000}#dicionários


st.title (carro)
st.image(f"{carro}.png", width=500)
valor_diaria = valores_diarias[carro]

data_inicio = st.datetime_input("Selecione o dia da retirada", datetime.now())
data_final = st.datetime_input("Selecione o dia da devolução", data_inicio)

if st.button("Calcular"): #se alguém clicar no botão 
    dias = (data_final - data_inicio).days
    valor_total = valor_diaria * dias












