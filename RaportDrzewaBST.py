import time
import random

def pobierz_pierwsza_litere(wyraz):
    for znak in wyraz:
        if znak.isalpha():
            return znak.upper()
    return wyraz[0].upper() if wyraz else ""

def przygotuj_dane_z_pliku(sciezka_do_pliku):
    pary_klucz_wartosc = []
    with open(sciezka_do_pliku, 'r', encoding='utf-8') as plik:
        tekst = plik.read()
        
    wyrazy = tekst.split()
    
    for i in range(len(wyrazy) - 3):
        czworka = wyrazy[i:i+4]
        skrot = "".join([pobierz_pierwsza_litere(w) for w in czworka])
        fragment = " ".join(czworka)
        pary_klucz_wartosc.append((skrot, fragment))
        
    return pary_klucz_wartosc

class node(object):
    def __init__(self, key=None, value=None, parent=None):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.parent = parent

class tree(object):
    def __init__(self):
        self.dummy = node()

    def Add(self, key, value, nd="u"):
        if nd == "u":
            nd = self.dummy.right
            
        if nd == None:
            self.dummy.right = node(key, value, self.dummy)
            return
            
        if nd.key > key:
            if nd.left == None:
                nd.left = node(key, value, nd)
            else:
                self.Add(key, value, nd.left)
        else: 
            if nd.right == None:
                nd.right = node(key, value, nd)
            else:
                self.Add(key, value, nd.right)

    def Min(self, nd):
        while nd.left is not None:
            nd = nd.left
        return nd

    def Successor(self, nd):
        if nd.right is not None:
            return self.Min(nd.right)
            
        p = nd.parent
        while p is not None and p is not self.dummy and nd == p.right:
            nd = p
            p = p.parent
            
        if p is self.dummy:
            return None
        return p

    def ZnajdzPierwszy(self, key):
        nd = self.dummy.right
        while nd is not None:
            if nd.key == key:
                return nd
            elif nd.key > key:
                nd = nd.left
            else:
                nd = nd.right
        return None

    def WyszukajWszystkie(self, key):
        wyniki = []
        aktualny = self.ZnajdzPierwszy(key)
        
        if aktualny is None:
            return wyniki
            
        wyniki.append(aktualny.value)
        kolejny = self.Successor(aktualny)
        
        while kolejny is not None and kolejny.key == key:
            wyniki.append(kolejny.value)
            kolejny = self.Successor(kolejny)
            
        return wyniki



class node_lista(object):
    def __init__(self, key=None, value=None, parent=None):
        self.key = key
        self.values = [value] if value is not None else []
        self.left = None
        self.right = None
        self.parent = parent

class tree_lista(object):
    def __init__(self):
        self.dummy = node_lista()

    def Add(self, key, value, nd="u"):
        if nd == "u":
            nd = self.dummy.right
            
        if nd == None:
            self.dummy.right = node_lista(key, value, self.dummy)
            return
            
        if nd.key == key:
            nd.values.append(value)
            return
            
        elif nd.key > key:
            if nd.left == None:
                nd.left = node_lista(key, value, nd)
            else:
                self.Add(key, value, nd.left)
        else:
            if nd.right == None:
                nd.right = node_lista(key, value, nd)
            else:
                self.Add(key, value, nd.right)

    def WyszukajWszystkie(self, key):
        nd = self.dummy.right
        while nd is not None:
            if nd.key == key:
                return nd.values
            elif nd.key > key:
                nd = nd.left
            else:
                nd = nd.right
                
        return []



dane = przygotuj_dane_z_pliku("Pan-Tadeusz.txt")

start_czasu = time.time()

slownik = tree_lista()
for klucz, wartosc in dane:
    slownik.Add(klucz, wartosc)

koniec_czasu = time.time()
print(f"Budowanie drzewa zjęło: {koniec_czasu - start_czasu:.4f} sekundy.")

print("Testowanie:")
skrot = "PPSW"  #PPSW  #
print(f"Skrót: {skrot}")

rozwiniecia = slownik.WyszukajWszystkie(skrot)

if not rozwiniecia:
    print("Nie ma")
else:
    for nr, zdanie in enumerate(rozwiniecia, 1):
        print(f" {nr}. {zdanie}") 


'''
print("200 losowych wyszukiwań")
poczatek_czasu = time.time()
for _ in range(200):
    losowy_skrot = random.choice(dane)[0]
    rozwiniecia_losowy = slownik.WyszukajWszystkie(losowy_skrot)
    if not rozwiniecia_losowy:
        print("Nie ma")
    else:
        for nr, zdanie in enumerate(rozwiniecia_losowy, 1):
            print(f"{losowy_skrot} nr: {nr}. to {zdanie}")

koniec_czasu = time.time()
print(f"200 wyszukiwań zajęło: {koniec_czasu - poczatek_czasu:.4f} sekundy.")



#Śrwedni czas wyszukiwania 200 kluczy dla 1000 prób
calkowity_czas = 0
for i in range(1000):
    start = time.time()
    
    for _ in range(200):
        losowy_skrot = random.choice(dane)[0]
        rozwiniecia_losowy = slownik.WyszukajWszystkie(losowy_skrot)
            
    koniec = time.time()
    
    czas_proby = koniec - start
    calkowity_czas += czas_proby
    #print(i, czas_proby)

sredni_c = calkowity_czas / 1000

print(f"Średni czas wyszukiwania 200 kluczy wynosi: {sredni_c:.6f} sekundy.")


# funkcja print zajmuje dużo czasu, więc dla testu 1000 wyszukiwań ją wyłączyłem, ale można ją odkomentować, by zobaczyć wyniki.

'''
'''
drzewo = tree()
for klucz, wartosc in dane:
    drzewo.Add(klucz, wartosc)

drzewo_lista = tree_lista()
for klucz, wartosc in dane:
    drzewo_lista.Add(klucz, wartosc)

skrot_testowy = "PPSW"

wyniki1 = drzewo.WyszukajWszystkie(skrot_testowy)
wyniki2 = drzewo_lista.WyszukajWszystkie(skrot_testowy)

print(f"Skrót: {skrot_testowy}")
print(f"Wyniki identyczne: {wyniki1 == wyniki2}")



'''


