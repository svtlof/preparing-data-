import pandas as pd
import sqlite3
from pathlib import Path
import re
import pprint
import pdfplumber
import pyreadstat
import seaborn as sns
import matplotlib.pyplot as plt


db_path = Path(__file__).with_name("bkl2025_synth.db")
with sqlite3.connect(db_path) as conn:
    df_ankieterzy = pd.read_sql_query("SELECT * FROM ankieterzy", conn)
    df_metadane = pd.read_sql_query("SELECT * FROM metadane", conn)
    df_odpowiedzi = pd.read_sql_query("SELECT * FROM odpowiedzi", conn)

df = pd.merge(df_odpowiedzi, df_metadane, on="id_resp", how = "left")
df = pd.merge(df, df_ankieterzy, on="id_ankietera", how = "left")

df["wiek"] = 2025 - df["m2"]
wiek_k4 = [17, 29, 44, 59, 120]
wiek_k4_labels = ['18-29', '30-44', '45-59', '60 i więcej']
wiek_k6 = [17, 24, 34, 44, 54, 64, 120]
wiek_k6_labels = ['18-24', '25-34', '35-44', '45-54', '55-64', '65 i więcej']
wiek_k8 = [17, 24, 29, 34, 39, 44, 49, 54, 59, 120]
wiek_k8_labels = ['18-24', '25-29', '30-34', '35-39', '40-44', '45-49', '50-54', '55-59', '60 i więcej']

df['wiek_k4'] = pd.cut(df['wiek'], bins=wiek_k4, labels = wiek_k4_labels)
df['wiek_k6'] = pd.cut(df['wiek'], bins=wiek_k6, labels = wiek_k6_labels)
df['wiek_k8'] = pd.cut(df['wiek'], bins=wiek_k8, labels = wiek_k8_labels)

braki = [-1, -7, -8, -9]
kolumny = ['wiek', 'm6', 'm7', 'm8', 'm12', 'o1', 'o2', 'o3', 'czas_trwania_s']

czyste = df[kolumny].where(~df[kolumny].isin(braki))
z_df = czyste.apply(lambda x: (x - x.mean()) / x.std(ddof=1)).add_prefix("Z_")
df = pd.concat([z_df, df], axis=1)

etykiety = {
    'wiek': "Wiek w latach",
    'wiek_k4': "Grupa wiekowa respondenta w przedziałach '18-29', '30-44', '45-59', '60 i więcej'",
    'wiek_k6': "Grupa wiekowa respondenta w przedziałach '18-24', '25-34', '35-44', '45-54', '55-64', '65 i więcej'",
    'wiek_k8': "Grupa wiekowa respondenta w przedziałach '18-24', '25-29', '30-34', '35-39', '40-44', '45-49', '50-54', '55-59', '60 i więcej'",
    'm6': "Godziny pracy zarobkowej tygodniowo",
    'm7': "Przeciętne miesięczne zarobki netto",
    'm8': "Dochód netto gospodarstwa domowego",
    'm12': "Łączny staż pracy w latach",
    'o1': "Oczekiwane zarobki minimalne",
    'o2': "Oczekiwane zarobki w miarę zadowalające",
    'o3': "Oczekiwane zarobki bardzo zadowalające",
    'czas_trwania_s': "Czas trwania wywiadu w sekundach",
    'Z_wiek': "Wiek respondenta (wiek) - standardzacja Z",
    'Z_m6': "Godziny pracy zarobkowej tygodniowo (m6) - standaryzacja Z",
    'Z_m7': "Przeciętne miesięczne zarobki netto (m7) - standaryzacja Z",
    'Z_m8': "Dochód netto gospodarstwa domowego (m8) - standaryzacja Z",
    'Z_m12': "Łączny staż pracy w latach (m12) - standaryzacja Z",
    'Z_o1': "Oczekiwane zarobki minimalne (o1) - standaryzacja Z",
    'Z_o2': "Oczekiwane zarobki w miarę zadowalające (o2) - standaryzacja Z",
    'Z_o3': "Oczekiwane zarobki bardzo zadowalające (o3) - standaryzacja Z",
    'Z_czas_trwania_s': "Czas trwania wywiadu w sekundach (czas_trwania_s) - standaryzacja Z",
    'pz2_1': "(a) Czy obecnie nadal wykonuje Pan(i) tę pracę? / (b) Które z tych prac nadal Pan(i) wykonuje?",
    'pz2_2': "(a) Czy obecnie nadal wykonuje Pan(i) tę pracę? / (b) Które z tych prac nadal Pan(i) wykonuje?",
    'pz2_3': "(a) Czy obecnie nadal wykonuje Pan(i) tę pracę? / (b) Które z tych prac nadal Pan(i) wykonuje?",
    'pz2_4': "(a) Czy obecnie nadal wykonuje Pan(i) tę pracę? / (b) Które z tych prac nadal Pan(i) wykonuje?",
    'pz2_5': "(a) Czy obecnie nadal wykonuje Pan(i) tę pracę? / (b) Które z tych prac nadal Pan(i) wykonuje?",
    'kat': "Do której kategorii należy respondent wg jego pracy",
    'praca_gl': "Kody pracy głównej",
    "g21_isco": "Wykonywana praca: kod isco",
    "ank_plec": "Płeć ankietera (tekst K / M)",
    "ank_rok_ur": "Rok urodzenia ankietera",
    "ank_wykszt": "Wykształcenie ankietera",
    "ank_staz": "Staż pracy ankietera (lata)",
    "ank_typ": "Typ ankietera (tekst: CAPI / CATI",
    "ank_woj": "Województwo pracy ankietera (TERYT) (kod TERYT; puste dla ankieterów CATI (studio))"
}

