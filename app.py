import streamlit as st
import pandas as pd

# Konfigurazioa
st.set_page_config(page_title="Urnieta - Genero Ikuspegia", layout="wide")

# Izenburua
st.title("🏗️ Urnietako Udala: Hirigintza Genero Ikuspegia")
st.markdown("---")

# Alboko barra (Sidebar)
st.sidebar.header("Proiektuaren Datuak")
proiektua = st.sidebar.text_input("Proiektuaren Izena", "Eguzkialde 2301")
dimentsioa = st.sidebar.selectbox("Hautatu Dimentsioa", [
    "1. Erasoekiko segurtasuna", 
    "2. Istripuekiko babesa", 
    "3. Irisgarritasun unibertsala",
    "4. Mugikortasuna eta denbora"
])

# Eduki nagusia hautatutako dimentsioaren arabera
if "1. Erasoekiko segurtasuna" in dimentsioa:
    st.header("🛡️ Erasoekiko Segurtasuna")
    st.info("Helburua: Mehatxu fisiko edo sexualen arriskuak murriztea eta segurtasun-hautematea hobetzea.")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Ebaluazio Teknikoa")
        q1 = st.checkbox("Ikusgaitasuna: Ba al dago puntu itsurik?")
        q2 = st.checkbox("Argiztapena: Uniformea eta nahikoa al da?")
        q3 = st.select_slider("Ihes-bideen erosotasuna", options=["Oso txarra", "Txarra", "Erdipurdikoa", "Ona", "Oso ona"])
    
    with col2:
        st.subheader("Rolen Ekarpenak")
        rol = st.selectbox("Zure rola:", ["Sustatzailea", "Teknikaria", "Politikaria"])
        oharrak = st.text_area(f"{rol}(r)en iruzkin zehatzak:")
        
    # Kalkulu automatikoa (Simulazioa)
    puntuazioa = (q1 + q2 + (1 if q3 in ["Ona", "Oso ona"] else 0)) / 3 * 100
    st.write(f"### Dimentsio honen betetze-maila: {int(puntuazioa)}%")
    st.progress(puntuazioa / 100)

# Beheko aldea: Txostena deskargatu
st.markdown("---")
if st.button("Sortu PDF Txostena"):
    st.success(f"'{proiektua}' proiektuaren txostena sortu da (Simulazioa).")