import pandas as pd

def oblicz_cene_realistycznie(dane):
    # 1. Realistyczne ceny startowe (dla nowych aut w 2024/25)
    ceny_startowe = {
        "Toyota": 120000,
        "Volkswagen": 130000,
        "Ford": 110000,
        "BMW": 190000,
        "Audi": 180000
    }
    
    # Pobieramy cenę bazową lub średnią, jeśli marki nie ma w słowniku
    marka = dane['marka'].capitalize()
    cena_bazowa = ceny_startowe.get(marka, 100000)
    
    wiek = 2026 - dane['rocznik']
    
    # 2. Algorytm deprecjacji (Procentowy, nie kwotowy!)
    # Auto traci ok. 15% w pierwszym roku, potem ok. 8-10% rocznie
    cena_po_latach = cena_bazowa
    for i in range(wiek):
        if i == 0:
            cena_po_latach *= 0.85 # -15% w pierwszym roku
        else:
            # Toyota traci wolniej (8%), BMW szybciej (11%)
            spadek = 0.08 if marka == "Toyota" else 0.10
            cena_po_latach *= (1 - spadek)
            
    # 3. Wpływ przebiegu
    # Średni przebieg to 15 tys. km / rok. Nadmiar obniża cenę.
    oczekiwany_przebieg = wiek * 15000
    roznica_przebiegu = dane['przebieg'] - oczekiwany_przebieg
    
    # Za każde 10 tys. km powyżej normy - tracimy 2% wartości
    if roznica_przebiegu > 0:
        kary_za_przebieg = (roznica_przebiegu // 10000) * 0.02
        cena_po_latach *= (1 - kary_za_przebieg)

    # 4. Podłoga cenowa (Auto nie może być tańsze niż 10% wartości nowego)
    minimalna_wartosc = cena_bazowa * 0.12
    cena_koncowa = max(cena_po_latach, minimalna_wartosc)
    
    return round(cena_koncowa, -2) # Zaokrąglenie do pełnych setek

def pobierz_dane():
    print("--- System Wyceny Samochodów ---")
    
    try:
        marka = input("Podaj markę: ")
        rocznik = int(input("Podaj rocznik (np. 2015): "))
        przebieg = int(input("Podaj przebieg w km: "))
        pojemnosc = float(input("Podaj pojemność silnika (np. 1.6): "))
        paliwo = input("Rodzaj paliwa (benzyna/diesel/lpg): ").lower()
        
        return {
            "marka": marka,
            "rocznik": rocznik,
            "przebieg": przebieg,
            "pojemnosc": pojemnosc,
            "paliwo": paliwo
        }
    except ValueError:
        print("Błąd: Rocznik, przebieg i pojemność muszą być liczbami!")
        return None

# Testujemy pobieranie
dane_auta = pobierz_dane()
if dane_auta:
    print(f"Pobrano dane dla: {dane_auta['marka']}")

# --- Przykład użycia ---
moje_auto = {"marka": "Toyota", "rocznik": 2016}
analiza = oblicz_cene_realistycznie(dane_auta)
print(analiza)