print(len(etykiety))
poziomy_pomiaru = {
    'wiek': 'scale',
    'wiek_k4': "ordinal",
    'wiek_k6': "ordinal",
    'wiek_k8': "ordinal",
    'm6': "ordinal",
    'm7': "ordinal",
    'm8': "ordinal",
    'm12': "scale",
    'o1': "scale",
    'o2': "scale",
    'o3': "scale",
    'czas_trwania_s': "scale",
    'Z_wiek': "scale",
    'Z_m6': "scale",
    'Z_m7': "scale",
    'Z_m8': "scale",
    'Z_m12': "scale",
    'Z_o1': "scale",
    'Z_o2': "scale",
    'Z_o3': "scale",
    'Z_czas_trwania_s': "scale"
}

print(df.head().to_string())

with open("BKL 2025 synth – Kwestionariusz czysty.md", "r", encoding="utf-8") as plik:
    caly_tekst = plik.read()

wzorzec = r"\[(.*?)\]\s*(.+)"

wyniki = re.findall(wzorzec, caly_tekst)
print('-=======================-')

rows = []
with pdfplumber.open("BKL 2025 synth – Kwestionariusz czysty.pdf") as pdf:
    for page in pdf.pages[29:33]:
        table = page.extract_tables()[0]
        for row in table[1:]:
            vals = []
            for cell in row:
                if cell:
                    text = " ".join(cell.split())
                    if text and (not vals or vals[-1] != text):
                        vals.append(text)
            if vals:
                vals = (vals + [None] * 4)[:4]
                rows.append(vals)
df_tech = pd.DataFrame(rows, columns=["zmienna", "typ", "Opis", "Kody"])

zmienne = df.columns.tolist()
zmienne_czyste = []
# Wyciągam kodowe nazwy zmiennych bez ich szczegółowych podpunktów np. pz1_1, chcę mieć listę tylko z pz1
for zmienna in zmienne:
    podpunkty = zmienna.split('_')
    if podpunkty[0] not in zmienne_czyste:
        for czesci_kodu in podpunkty:
            try:
                czesci_kodu = int(czesci_kodu)
            except ValueError:
                zmienne_czyste.append(czesci_kodu)
                break

for i in range(len(zmienne_czyste)):
    zmienne_czyste[i] = zmienne_czyste[i].upper()

slownik_etykiet = {}
pytanie_precyzujace = {}

for i in range(len(wyniki)):
    if wyniki[i][0] in zmienne_czyste:
        slownik_etykiet[wyniki[i][0]] = wyniki[i][1]
    else:
        slownik_etykiet[wyniki[i][0]] = None
        pytanie_precyzujace[wyniki[i][0]] = wyniki[i][1]

pytanie_precyzujace = {
    klucz.replace('.', '_'): wartosc
    for klucz, wartosc in pytanie_precyzujace.items()
}


etykiety.update({
    klucz.lower(): wartosc
    for klucz, wartosc in pytanie_precyzujace.items()
    if klucz.lower() in df.columns
})

for klucz, wartosc in slownik_etykiet.items():
    if klucz.lower() in df.columns:
        etykiety[klucz.lower()] = wartosc
    for i in df.columns:
        if '_' in i:
            zmienna_posplitowana = i.split('_')
            numer = zmienna_posplitowana[1]
            if len(zmienna_posplitowana) == 3:
                suffix = zmienna_posplitowana[2]
                pelna_zmienna = klucz.lower() + '_' + numer + '_' + suffix
            else:
                pelna_zmienna = klucz.lower() + '_' + numer
            if pelna_zmienna in df.columns and pelna_zmienna not in etykiety:
                etykiety[pelna_zmienna] = wartosc

etykiety.update(df_tech.set_index('zmienna')["Opis"].to_dict())

zmienne_etykiety = list(etykiety)
zmienne_df = df.columns.tolist()
#sprawdzam jakie zmienne się nie dodały, żeby dodać je ręcznie w razie małej ilości
for zmienna in zmienne_etykiety:
    if zmienna not in zmienne_df:
        print(zmienna)

del etykiety['świętokrzyskie; 28 – warmińsko- mazurskie; 30 – wielkopolskie; 32 – zachodniopomorskie']
print(len(etykiety))
print(len(df.columns))

