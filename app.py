import streamlit as st
import pandas as pd
import joblib

# ==========================================
# 1. Page Setup
# ==========================================
st.set_page_config(
    page_title="Rental Appraisser - Madrid",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 Rental Appraisser - Madrid")
st.markdown("Discover the estimated rental price of your property in Madrid based on its features and location. Powered by a Gradient Boosting model trained on real market data. (680 properties analyzed)")
st.markdown("---")

# ==========================================
# 2. Loading Models and Encoders
# ==========================================
@st.cache_resource
def load_models():
    modelo = joblib.load('models/modelo_alquileres_gb.pkl')
    codificador = joblib.load('models/codificador_barrios.pkl')
    return modelo, codificador

try:
    modelo_gb, precio_medio_barrio = load_models()
except FileNotFoundError:
    st.error("❌ No se encuentran los archivos .pkl en la carpeta 'models/'. Verifica las rutas.")
    st.stop()

# ==========================================
# 3. User Interface - Inputs
# ==========================================
st.sidebar.header("📝 Características del Inmueble")

lista_barrios = sorted(list(precio_medio_barrio.index))

neighborhood = st.sidebar.selectbox("📍 Neighborhood", lista_barrios)
m2 = st.sidebar.slider("📏 Square meters (m2)", min_value=20, max_value=500, value=75, step=1)
bedrooms = st.sidebar.number_input("🛏️ Rooms", min_value=0, max_value=10, value=2)
bathrooms = st.sidebar.number_input("🛁 Bathrooms", min_value=1, max_value=5, value=1)
floor = st.sidebar.number_input("🏢 Floor (0 = ground floor)", min_value=0, max_value=20, value=2)
construction_year = st.sidebar.slider("🏗️ Construction year", min_value=1900, max_value=2026, value=1990)
energy_consumption = st.sidebar.slider("⚡ Energy consumption (kWh)", min_value=20, max_value=999, value=75, step=1)

st.sidebar.markdown("### Extras")
elevator = st.sidebar.checkbox("🛗 Elevator", value=True)
pool = st.sidebar.checkbox("🏊 Pool", value=False)
air_conditioning = st.sidebar.checkbox("❄️ Air Conditioning", value=False)
heating = st.sidebar.checkbox("🔥 Heating", value=True)
parking = st.sidebar.checkbox("🚗 Parking", value=False)
furnished = st.sidebar.checkbox("🛋️ Furnished", value=False)
energetic_class_missing = 0

# ==========================================
# 4. Prediction Logic
# ==========================================
if st.button("🚀 Calculate Approximate Rental Price", use_container_width=True): 
    
    with st.spinner('AI is analyzing the market...'):
        
        barrio_encoded = precio_medio_barrio[neighborhood]
        
        input_data = pd.DataFrame([{
            'm2': m2,
            'bedrooms': bedrooms,
            'bathrooms': bathrooms,
            'floor': floor,
            'construction_year': construction_year,
            'neighborhood_encoded': barrio_encoded,
            'energy_consumption': energy_consumption,
            'heating': int(heating),
            'air_conditioning': int(air_conditioning),
            'elevator': int(elevator),
            'parking': int(parking),
            'furnished': int(furnished),
            'pool': int(pool),
            'energetic_class_missing': int(energetic_class_missing)
        }])
        
        try:
            columnas_esperadas = modelo_gb.feature_names_in_
            
            input_data = input_data[columnas_esperadas]
            
            prediccion = modelo_gb.predict(input_data)[0]
            
            st.success("Analyzed completed!")
            st.balloons() 
            st.metric(label="Estimated Monthly Rent", value=f"{prediccion:,.0f} € / mes".replace(',', '.'))
            st.caption("*Based on the Gradient Boosting model. This estimate assumes normal conservation conditions and works better for non luxury properties.\nAverage error margin: +-360 € *")
            
        except KeyError as e:
            st.error(f"❌ Error de columnas: Falta la variable {e} en la aplicación web.")