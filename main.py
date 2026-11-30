
import random


# --- Pelin luonne ---
class Koiraseikkailu:
    def __init__(self):
        # --- Aloitustila ---
        self.pisteet = 0
        self.reppu = []
        self.on_kaynnissa = True

    # --- Tervetuloa ---
    def tervetuloa(self):
        print("\n" + "*" * 30)
        print("          KOIRAN SEIKKAILU")
        print("*" * 30)
        print("Nyt on sinun vuorosi lähteä seikkailulle!")

    # --- Kävelystä pisteen lisäys ---
    def ulkoilu(self):
        print("\nHäntä heiluu ja lenkkimatka alkaa.")
        self.pisteet = self.pisteet + 1
        print("Lenkistä ansaitsit yhden pisteen.")

    # --- Kuopan löydön arvonta ---
    def kaiva_kuoppa(self):
        print("\nKoiran tassut alkavat kaivaa maata...")
        tulos = random.choice(("luu", "kivi", "tyhjä"))

        # --- Löytöjen tiedot ---
        palkinnot = {
            "luu": (3, "Luu", "luun"),
            "kivi": (1, "Kivi", "kiven"),
            "tyhjä": (0, None, None),
        }

        # --- Löydön lisääminen reppuun ---
        pistepalkinto, esine, sijamuoto = palkinnot[tulos]
        if esine:
            print("Löysit", sijamuoto + "!")
            self.pisteet += pistepalkinto
            self.reppu.append(esine)
        else:
            print("Kuopan pohjalta ei löytynyt mitään.")

    # --- Luun etsiminen ---
    def haa_luu(self):
        print("\nNenää nostetaan ja tuoksuja seurataan.")
        if random.randrange(1, 4) == 1:
            print("Mahtavaa! Löysit suuren herkullisen luun!")
            self.pisteet += 5
            self.reppu.append("Luu")
        else:
            print("Luita ei löytynyt tällä kertaa. Etsi uudelleen!")

    # --- Repun sisältö ---
    def nayta_salkku(self):
        print("\n=== Seikkailijan tiedot ===")
        print("Pisteet yhteensä:", self.pisteet)
        if self.reppu:
            print("Mukana:", ", ".join(self.reppu))
        else:
            print("Mukana ei ole vielä aarteita.")

    # --- Pelin lopetus ---
    def lopeta(self):
        print("\nKiitos pelaamisesta!")
        print(f"Matkan aikana keräsit {self.pisteet} pistettä.")
        self.on_kaynnissa = False

    # --- Aloitus valikkoteksti ---
    def valikkorivi(self):
        print(
            "\nValitse seuraava tehtävä:\n"
            "A - Mene kävelylle\n"
            "B - Kaiva maasta\n"
            "C - Etsi luuta\n"
            "D - Katso kerätyt tiedot\n"
            "X - Lopeta"
        )

    # --- Valintojen toimintokartta ---
    def suorita(self):
        # --- Valintojen yhdistäminen ---
        toiminta = {
            "A": self.ulkoilu,
            "B": self.kaiva_kuoppa,
            "C": self.haa_luu,
            "D": self.nayta_salkku,
            "X": self.lopeta,
        }

        while self.on_kaynnissa:
            # --- Valikko ja valinta ---
            self.valikkorivi()
            komento = input("Kirjoita valintasi: ").strip().upper()
            tehtava = toiminta.get(komento)

            # --- Valinnan suorittaminen ---
            if tehtava:
                tehtava()
            else:
                print("Valintaa ei tunnistettu. Kokeile kirjain A, B, C, D tai X.")


# --- Pelin käynnistäminen ---
if __name__ == "__main__":
    peli = Koiraseikkailu()
    peli.tervetuloa()
    peli.suorita()
