import json
import os

DATA_FILE = 'dictionary_data.json'

def load_dictionary():
    default_dict = {
        "python": "Ohjelmointikieli",
        "code": "Ohjelmakoodi",
        "computer": "Tietokone",
    }

    if not os.path.exists(DATA_FILE):
        print(f"Tiedostoa ei löytynyt. Käytetään oletussanakirjaa.")
        return default_dict

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError) as e:
        print(f"Virhe ladattessa tiedostoa: {e}")
        print("Käytetään oletussanakirjaa.")
        return default_dict
    return default_dict

def save_dictionary(dictionary):

    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(dictionary, file, ensure_ascii=False, indent=4)
        print("Sanakirja tallennettu onnistuneesti.")
    except OSError as e:
        print(f"Virhe tallennettaessa tiedostoa: {e}")

def main():
    word = load_dictionary()

    print("Tervetuloa sanakirjaohjelmaan!")
    print("Voit hakea sanoja, lisätä uusia tai poistaa vanhoja.")
    print("Kirjoita 'poista' poistaaksesi sanan.")
    print("Kirjoita 'exit' lopettaaksesi ohjelman.")

    while True:
        try:
            search_term = input("Syötä sana (tai 'exit' lopettaaksesi): ").strip().lower()
            
            if not search_term:
                print("Syötä jokin sana tai komento.")
                continue
            
            if search_term == 'exit':
                print("Kiitos käytöstä! Näkemiin!")
                break

            if search_term == "poista":
                word_to_delete = input("Syötä poistettava sana: ").strip().lower()
                if word_to_delete in word:
                    del word[word_to_delete]
                    print(f"Sana '{word_to_delete}' on poistettu sanakirjasta.")
                else:
                    print(f"Sanaa '{word_to_delete}' ei löytynyt sanakirjasta.")
                continue

            if search_term in word:
                print(f"{search_term}: {word[search_term]}")
            else:
                print("Sanaa ei löytynyt sanakirjasta.")
                definition = input(f"Anna määritelmä uudelle sanalle '{search_term}': ").strip()

                if definition:
                    word[search_term] = definition
                    print(f"Sana '{search_term}' lisätty sanakirjaan.")
                else:
                    print("Määritelmä ei voi olla tyhjä. Sana ei lisätty.")

            print("-" * 20)
        except EOFError as e:
            print(f"Odottamaton virhe: {e}")
            print("Ohjelma suljetaan.")
            break
    
    save_dictionary(word)
    print("Heippa!")

if __name__ == "__main__":
    main()  