def priorite(niveau):
    niveaux = {"haute": 1, "moyenne": 2, "basse": 3, "critique": 4}
    return niveaux.get(niveau.strip().lower(), 0)
