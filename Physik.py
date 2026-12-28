import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

class Kugel:
    def __init__(self, name, ort, farbe, masse=0.17, radius=0.028, eingelocht=False, geschwindigkeit=np.array([0,0])): #Gewicht in kg, Radius in m
        self.name=name
        self.ort=np.array(ort) #Ort in der Form [x,y]
        self.farbe=farbe
        self.masse=masse
        self.radius=radius
        self.eingelocht=eingelocht
        self.geschwindigkeit=geschwindigkeit
    def position(self):
        return self.ort
    def ist_eingelocht(self):
        return self.eingelocht

#Am Anfang in Dreiecksform initialisiert
weiß=Kugel("weiß", [0.62, 0.66], farbe="white")
g_1=Kugel("g_1", [1.62, 0.66], farbe="gold") #1. Reihe
g_2=Kugel("g_2", [1.62+1*0.0627, 0.66+0.02805], farbe="blue") #2.Reihe
g_3=Kugel("g_3", [1.62+1*0.0627, 0.66-0.02805], farbe="red")
g_4=Kugel("g_4", [1.62+2*0.0627, 0.66+0.0561], farbe="purple") #3.Reihe
g_5=Kugel("g_5", [1.62+2*0.0627, 0.66], farbe="orange")
g_6=Kugel("g_6", [1.62+2*0.0627, 0.66-0.0561], farbe="lightgreen")
g_7=Kugel("g_7", [1.62+3*0.0627, 0.66+0.02805+0.0561], farbe="darkred") #4.Reihe
schwarz=Kugel("schwarz", [1.62+3*0.0627, 0.66+0.02805], farbe="black")
h_9=Kugel("h_9", [1.62+3*0.0627, 0.66-0.02805], farbe="gold")
h_10=Kugel("h_10", [1.62+3*0.0627, 0.66-0.02805-0.0561], farbe="blue")
h_11=Kugel("h_11", [1.62+4*0.0627, 0.66+2*0.0561], farbe="red") #5.Reihe
h_12=Kugel("h_12", [1.62+4*0.0627, 0.66+1*0.0561], farbe="purple") 
h_13=Kugel("h_13", [1.62+4*0.0627, 0.66], farbe="orange") 
h_14=Kugel("h_14", [1.62+4*0.0627, 0.66-1*0.0561], farbe="lightgreen") 
h_15=Kugel("h_15", [1.62+4*0.0627, 0.66-2*0.0561], farbe="darkred")

Alle_Kugeln=[g_1, g_2, g_3, g_4, g_5, g_6, g_7, schwarz, h_9, h_10, h_11, h_12, h_13, h_14, h_15] #Alle Kugeln außer weiße
Alle_Kugeln_weiß=[g_1, g_2, g_3, g_4, g_5, g_6, g_7, schwarz, h_9, h_10, h_11, h_12, h_13, h_14, h_15, weiß]
Halbe_Kugeln=[h_9, h_10, h_11, h_12, h_13, h_14, h_15]
Ganze_Kugeln=[g_1, g_2, g_3, g_4, g_5, g_6, g_7]

def plotten(liste):
    fig, ax = plt.subplots(facecolor="#f5f5f5")
    for kugel in liste:
        x=kugel.ort[0]
        y=kugel.ort[1]
        if kugel in Halbe_Kugeln:
            ax.scatter(x, y,s=80, facecolors="none", edgecolors=kugel.farbe)
        if kugel in Ganze_Kugeln:
            ax.scatter(x, y,s=80, color=kugel.farbe)
        if kugel==schwarz or kugel==weiß:
            ax.scatter(x, y,s=80, color=kugel.farbe)
    ax.set_facecolor("#006400")
    ax.set_xlim(0,2.24)
    ax.set_ylim(0,1.12)
    plt.show()
plotten(Alle_Kugeln_weiß)

mu_r=0.01
v_max=20
g=9.81 #m/s^2

Laufzahl_Spieler=0 #Mit jedem Zug wird 1 dazuaddiert, dient der Zuordnung der Kugeln der Spieler
#Bei ungerade ist es Spieler 1 (ganze Kugeln), bei gerade Spieler 2 (halbe Kugeln)


#def nicht_zentraler_Stoß(v1, kugel1, kugel2): #Kugel1 bewegt sich mit v1, kugel2 in Ruhe

