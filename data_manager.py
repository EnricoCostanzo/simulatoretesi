import pandas as pd

def carica_dati_csv(file_csv):
    """Legge il file CSV e prepara i dati per la simulazione."""
    df = pd.read_csv(file_csv)
    
    ore = df['Ora'].values
    carico = df['Carico_kW'].values
    prezzi_rete = df['Prezzo_Rete_USD'].values
    rinnovabili = df['Solare_kW'].values + df['Eolico_kW'].values
    
    return ore, carico, rinnovabili, prezzi_rete