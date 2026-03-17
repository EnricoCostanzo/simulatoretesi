import streamlit as st
import plotly.graph_objects as go

# Importiamo i moduli che abbiamo creato
from data_manager import carica_dati_csv
from models import Batteria, Miner
from simulator import SimulatoreMicrorete

st.set_page_config(page_title="Simulatore Microrete", layout="wide")
st.title("⚡ Tool di Gestione Energetica (Architettura a 4 Livelli)")

st.sidebar.header("📁 1. Caricamento Dati")
file_caricato = st.sidebar.file_uploader("Carica il file dati_microrete.csv", type=["csv"])

st.sidebar.header("⚙️ 2. Parametri Modelli")
bess_cap = st.sidebar.slider("Capacità Batteria [kWh]", 0, 500, 200)
cess_pow = st.sidebar.slider("Potenza Max Miner [kW]", 0, 300, 150)
btc_rew = st.sidebar.slider("Ricavo Mining [$/kWh]", 0.0, 0.50, 0.18)

if file_caricato is not None:
    # 1. Dati
    ore, carico, rinnovabili, prezzi = carica_dati_csv(file_caricato)
    
    # 2. Modelli
    mia_batteria = Batteria(capacita_max=bess_cap, potenza_max=60.0)
    mio_miner = Miner(potenza_max=cess_pow, ricavo_per_kwh=btc_rew)
    
    # 3. Simulazione
    simulatore = SimulatoreMicrorete(mia_batteria, mio_miner)
    storico, costo_totale, profitto_totale = simulatore.esegui_simulazione(carico, rinnovabili, prezzi)
    
    # 4. Visualizzazione
    st.markdown("### 📊 Risultati Economici")
    c1, c2, c3 = st.columns(3)
    c1.metric("💰 Ricavo CESS (Mining)", f"${profitto_totale:.2f}")
    c2.metric("💸 Costo Acquisto Rete", f"${costo_totale:.2f}")
    c3.metric("📈 Bilancio Netto", f"${(profitto_totale - costo_totale):.2f}")

    st.markdown("### ⚡ Grafico del Flusso Energetico")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=ore, y=carico, mode='lines', name='Carico', line=dict(color='black', width=3)))
    fig.add_trace(go.Scatter(x=ore, y=rinnovabili, mode='lines', name='Rinnovabili', line=dict(color='green', dash='dash')))
    fig.add_trace(go.Bar(x=ore, y=storico['potenza_cess'], name='Mining (CESS)', marker_color='orange'))
    fig.add_trace(go.Bar(x=ore, y=storico['potenza_bess'], name='Batteria (BESS)', marker_color='blue'))
    
    fig.update_layout(xaxis_title="Ora", yaxis_title="Potenza (kW)", barmode='relative', hovermode='x unified')
    st.plotly_chart(fig, use_container_width=True)

else:
    st.warning("⚠️ Carica il file CSV per avviare la simulazione.")