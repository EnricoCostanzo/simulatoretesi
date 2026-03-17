class Batteria:
    """Rappresenta il sistema di accumulo fisico (BESS)."""
    def __init__(self, capacita_max: float, potenza_max: float, efficienza: float = 0.90):
        self.capacita_max = capacita_max
        self.potenza_max = potenza_max
        self.efficienza = efficienza
        self.soc = 0.0

    def carica(self, energia_disponibile: float) -> float:
        spazio_libero = self.capacita_max - self.soc
        energia_necessaria = spazio_libero / self.efficienza
        
        ricarica_effettuata = min(energia_disponibile, energia_necessaria, self.potenza_max)
        self.soc += ricarica_effettuata * self.efficienza
        return ricarica_effettuata

    def scarica(self, energia_richiesta: float) -> float:
        energia_utile_disponibile = self.soc * self.efficienza
        
        scarica_effettuata = min(energia_richiesta, energia_utile_disponibile, self.potenza_max)
        self.soc -= scarica_effettuata / self.efficienza
        return scarica_effettuata


class Miner:
    """Rappresenta l'impianto di mining di criptovalute (CESS)."""
    def __init__(self, potenza_max: float, ricavo_per_kwh: float):
        self.potenza_max = potenza_max
        self.ricavo_per_kwh = ricavo_per_kwh
        self.profitto_totale = 0.0

    def esegui_mining(self, energia_disponibile: float) -> float:
        energia_usata = min(energia_disponibile, self.potenza_max)
        self.profitto_totale += energia_usata * self.ricavo_per_kwh
        return energia_usata