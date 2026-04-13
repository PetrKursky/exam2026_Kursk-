import csv
from collections import defaultdict

def parse_bool(value):
    if isinstance(value, bool):
        return value
    if not value:
        return False
    return str(value).strip().lower() == "true"

def parse_int(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None

def parse_float(value):
    try:
        return float(value)
    except (ValueError, TypeError):
        return None

def zpracuj_csv(cesta):
    objednavky_raw = defaultdict(lambda: {
        "cislo": None,
        "zakaznik": None,
        "zaplaceno": False,
        "polozky": []
    })

    with open(cesta, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)

        for row in reader:
            cislo = parse_int(row.get("cislo_objednavky"))
            if cislo is None:
                continue
    
            objednavka = objednavky_raw[cislo]
            objednavka["cislo"] = cislo

            if not objednavka["zakaznik"]:
                objednavka["zakaznik"] = (row.get("zakaznik") or "").strip()

            if parse_bool(row.get("zaplaceno")):
                objednavka["zaplaceno"] = True

            nazev = (row.get("nazev_polozky") or "").strip()
            mnozstvi = parse_int(row.get("mnozstvi"))
            cena = parse_float(row.get("cena_za_kus"))

            if nazev and mnozstvi is not None and mnozstvi > 0 and cena is not None and cena > 0:
                objednavka["polozky"].append({
                    "nazev": nazev,
                    "mnozstvi": mnozstvi,
                    "cena": cena
                })

    vysledek = []

    for o in objednavky_raw.values():
        if not o["zaplaceno"]:
            continue

        if not o["polozky"]:
            continue

        celkem = sum(p["mnozstvi"] * p["cena"] for p in o["polozky"])
        pocet_polozek = sum(p["mnozstvi"] for p in o["polozky"])

        vysledek.append({
            "cislo": o["cislo"],
            "zakaznik": o["zakaznik"],
            "celkem": int(celkem),
            "pocet_polozek": pocet_polozek
        })

    vysledek.sort(key=lambda o: (-o["celkem"], -o["pocet_polozek"], o["cislo"]))

    return vysledek

#Vstup pro complex.csv
if __name__ == "__main__":
    soubor = "complex.csv" 

    zpracovane = zpracuj_csv(soubor)

    for poradi, o in enumerate(zpracovane, start=1):
        print(f"{poradi}. Objednávka {o['cislo']} – {o['zakaznik']} – " f"Položek: {o['pocet_polozek']} – Celkem: {o['celkem']} Kč")

# Vstup pro simple.csv
'''
if __name__ == "__main__":
    soubor = "simple.csv"
    
    zpracovane = zpracuj_csv(soubor)
    
    for poradi, o in enumerate(zpracovane, start=1):
        print(
            f"{poradi}. Objednávka {o['cislo']} – {o['zakaznik']} –" f" Položek: {o['pocet_polozek']} – Celkem: {o['celkem']} Kč"
        )
        
'''