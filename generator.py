import pandas as pd
import random

def generuj_realistyczny_csv(nazwa_pliku="auta.csv", liczba_rekordow=1000):
    marki_modele = {
        "Toyota": {"modele": ["Corolla", "Yaris", "RAV4"], "cena_startowa": 90000},
        "Volkswagen": {"modele": ["Golf", "Passat", "Tiguan"], "cena_startowa": 95000},
        "Ford": {"modele": ["Focus", "Fiesta", "Mondeo"], "cena_startowa": 80000},
        "BMW": {"modele": ["Seria 3", "Seria 5", "X3"], "cena_startowa": 160000},
        "Audi": {"modele": ["A3", "A4", "Q5"], "cena_startowa": 150000}
    }
    
    paliwa = ["benzyna", "diesel", "lpg"]
    dane = []

    for _ in range(liczba_rekordow):
        marka = random.choice(list(marki_modele.keys()))
        model = random.choice(marki_modele[marka]["modele"])
        rocznik = random.randint(2010, 2024)
        
        # Realistyczny przebieg: średnio 15 tys. km rocznie
        wiek = 2026 - rocznik
        przebieg = wiek * random.randint(8000, 20000)
        
        pojemnosc = round(random.uniform(1.0, 3.0), 1)
        paliwo = random.choice(paliwa)
        
        # Algorytm wyceny:
        cena = marki_modele[marka]["cena_startowa"]
        cena -= wiek * (cena * 0.08)  # Traci 8% wartości rocznie
        cena -= przebieg * 0.1        # Traci 10 gr za każdy km
        
        if paliwo == "diesel": cena += 3000
        if pojemnosc > 2.0: cena += 10000
        
        # Dodajemy element losowy (stan auta, negocjacje)
        cena *= random.uniform(0.9, 1.1)
        
        dane.append([marka, model, rocznik, przebieg, pojemnosc, paliwo, round(max(5000, cena), -2)])

    df = pd.DataFrame(dane, columns=["marka", "model", "rocznik", "przebieg", "pojemnosc", "paliwo", "cena"])
    df.to_csv(nazwa_pliku, index=False)
    print(f"Sukces! Plik {nazwa_pliku} został utworzony.")

generuj_realistyczny_csv()