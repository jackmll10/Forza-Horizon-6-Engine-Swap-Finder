import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

ENGINE_DATABASE = {
    "1": {
        "name": "3.2L I6 - (E46 M3 Motor)",
        "origin": "BMW M3 E46",
        "sound_type": "Aggressiver, hochdrehender Reihensechszylinder",
        "cars": ["BMW M3 E30 (1991)", "Toyota Supra RZ (1998)", "Nissan Silvia Spec-R (2000)", "Mazda RX-7 (1997)", "Volkswagen Golf GTI (1992)"]
    },
    "2": {
        "name": "4.8L V10 - (Lexus LFA Motor)",
        "origin": "Lexus LFA",
        "sound_type": "Formel-1-artiges Kreischen, extrem hochdrehend",
        "cars": ["Toyota GT86 (2013)", "Subaru BRZ (2013)", "Lexus IS F (2009)", "Nissan 370Z (2010)", "Formula Drift Supra"]
    },
    "3": {
        "name": "6.2L V8 - (LS3 Corvette Motor)",
        "origin": "Chevrolet Corvette C6 GZ",
        "sound_type": "Tiefes, amerikanisches V8-Blubbern (Muscle Car)",
        "cars": ["Mazda MX-5 Miata (1994)", "Nissan 240SX (1993)", "BMW M3 E36 (1997)", "Ford Mustang GT (1965)", "Jeep Wrangler (2012)", "Volvo 242 Turbo (1983)"]
    },
    "4": {
        "name": "2.6L 4-Rotor - (787B Rennmotor)",
        "origin": "Mazda 787B Le Mans",
        "sound_type": "Extrem lauter, sägender Wankel-Sound",
        "cars": ["Mazda RX-7 (1997)", "Mazda RX-8 (2011)", "Toyota AE86 Trueno (1985)", "Nissan Skyline GTR R34 (2002)"]
    },
    "5": {
        "name": "1.6L Rally I4 - (Turbo Rennmotor)",
        "origin": "Ford Fiesta RS WRC",
        "sound_type": "Helles Knallen, extremes Turbo-Zischen (Anti-Lag)",
        "cars": ["Ford Escort Cosworth (1992)", "Lancia Delta HF (1992)", "Subaru Impreza WRX (2004)", "Mitsubishi Lancer Evo VIII (2004)"]
    },
    "6": {
        "name": "3.0L I6 - (2JZ-GTE Supra Motor)",
        "origin": "Toyota Supra RZ (1998)",
        "sound_type": "Brachialer Reihensechszylinder-Turbosound",
        "cars": ["Nissan Silvia S15 (2000)", "Toyota GR 86 (2022)", "BMW M3 E46 (2005)", "Subaru BRZ (2013)", "Mazda RX-7 FD (1997)", "Nissan 240SX SE (1993)"]
    }
}

def show_engine_menu(search_query=""):
    clear_screen()
    print("==================================================================")
    print("         FORZA HORIZON 6 - ENGINE SWAP REVERSE LOOKUP             ")
    print("==================================================================")
    if search_query:
        print(f" Filter aktiv für: '{search_query}' (Tippe 'clear' zum Zurücksetzen)\n")
    else:
        print(" Wähle eine Nummer oder tippe einen Suchbegriff (z.B. '2JZ'):\n")
    found_any = False
    for key, data in ENGINE_DATABASE.items():
        if search_query:
            match_pool = f"{data['name']} {data['origin']} {data['sound_type']}".lower()
            if search_query.lower() not in match_pool: continue
        print(f" [{key}] {data['name']}")
        print(f"     Herkunft: {data['origin']} | Sound: {data['sound_type']}")
        print("-" * 66)
        found_any = True
    if not found_any:
        print(" Keine passenden Motoren gefunden. Probier es mit einem anderen Begriff!")
        print("-" * 66)
    print(" [0] Programm beenden")
    print("==================================================================")
    return input("Auswahl oder Suchbegriff: ").strip()

def display_compatible_cars(engine_key):
    clear_screen()
    engine = ENGINE_DATABASE[engine_key]
    print("==================================================================")
    print(f" ERGEBNIS FÜR: {engine['name'].upper()} ")
    print("==================================================================")
    print(f" Ursprünglich verbaut in: {engine['origin']}")
    print(f" Sound-Charakteristik:    {engine['sound_type']}")
    print("------------------------------------------------------------------")
    print(" Dieses Triebwerk kann in folgende Autos geswappt werden:\n")
    for car in engine['cars']:
        print(f"  [✓] {car}")
    print("==================================================================")
    print(f"\n Insgesamt {len(engine['cars'])} kompatible Fahrzeuge gefunden.")
    input("\n Drücke Enter, um zur Motorenauswahl zurückzukehren...")

def main():
    current_search = ""
    while True:
        choice = show_engine_menu(current_search)
        if choice == "0":
            clear_screen()
            print("Engine Swap Finder geschlossen. Viel Spaß beim Schrauben!")
            break
        elif choice.lower() == "clear":
            current_search = ""
        elif choice in ENGINE_DATABASE:
            display_compatible_cars(choice)
            current_search = "" 
        else:
            current_search = choice

if __name__ == "__main__":
    main()
