from models import Batteria, Miner

class SimulatoreMicrorete:
    """Esegue la logica decisionale per ogni istante di tempo."""
    def __init__(self, batteria: Batteria, miner: Miner):
        self.batteria = batteria
        self.miner = miner
        self.costo_rete_totale = 0.0
        self.storico = {'potenza_bess': [], 'potenza_cess': [], 'potenza_rete': []}

    def esegui_simulazione(self, array_carico, array_rinnovabili, array_prezzi):
        num_ore = len(array_carico)
        
        for t in range(num_ore):
            energia_netta = array_carico[t] - array_rinnovabili[t]
            p_bess, p_cess, p_rete = 0.0, 0.0, 0.0

            if energia_netta < 0:
                eccesso = abs(energia_netta)
                
                p_bess = self.batteria.carica(eccesso)
                eccesso -= p_bess
                
                p_cess = self.miner.esegui_mining(eccesso)
                eccesso -= p_cess
                
                p_rete = -eccesso
            else:
                deficit = energia_netta
                
                scarica_utile = self.batteria.scarica(deficit)
                p_bess = -scarica_utile 
                deficit -= scarica_utile
                
                p_rete = deficit
                self.costo_rete_totale += (deficit * array_prezzi[t])

            self.storico['potenza_bess'].append(p_bess)
            self.storico['potenza_cess'].append(p_cess)
            self.storico['potenza_rete'].append(p_rete)
            
        return self.storico, self.costo_rete_totale, self.miner.profitto_totale