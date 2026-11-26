import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import time

# Configuración de la página
st.set_page_config(page_title="Evolución del PIB - Animación Interactiva", layout="wide")

# Título
st.title("📊 Evolución del PIB Nominal (2000-2025)")
st.markdown("### México, Canadá, España y Francia")

# --- Simular datos realistas de PIB nominal (2000–2025) en miles de millones USD ---
@st.cache_data
def load_data():
    years = np.arange(2000, 2026)
    
    initial_gdp = {
        'México': 600,
        'Canadá': 750,
        'España': 600,
        'Francia': 1400
    }
    
    avg_growth = {
        'México': 3.0,
        'Canadá': 2.2,
        'España': 2.0,
        'Francia': 1.5
    }
    
    np.random.seed(42)
    gdp_dict = {}
    
    for country in initial_gdp:
        gdp = [initial_gdp[country]]
        for year in years[1:]:
            growth = avg_growth[country] + np.random.normal(0, 1.0)
            
            if year == 2009:
                growth = -5.0
            elif year == 2020:
                growth = -8.0 if country == 'México' else -7.0 if country == 'España' else -5.5
            
            new_gdp = gdp[-1] * (1 + growth / 100)
            gdp.append(round(new_gdp, 1))
        
        gdp_dict[country] = gdp
    
    return pd.DataFrame(gdp_dict, index=years)

# Cargar datos
gdp_data = load_data()

# --- Controles interactivos ---
col1, col2 = st.columns([3, 1])

with col1:
    selected_year = st.slider(
        "Selecciona el año",
        min_value=2000,
        max_value=2025,
        value=2000,
        step=1
    )

with col2:
    auto_play = st.checkbox("▶️ Reproducción automática")

# --- Crear gráfica ---
countries = gdp_data.columns.tolist()
colors = ['#006847', '#FF0000', '#AA151B', '#002654']

fig, ax = plt.subplots(figsize=(12, 6))

# Obtener valores del año seleccionado
vals = gdp_data.loc[selected_year].values

bars = ax.barh(countries, vals, color=colors, edgecolor='white', linewidth=1.2)

ax.set_title(f'PIB Nominal (miles de millones USD) – Año: {selected_year}', 
             fontsize=18, pad=20, fontweight='bold')
ax.set_xlabel('PIB (USD miles de millones)', fontsize=13)
ax.set_xlim(0, gdp_data.max().max() * 1.07)
ax.grid(axis='x', linestyle='--', alpha=0.5)

# Etiquetas en las barras
for bar, val in zip(bars, vals):
    ax.text(bar.get_width() + ax.get_xlim()[1] * 0.01,
            bar.get_y() + bar.get_height() / 2,
            f'{int(val)}B', va='center', fontsize=12, fontweight='bold')

plt.tight_layout()

# Mostrar gráfica
chart_placeholder = st.pyplot(fig)

# --- Animación automática ---
if auto_play:
    for year in range(2000, 2026):
        fig, ax = plt.subplots(figsize=(12, 6))
        vals = gdp_data.loc[year].values
        
        bars = ax.barh(countries, vals, color=colors, edgecolor='white', linewidth=1.2)
        
        ax.set_title(f'PIB Nominal (miles de millones USD) – Año: {year}', 
                     fontsize=18, pad=20, fontweight='bold')
        ax.set_xlabel('PIB (USD miles de millones)', fontsize=13)
        ax.set_xlim(0, gdp_data.max().max() * 1.07)
        ax.grid(axis='x', linestyle='--', alpha=0.5)
        
        for bar, val in zip(bars, vals):
            ax.text(bar.get_width() + ax.get_xlim()[1] * 0.01,
                    bar.get_y() + bar.get_height() / 2,
                    f'{int(val)}B', va='center', fontsize=12, fontweight='bold')
        
        plt.tight_layout()
        chart_placeholder.pyplot(fig)
        plt.close(fig)
        time.sleep(0.3)

# --- Información adicional ---
st.markdown("---")
st.markdown("""
### 📌 Información
- **Datos simulados** basados en tendencias históricas reales
- Incluye caídas en **2009** (crisis financiera) y **2020** (pandemia)
- Colores representan banderas nacionales: 🇲🇽 🇨🇦 🇪🇸 🇫🇷
""")

# Footer
st.markdown("---")
st.markdown("**Creado con Streamlit** | [Ver código en GitHub](https://github.com/tu-usuario/tu-repositorio)")