#Funktion anstoßen prüft die Eingabe und ruft die Funktion stoßen für die weiße Kugel auf
def anstoßen():
    wieder_am_Zug=False#Variable sagt, ob Spieler noch einmal spielen darf
    wieder_am_Zug_Sperre=False #Sperrt bei Einlochen der andere Kugeln und Weiß
    v_0=float(input("Wählen Sie eine Geschwindigkeit"))
    winkel_grad=float(input("Wählen Sie einen Stoßwinkel"))
    if v_0==0:
        print("Die Geschwindigkeit darf nicht 0 sein")
        v_0=float(input("Wählen Sie eine Geschwindigkeit"))
    if v_0>20:
        print("Die Geschwindigkeit darf 20m/s nicht überschreiten")
        v_0=float(input("Wählen Sie eine Geschwindigkeit"))
    if winkel_grad>360:
        print("Der Winkel muss zwischen 0 und 360 liegen")
        winkel_grad=float(input("Wählen Sie einen Stoßwinkel"))
    n+=1
    return stoßen(weiß, v_0, winkel_grad)

#Funktion stoßen führt einen Stoß an einer Kugel durch
def stoßen(kugel, v_0, winkel_grad): #Winkel in Grad, v in m/s
    
    
    x_0=kugel.ort
    winkel=winkel_grad/180*np.pi
    #Geschwindigkeit als Vektor, Einheitsvektor und Normalvektor berechnet
    v_0_vektor=np.array([v_0*np.cos(winkel), v_0*np.sin(winkel)])
    v_0_einheit=np.array([v_0*np.cos(winkel)/v_0, v_0*np.sin(winkel)/v_0])
    v_0_normal=np.array([v_0*np.sin(winkel),-v_0*np.cos(winkel)])
    
    #Stop Zeit bei Energieverlust nur durch Reibung
    t_stop=(7/5)*v_0/(mu_r*g)

    #Geschwindigkeit in Abhängigkeit der Zeit
    def v(t):
        v=v_0_vektor-(5/7)*mu_r*g*t*v_0_einheit
        return v

    #Ort in Abhängigkeit von der Zeit
    def x(t):
        x=x_0+v_0_vektor*t-(5/14)*mu_r*g*(t**2)*v_0_einheit
        return x
    Abstandsliste={}
    WirklicherAbstand={}

    #Prüfung, ob mit den anderen Kugeln ein Stoß stattfinden kann
    for kugel2 in Alle_Kugeln_weiß:
        #Kugel wird nicht mit sich selbst Stoßen, daher:
        if kugel2==kugel:
            pass
            
        #eingelochte Kugeln sind nicht mehr im Spiel
        elif kugel2.eingelocht==True:
            pass

        #Bewegt sich eine andere kugel, wird es komplizierter
        elif not np.allclose(kugel2.geschwindigkeit, [0.0, 0.0], atol=1e-12):
            
            #Hier muss noch ergänzt werden
            
            pass
        #Trifft sie auf eine ruhende Kugel:
        else:
            #Der Absolute Abstand der Mittelpunkte der beiden und der Normalabstand werden gespeichert
            #Mit dem Normalabstand wird geprüft, ob der Stoß überhaupt möglich ist
            Abstand_Punkte=kugel2.ort-x_0
            Kreuzprod=v_0_vektor[0]*Abstand_Punkte[1]-v_0_vektor[1]*Abstand_Punkte[0]
            Abstand=np.abs(Kreuzprod)/np.linalg.norm(v_0_vektor)
            if Abstand<0.056:
                Abstandsliste[kugel2]=Abstand
                WirklicherAbstand[kugel2]=np.abs(np.linalg.norm(Abstand_Punkte))
                
    #Ist keine Kugel im nötigen Abstand, wird die Variable Stoß auf false gesetzt, dann wird die Kugel entweder gegen die Wand stoßen 
    #oder wegen der Reibung im Feld stehen bleiben
    Stoß=True


    if len(Abstandsliste)==0:
        Stoß=False
    #Ist eine Kugel im passenden Abstand gibt es 2 Möglichkeiten: 
    #1.Es findet ein Stoß statt oder 
    #2.die kinetische Energie reicht nicht aus, die Reibung stoppt die Kugel vor dem Stoß
    else:
        minAbstand=min(WirklicherAbstand.values())
        #2.Fall
        if np.linalg.norm(x(t_stop))<=(minAbstand-0.056):
            kugel.ort=x(t_stop)
        #1.Fall
        else:
            index=[]
            n=0
            for wert in WirklicherAbstand.values():
                if wert==minAbstand:
                    index.append(n)
                n+=1
            Stoßkugeln=[]
            for i in index:
                Stoßkugeln.append(list(WirklicherAbstand.keys())[i])
    Wandstoß=False            
    if Stoß==False:
        #Kann es zu keinem Stoß mit einer anderen Kugel kommen, kann die Kugel entweder:
        #1. Gegen die Wand prallen oder
        #2. Eingelocht werden
        #3.. Durch die Reibung vorher stehen bleiben
        Potentieller_Weg=x(t_stop)
        #1. oder 2. Fall (einlochen entspricht einem Stoß an der Wand an der richtigen Stelle ohne abprallen)
        if Potentieller_Weg[0]>(2.24-0.028) or Potentieller_Weg[0]<(0+0.028) or Potentieller_Weg[1]>(1.12-0.028) or Potentieller_Weg[1]<(0+0.028):
            Wandstoß=True
            #Um zu sehen, an welcher Wand gestoßen wird, wird die Strecke durch die Anfangsgeschwindigkeit dividiert
            #Die geschwindigkeit ändert sich zwar, aber um denselben Faktor, die Reihenfolge bleibt also bei Vernachlässigung der Reibung konstant

            #Findet gar keine Bewegung in x Richung statt, kann die Kugel dort nicht stoßen
            if v_0_vektor[0]==0:
                t_x=np.inf

            #Erreicht die Kugel nie die Wand, findet kein Stoß statt
            elif (2.24-0.028)>Potentieller_Weg[0]>(0+0.028):
                t_x=np.inf
                
            #Prüfung auf Richtung wenn Stoß möglich    
            elif (Potentieller_Weg[0]-0.028)>0:   
                t_x=((2.24-0.028)-kugel.ort[0])/v_0_vektor[0]
            else:
                t_x=((0+0.028)-kugel.ort[0])/v_0_vektor[0]

            #Findet gar keine Bewegung in y Richung statt, kann die Kugel dort nicht stoßen
            if v_0_vektor[1]==0:
                t_y=np.inf

            #Erreicht die Kugel nie die Wand, findet kein Stoß statt
            elif (1.12-0.028)>Potentieller_Weg[1]>(0+0.028):
                t_y=np.inf

            #Prüfung auf Richtung wenn Stoß möglich 
            elif (Potentieller_Weg[1]-0.028)>0:
                t_y=((1.12-0.028)-kugel.ort[1])/v_0_vektor[1]
            else:
                t_y=((0+0.028)-kugel.ort[1])/v_0_vektor[1]

            Zeitberechnung=True
            #findet der Stoß mit x-Richtung schneller statt, prallt die Kugel gegen die lange Wand
            if t_x<t_y:
                def x_x(t):
                    x=x_0[0]+v_0_vektor[0]*t-(5/14)*mu_r*g*(t**2)*v_0_einheit[0]
                    return x
                if Potentieller_Weg[0] > (2.24 - 0.028):
                    try:
                        Stoßzeit=brentq(lambda t: x_x(t) - (2.24-0.028), a=0.0, b=t_stop)
                    except ValueError:
                        print("Ups, eine Kugel ist vom Tisch gefallen, sie erscheint in der Mitte des Tisches wieder")
                        kugel.ort=np.array([1.12,0.56])
                        Zeitberechnung=False
                        Wandstoß=False
                else:
                    try:
                        Stoßzeit=brentq(lambda t: x_x(t) - (0+0.028), a=0.0, b=t_stop)
                    except ValueError:
                        print("Ups, eine Kugel ist vom Tisch gefallen, sie erscheint in der Mitte des Tisches wieder")
                        kugel.ort=np.array([1.12,0.56])
                        Zeitberechnung=False
                        Wandstoß=False
            #Findet er nicht schneller statt, stößt die Kugel entweder zuerst an die y-Wand oder an beide gleichzeitig
            #Im zweiten Fall wird für die weitere Rechnung willkürlich die y-Richtung verwendet
            else:
                def x_y(t):
                    x=x_0[1]+v_0_vektor[1]*t-(5/14)*mu_r*g*(t**2)*v_0_einheit[1]
                    return x
                if Potentieller_Weg[1] > (1.12 - 0.028):
                    try:
                        Stoßzeit=brentq(lambda t: x_y(t) - (1.12-0.028), a=0.0, b=t_stop)
                    except ValueError:
                        print("Ups, eine Kugel ist vom Tisch gefallen, sie erscheint in der Mitte des Tisches wieder")
                        kugel.ort=np.array([1.12,0.56])
                        Zeitberechnung=False
                        Wandstoß=False
                else:
                    try:
                        Stoßzeit=brentq(lambda t: x_y(t) - (0+0.028), a=0.0, b=t_stop)
                    except ValueError:
                        print("Ups, eine Kugel ist vom Tisch gefallen, sie erscheint in der Mitte des Tisches wieder")
                        kugel.ort=np.array([1.12,0.56])
                        Zeitberechnung=False
                        Wandstoß=False
            if Zeitberechnung:
                Geschwindigkeit_neu=v(Stoßzeit)*0.9 #Soll ich hier Energie für einen inelastischen Stoß abziehen?
                Stoßort=x(Stoßzeit)
                #Für den 3. Fall
                if 1.091<Stoßort[0]<1.149 or 0.532<Stoßort[1]<0.588:
                    if kugel.name=="weiß":
                        wieder_am_Zug_Sperre=True
                        kugel.ort=[0.62, 0.66]
                        print("Du hast die weiße eingelocht")
                    elif (n%2)==0:
                        #Spieler 2, nur halbe Erlaubt
                        if kugel in Halbe_Kugeln:
                            kugel.eingelocht=True
                            kugel.ort=np.array([0,0])
                            kugel.Geschwindigkeit=np.array([0,0])
                            wieder_am_Zug=True
                        if kugel in Ganze_Kugeln:
                            kugel.eingelocht=True
                            kugel.ort=np.array([0,0])
                            kugel.Geschwindigkeit=np.array([0,0])
                            wieder_am_Zug_Sperre=True 
                        if kugel.name=="schwarz":
                            kugel.eingelocht=True
                            kugel.ort=np.array([0,0])
                            kugel.Geschwindigkeit=np.array([0,0])
                            OK_8ball=True
                            for halbekugel in Halbe_Kugeln:
                                if halbekugel.eingelocht==False:
                                    OK_8ball=False
                            if OK_8ball==True:
                                print("Glückwunsch Spieler 2, Sie haben gewonnen")
                            else:
                                print("Sie haben verloren, Spieler 2")
                    else:
                        #Spieler 1, nur ganze erlaubt
                        if kugel in Ganze_Kugeln:
                            kugel.eingelocht=True
                            kugel.ort=np.array([0,0])
                            kugel.Geschwindigkeit=np.array([0,0])
                            wieder_am_Zug=True
                        if kugel in Halbe_Kugeln:
                            kugel.eingelocht=True
                            kugel.ort=np.array([0,0])
                            kugel.Geschwindigkeit=np.array([0,0])
                            wieder_am_Zug_Sperre=True 
                        if kugel.name=="schwarz":
                            kugel.eingelocht=True
                            kugel.ort=np.array([0,0])
                            kugel.Geschwindigkeit=np.array([0,0])
                            OK_8ball=True
                            for halbekugel in Ganze_Kugeln:
                                if halbekugel.eingelocht==False:
                                    OK_8ball=False
                            if OK_8ball==True:
                                print("Glückwunsch Spieler 1, Sie haben gewonnen")
                            else:
                                print("Sie haben verloren, Spieler 1")
        #3.Fall
        else:
            kugel.ort=x(t_stop)
            
    if Stoß==True:
        return [kugel.name for kugel in Stoßkugeln]
    elif Wandstoß==True:
        return "Stoß mit Wand", list(Stoßort)
        
    else:
        return "kein Stoß"
                        
anstoßen()
#Infos für morgen: 
#1. vor stoß prüfen, ob genug Energie da ist und nicht vorher Reibung abgebremst hat +
#2. Stoß mit Wand prüfen +
#3. Einlochen prüfen + 
#3. kinetische Energieaufteilung bei Stoß mit 2 Kugeln gleichzeitig überlegen
#4. Stoßparameter (Abstand der Mittelpunkte bei Stoß) berechnen
#5. Elastischen zentralen und nicht zentralen Stoß berechnen
#5. Variablen wieder_am_Zug und wieder_am_Zug_Sperre koordinieren

print(10**100>np.inf)




