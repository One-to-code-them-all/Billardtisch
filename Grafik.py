import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

#----------------------------
# Parameter
#----------------------------

# Spielfeld in Metern
laenge = 2.24
breite = 1.12

# Radien in Metern
loch_radius = 0.057
kugel_radius = 0.028

# Physikalische Konstanten
max_geschwindigkeit = 20.0  # m/s
reibungskoeffizient = 0.01

# Startposition der weißen Kugel
weiss_x = 0.62
weiss_y = 0.66

# Spitze des Kugeldreiecks
dreieck_x = 1.62
dreieck_y = 0.66

# Zeitschritt
dt = 0.001  # Sekunden

#----------------------------
# Klassen
#----------------------------

# klasse für das spielfeld
class spielfeld:
    def __init__(self):
        self.laenge = laenge
        self.breite = breite
        self.loch_radius = loch_radius
        self.loecher = [(0, 0), (0, self.breite), (self.laenge, 0), (self.laenge, self.breite), (self.laenge / 2, 0), (self.laenge / 2, self.breite)]

# klasse für die kugeln
class kugel:
    def __init__(self, nummer, x, y, typ):
        self.nummer = nummer
        self.position = np.array([x, y], dtype=float)
        self.geschwindigkeit = np.array([0.0, 0.0])
        self.radius = kugel_radius
        self.masse = 0.17
        self.typ = typ
        self.eingelocht = False
        self.spur = []

# startaufstellung der kugeln
def startaufstellung():
    kugeln = []
    r = kugel_radius
    nummern = list(range(1, 8)) + list(range(9, 16))
    for reihe in range(5):
        x = dreieck_x + reihe * np.sqrt(3) * r
        for platz in range(reihe + 1):
            y = dreieck_y + (platz - reihe / 2) * 2 * r

            # schwarze kugel in der mitte des dreiecks
            if reihe == 2 and platz == 1:
                nummer = 8
                typ = "schwarz"
            else:
                nummer = nummern.pop(0)
                if nummer <= 7:
                    typ = "voll"
                else:
                    typ = "halb"
            neue_kugel = kugel(nummer, x, y, typ)
            kugeln.append(neue_kugel)

    # weisse spielkugel erstellen
    weisse_kugel = kugel(0, weiss_x, weiss_y, "weiss")
    return kugeln, weisse_kugel

# visualisierung des spielfeldes
def spielfeld_zeichnen(feld, kugeln, weisse_kugel):
    fig, ax = plt.subplots(figsize=(14, 7))

    # billardtisch zeichnen
    tisch = Rectangle((0, 0), feld.laenge, feld.breite, facecolor="#176b3a", edgecolor="#54351d", linewidth=12)
    ax.add_patch(tisch)

    # sechs löcher zeichnen
    for x, y in feld.loecher:
        loch = Circle((x, y), feld.loch_radius, facecolor="black", edgecolor="#222222", zorder=5)
        ax.add_patch(loch)

    # farben der billardkugeln
    farben = {
        0: "#ffffff",
        1: "#f5d000",
        2: "#0645ad",
        3: "#d71920",
        4: "#6a2383",
        5: "#f28c00",
        6: "#168447",
        7: "#7a263a",
        8: "#000000",
        9: "#f5d000",
        10: "#0645ad",
        11: "#d71920",
        12: "#6a2383",
        13: "#f28c00",
        14: "#168447",
        15: "#7a263a"
    }

    # alle 16 kugeln zusammenfassen
    alle_kugeln = kugeln + [weisse_kugel]

    # kugeln zeichnen
    for ball in alle_kugeln:

        # eingelochte kugeln nicht anzeigen
        if ball.eingelocht:
            continue
        x, y = ball.position
        r = ball.radius
        farbe = farben[ball.nummer]

        # halbe kugeln erkennen
        gestreift = 9 <= ball.nummer <= 15

        # grundfarbe festlegen
        grundfarbe = "white" if gestreift else farbe

        # kugelkoerper zeichnen
        kreis = Circle((x, y), r, facecolor=grundfarbe, edgecolor="#222222", linewidth=1.2, zorder=10)
        ax.add_patch(kreis)

        # farbiger streifen für halbe kugeln
        if gestreift:
            streifen = Rectangle((x - r, y - r * 0.5), 2 * r, r, facecolor=farbe, edgecolor="none", zorder=11)
            streifen.set_clip_path(kreis)
            ax.add_patch(streifen)

        # lichtreflex auf den kugeln
        reflex = Circle((x - r * 0.3, y + r * 0.45), r * 0.17, facecolor="white", edgecolor="none", alpha=0.65, zorder=13)
        ax.add_patch(reflex)

        # nummernfeld außer bei der weissen kugel
        if ball.nummer != 0:
            nummer_kreis = Circle((x, y), r * 0.42, facecolor="white", edgecolor="#333333", linewidth=0.5, zorder=14)
            ax.add_patch(nummer_kreis)

            # kugelnummer anzeigen
            ax.text(x, y, str(ball.nummer), ha="center", va="center", fontsize=9, fontweight="bold", color="black", zorder=15)

#----------------------------
# Plot erstellen
#----------------------------

    # diagrammeinstellungen
    ax.set_xlim(-0.08, feld.laenge + 0.08)
    ax.set_ylim(-0.08, feld.breite + 0.08)
    ax.set_aspect("equal")
    ax.set_title("Billiard", fontsize=35)
    ax.set_xlabel("Länge (m)", fontsize=24)
    ax.set_ylabel("Breite (m)", fontsize=24)
    ax.tick_params(axis="both", labelsize=18)
    fig.set_size_inches(24, 12)
    plt.show()

# spielfeld erstellen
feld = spielfeld()

# kugeln erstellen
kugeln, weisse_kugel = startaufstellung()

# spielfeld anzeigen
spielfeld_zeichnen(feld, kugeln, weisse_kugel)




