BKL 2025 – Kwestionariusz

Uwagi wstępne

BKL 2025 ::: Badanie ludności (wersja syntetyczna)

Kwestionariusz - wersja skrócona, odpowiadająca zbiorowi danych.

W  nawiasach  klamrowych  {}  czerwoną  czcionką  są  instrukcje  do  skryptu  (nie  wyświetlane  w  czasie
wywiadu).

Kursywą instrukcje wyświetlane dla ankietera w CAPI / CATI / respondenta w CAWI.

Przy wystandaryzowanych blokach pytań i przy pytaniach wielokrotnego wyboru najpierw wymienione
są wszystkie itemy, a na koniec pod nimi kafeteria odpowiedzi.

Wskazane jest, by w pytaniach wielokrotnego wyboru z polami wyboru w wywiadach CAPI ankieter przy
odczytywaniu pytania pokazywał respondentom listę odpowiedzi.

Przy  pytaniach  dotyczących  czasu  kalendarzowego  (rok  rozpoczęcia  działalności  gospodarczej  itp.)  w
miarę  możliwości  dodać  pytania  weryfikujące  mało  prawdopodobne/niemożliwe  dane  (np.  gdy  z
odpowiedzi respondenta wynika, że rozpoczął działalność, mając 3 lata).

{OPRACOWANIE ZBIORU: zm. = nr pytania małymi literami, kropka → podkreślnik (G2.1 → g2_1); itemy
baterii / opcje wielokr. wyboru / pozycje rankingu: _nr itemu (PZ1 it. 3 → pz1_3); dopiski „inne – jakie?”
w zm. tekstowej _txt (np. pz7_13_txt); pola liczbowe wielopolowe z sufiksem opisowym (np. zg3_dni).
Wielokr. wybór: 0 – nie zaznaczono, 1 – zaznaczono, opcja niewyświetlona – puste.}

{KODY  SPECJALNE  (cały  zbiór):  -1  NIE  DOTYCZY,  -7  ODMOWA  ODPOWIEDZI,  -8  NIE  WIEM  /  TRUDNO
POWIEDZIEĆ (brzmienie wg pytania), -9 BRAK ODPOWIEDZI (pytanie wyświetlone, R. nie udzielił odp. –
pytania  bez  wymuszenia,  gł.  CAWI).  Pytanie  niezadane  (filtr,  tryb,  wywiad  przerwany)  –  puste  (NULL).
Pyt. otwarte: brak odp. = pusty tekst.}

{Pliki: tabela odpowiedzi (1 wiersz = 1 R., klucz id_resp); metadane wywiadu i dane ankieterów – patrz
Załącznik.}

Szanowni Państwo! Badanie Bilans Kapitału Ludzkiego, realizowane przez Uniwersytet Jagielloński oraz
Polską  Agencję  Rozwoju  Przedsiębiorczości,  poświęcone  jest  analizie  polskiego  rynku  pracy.  Pytania  w
ankiecie  dotyczą  jednak  nie  tylko  pracy  zawodowej,  ale  także  kwestii  związanych  z  wykształceniem,
przekonaniami dotyczącymi spraw ważnych, czy życia rodzinnego, które mogą mieć bardzo duży wpływ
na sytuację zawodową.

ZG: UDZIAŁ W BADANIU

ZG1.  Wypełniając  niniejszą  ankietę  wyraża  Pan(i)  zgodę  na  udział  w  badaniu.  Klauzula  informacyjna
została  dołączona  do  listu  zapowiedniego  wysyłanego  do  Pana(i)  pocztą  tradycyjną.  Ma  ją  także  przy
sobie ankieter.

Płeć i wiek

{Na początku płeć i wiek do ustalenia formy gramatycznej i kontroli zmiennych kalendarzowych}

[M1] - poprawna {CAWI: Proszę zaznaczyć swoją płeć.} {CAPI: Płeć respondenta:}
0. kobieta

1. mężczyzna

[M1] {CAWI: Proszę zaznaczyć swoją płeć.} {CAPI: Płeć respondenta:}

0. mężczyzna
1. kobieta

[M2] W którym roku się Pan(i) urodził(a)?

|__|__|__|__|

Rozgrzewka

Zanim  zaczniemy,  w  ramach  rozgrzewki  {CAPI:  przeczytam  Panu(-i)}  {CAWI:  proszę  przeczytać}  kilka
zestawów  słów.  W  każdym  zestawie  jest  pięć  słów.  Do  pierwszego  słowa  w  zestawie  proszę  wybrać
spośród kolejnych słowo o najbardziej podobnym znaczeniu. Na przykład: ZAMEK, forteca, mleko, kot,
miska. Poprawna odpowiedź to „forteca”. Jeśli nie jest Pan(i) pewien(-na) odpowiedzi  proszę zgadywać.

{Ankieter:  Gdy  wystąpią  wątpliwości  po  stronie  respondenta,  należy  spokojnie  wskazać:  rozgrzewkę
proszę potraktować jak quiz lub rozwiązywanie krzyżówki}

{Ankieter: zadbaj o to, aby nastój podczas testu słów był swobodny, zbliżony do zabawy, aby respondent
patrzył na ten element jako na urozmaicenie standardowej ankiety}

{Rotacja!  Pytania  TS1-TS6,  jak  również  słowa  w  ramach  poszczególnych  pytań,  podawać  w  losowej
kolejności dla każdego R.}

Na każdą odpowiedź jest limit czasu wynoszący 30 sekund.

[TS1] [treść objęta ograniczeniem publikacyjnym] … [TS6] [treść objęta ograniczeniem publikacyjnym]

{Wyniki TS1–TS6 nie są przekazywane w zbiorze; czas bloku – czas_ts w metadanych.}

Po tej rozgrzewce przejdźmy do tematu pracy zawodowej.

Praca zarobkowa – rodzaje pracy

[PZ1] Czy w ciągu ostatnich 12 miesięcy…?

{Przy każdej opcji wymusić odpowiedź tak/nie.}

1. … prowadził(a) Pan(i) własną działalność gospodarczą/rolniczą
2. … pomagał(a) Pan(i) nieodpłatnie w rodzinnej działalności gosp./rolniczej
3. … był(a) Pan(i) zatrudniona na umowę o pracę
4. … był(a) Pan(i) zatrudniona na umowę o dzieło lub zlecenie
5. … podejmował(a) Pan(i) pracę bez formalnej umowy

0. nie
1. tak

%%EOF [END_OF_DOCUMENT], <<<KONIEC>>>  ###EOF###.

{Jeśli w PZ1 wskazano „nie” przy wszystkich opcjach, przejść od razu do PZ5.}

{Jeśli w PZ1 wskazano „tak” przy jednej opcji, zapisać ją jako PRACĘ GŁÓWNĄ i zadać PZ2(a).}

{Jeśli w PZ1 wskazano „tak” przy więcej niż jednej opcji, zadać PZ2(b).}

{W PZ2 wyświetlać tylko opcje mające wartość 1 w PZ1, przy każdej opcji wymusić odpowiedź tak/nie.}

{Jeśli w PZ1 wskazano „tak” przy jednej opcji → PZ2(a); przy więcej niż jednej → PZ2(b). W zbiorze oba
warianty w PZ2_1–PZ2_5.}

[PZ2(a)] Czy obecnie nadal wykonuje Pan(i) tę pracę? / [PZ2(b)] Które z tych prac nadal Pan(i) wykonuje?

{Proszę zaznaczyć także wtedy, gdy {CAPI: R jest} {CAWI: jest Pan(i)} obecnie na urlopie, zwolnieniu
lekarskim itp.}

1. własna działalność gospodarcza/rolnicza
2. nieodpłatna pomoc w rodzinnej działalności gospodarczej/rolniczej
3. umowa o pracę
4. umowa o dzieło lub zlecenie
5. bez formalnej umowy

0. nie
1. tak

{Jeśli w PZ1 wskazano „tak” tylko przy jednej opcji, ale w PZ2 ma ona zero, przejść do PZ6.}

{Jeśli w PZ1 wskazano „tak” przy więcej niż jednej opcji, ale w PZ2 mają one wszystkie zero, przejść do
PZ4.}

{Jeśli w PZ2 wskazano „tak” tylko przy jednej opcji, zapisać ją jako PRACĘ GŁÓWNĄ i przejść do PZ6.}

{Jeśli w PZ2 wskazano „tak” przy więcej niż jednej opcji, zadać pytanie PZ3, wyświetlając tylko opcje
wskazane w PZ2.}

{To jest pytanie jednokrotnego wyboru.}

[PZ3] Którą z aktualnie wykonywanych prac uważa Pan(i) za główną, czyli taką, którą chciał(a)by Pan(i)
zachować, gdyby z pozostałych musiał(a) zrezygnować?

1. własna działalność gospodarcza/rolnicza
2. nieodpłatna pomoc w działalności rodzinnej
3. umowa o pracę
4. umowa o dzieło lub zlecenie
5. bez formalnej umowy

{Opcję wskazaną w PZ3 zapisać jako PRACĘ GŁÓWNĄ i przejść do PZ6.}

{Jeśli w PZ1 wskazano „tak” dla więcej niż jednej opcji, ale w PZ2 mają one wszystkie zera, zadać PZ4,
wyświetlając tylko opcje wskazane na „tak” w PZ1.}

{To jest pytanie jednokrotnego wyboru.}

[PZ4] Która z prac wykonywanych w ostatnich 12 mies. była Pana(-i) ostatnią?

{Jeśli w tym samym czasie zakończył(a) Pan(i) więcej niż jedną pracę, proszę wskazać tę, którą chciał(a)by
Pan(i) zachować, gdyby z pozostałych musiał(a) zrezygnować.}

1. własna działalność gospodarcza/rolnicza
2. nieodpłatna pomoc w działalności rodzinnej
3. umowa o pracę
4. umowa o dzieło lub zlecenie
5. bez formalnej umowy

{Opcję wskazaną w PZ4 zapisać ją jako PRACĘ GŁÓWNĄ i przejść do PZ6.}

{Jeśli w PZ1 są same zera.}

[PZ5] Czy w ogóle kiedykolwiek pracował(a) Pan(i) zawodowo?

0. nie {Przejść do F2.}

1. tak

2. tylko w młodości

[PZ5.1] Jaka była forma Pana(-i) ostatniego zatrudnienia?

{Jeśli w tym samym czasie zakończył(a) Pan(i) więcej niż jedną pracę, proszę wskazać tę, którą chciał(a)by
Pan(i) zachować, gdyby z pozostałych musiał(a) zrezygnować.}

1. własna działalność gospodarcza/rolnicza
2. nieodpłatna pomoc w działalności rodzinnej
3. umowa o pracę
4. umowa o dzieło lub zlecenie
5. bez formalnej umowy

{Opcję wskazaną w PZ5.1 zapisać ją jako PRACĘ GŁÓWNĄ.}

{Jeśli przynajmniej jedna jedynka w PZ1 albo jedynka w PZ5.}

[PZ6] Kiedy ostatnio wykonywał(a) Pan(i) tę pracę?

miesiąc |__|__| rok |__|__|__|__|

{PYTANIA KONTROLNE} W PZ6 potrzebujemy znać miesiąc i rok, kiedy respondent ostatni raz wykonywał
pracę, więc na to pytanie muszą odpowiedzieć wszyscy respondenci z kategorii: A – aktualnie pracujący,
B – niepracujący aktualnie, ale pracujący w ostatnich 12 miesiącach, C – pracujący dawniej niż w
ostatnich 12 miesiącach.

A (aktualnie pracujący) {SKRYPT: jeśli [MIESIĄC WYWIADU] MINUS 2, to wyświetl} {monit wyświetlamy
tylko wtedy, gdy respondent jako miesiąc ostatniego wykonywania pracy poda jakikolwiek miesiąc poza
miesiącem bieżącym i poprzednim} DOPYT_PZ6.A1. Zaznaczył(a) Pan(i), że aktualnie pracuje, a podana

data to przynajmniej dwa miesiące temu. Zgadza się?” 1. TAK {SKRYPT: przejście dalej} 2. NIE – prosimy o
poprawienie daty…

B (niepracujący aktualnie, ale pracujący w ostatnich 12 miesiącach) {SKRYPT: jeśli [MIESIĄC WYWIADU]
[ROK WYWIADU] MINUS 1, to wyświetl} DOPYT_PZ6.B1. Zaznaczył(a) Pan(i), że pracował(a) w ostatnich
12 miesiącach, a wpisana data to ponad rok temu. Zgadza się? 1. TAK {SKRYPT: przejście dalej} 2. NIE –
prosimy o poprawienie daty…

C (pracujący dawniej niż w ostatnich 12 miesiącach) DOPYT_PZ6.C1 / C2 / C3 – {SKRYPT: jak w wersji
pełnej kwestionariusza; jeśli DOPYT_PZ6.C2=1 przypisz do kategorii B}

{Odpowiedzi na monity DOPYT_PZ6 nie są zapisywane w zbiorze. Miesiąc nieustalony przy podanym
roku – kod -9 w PZ6_M.}

{Jeśli w PZ2 same zera, ale przynajmniej jedna jedynka w PZ1, albo jedynka w PZ5.}

[PZ7] Jakie były powody zakończenia tej pracy?

{Pytanie wielokrotnego wyboru z polami wyboru do zaznaczenia.}

{CAPI: {Sugestia: pokazać respondentowi listę odpowiedzi.}}

1. redukcja zatrudnienia lub likwidacja firmy
2. {Jeśli ostatnio umowa o pracę, dzieło/zlecenie: Jeśli (PZ1_3=1 & PZ2_3=0) LUB (PZ1_4=1 & PZ2_4=0)
LUB PZ5.1=3 LUB PZ5.1=4} wygaśnięcie umowy
3. {Jeśli ostatnio własna działalność: Jeśli (PZ1_1=1 & PZ2_1=0) LUB PZ5.1=1} zła sytuacja finansowa
firmy
4. brak perspektyw rozwoju
5. złe relacje z ludźmi
6. chęć wykonywania innej pracy
7. niskie zarobki
8. stan zdrowia
9. wiek
10. opieka nad dzieckiem
11. opieka nad inną bliską osobą
12. podjęcie nauki
13. inny powód – jaki?
16. Brak równowagi z życiem prywatnym

14. atak kosmitów
15. szef idiota

{Po zakończeniu sekcji wstępnej R przypisany jest do jednej z czterech grup ze względu na to kiedy
ostatnio pracował: A: aktualnie pracuje, B: aktualnie nie pracuje, ale miał pracę w ostatnich 12 mies., C:
aktualnie nie pracuje i nie pracował w ostatnich 12 mies., ale miał pracę dawniej, D: nigdy nie pracował}

{Pracujący z kategorii A, B i C przypisani są dodatkowo do formy zatrudnienia ich głównej pracy: P:
prowadzący własną działalność, R: nieodpłatna pomoc w działalności rodzinnej, E: zatrudnieni na etat
(umowa o pracę) – choćby na część etatu, U: umowa o dzieło/zlecenie (cywilnoprawna), N: bez
formalnej umowy (praca nieformalna}

Forma zatrudnienia:

teraz A

12 mies. B

dawniej C

wcale D

Własna działalność gosp. (przedsiębiorcy) P

Nieodpłatna pomoc w działalności rodzinnej R

Umowa o pracę (etat) E

Umowa o dzieło/zlecenie U

Bez formalnej umowy N

Brak -

AP

AR

AE

AU

AN

BP

BR

BE

BU

BN

CP

CR

CE

CU

CN

D

{SKRYPT – zmienne wyliczane zapisywane w zbiorze: KAT (tekst: A/B/C/D, jak wyżej) oraz PRACA_GL
(forma PRACY GŁÓWNEJ, kody jak w PZ3: 1–5). Dla D: KAT=D, PRACA_GL puste.}

Praca zawodowa – szczegóły pracy głównej

Uwaga: Respondenta należy poinformować, że dalsze pytania dot. będą ustalonej we wstępnym bloku
pracy głównej.

Kolejne pytania dotyczą Pana(-i) głównej pracy.

{W razie jakichkolwiek wątpliwości przez pracę główną należy rozumieć tę, którą {CAPI: R.} chciał(a)by
{CAWI: Pan(i)} zachować, gdyby z innych musiał zrezygnować.}

{Konieczne wariantowanie treści pytań w zależności od: 1) formy zatrudnienia: PREUN 2) czasu
ostatniego wykonywania pracy: czas teraźniejszy (A) albo przeszły (BC) Np. oznaczenie {E / AB}
zapowiada pytanie odnoszące się do osób, których główna praca to praca na umowę o pracę (etat) i
które albo wykonują ją aktualnie (wtedy pytanie należy zadać w czasie teraźniejszym), albo wykonywały
ją w ostatnich 12 miesiącach (wtedy pytanie należy zadać w czasie przeszłym).}

{E / AB}

[G1] Czy jest Pan(i) zatrudniony(-a) na czas określony czy nieokreślony?

0. nieokreślony

1. określony

2. To zależy od pory roku

{E / AB}

[G2] Na pełny etat, czy część etatu?

0. pełny etat
1. część etatu

[G2] - poprawna Na pełny etat, czy część etatu?

0. część etatu

1. pełen etat

{E / AB} {Jeżeli G2=1 „na część etatu”}

[G2.1] Jaką część?

|__|__| / |__|__|__|

{N / AB}

[G6] Dlaczego nie podpisał(a) Pan(i) umowy formalnej?

{Pytanie wielokrotnego wyboru z polami wyboru do zaznaczenia.}

{CAPI: {Sugestia: pokazać respondentowi listę odpowiedzi.}}

1. za wysokie podatki
2. druga strona nie chciała podpisania umowy
3. nie chciałem(-am) utracić świadczeń lub zasiłków
4. była to praca dla rodziny lub znajomych
5. była to tylko drobna, dorywcza praca
6. inny powód (jaki?)

{PRE / A}

[G12] W którym roku rozpoczął(-ęła) Pan(i) aktualną pracę? {kontrola z rokiem ur.}

{W przypadku działalności, chodzi o rok rozpoczęcia pracy, a niekoniecznie o rok założenia firmy, jeśli np.
R przejął wcześniej funkcjonującą firmę od kogoś innego. W przypadku pracy etatowej chodzi o
zatrudnienie u obecnego pracodawcy, niezależnie od formy umowy czy zajmowanego stanowiska.}

|__|__|__|__|

{PRE / A} {Jeżeli G12 = 2024, zadać pytanie G12.1}

{Jeżeli G12 < 2024, automatycznie zaznaczyć 1}

{Jeżeli G12 = 2025, automatycznie zaznaczyć 0 – poprawka po pilotażu}

[G12.1] Czy wykonuje Pan(i) tę pracę od przynajmniej 12 miesięcy?

0. nie
1. tak

{PREN / AB} (N pod warunkiem, że G11 = 1 pracuje dla firmy, instytucji lub organizacji.}

[G13] W jakiej branży działa Pana(-i) firma /firma rodzinna /zakład pracy? Jeśli w kilku, proszę wskazać
główną.

{Wspomaganie odpowiedzi listą prekodowaną; jeśli R. nie jest w stanie wskazać od razu pozycji z listy
prekodowanej – zapisać dokładnie i po wywiadzie zakodować}

Kod PKD: |__|__|.|__| {zm. G13_PKD, tekst, kodowanie po wywiadzie}

{E / AB}

[G16] Ile mniej więcej wszystkich osób pracuje w Pana(-i) {G14=1,2: firmie} {G14=3: instytucji} {G14=4:
organizacji}, uwzględniając wszystkie oddziały i placówki?

1. poniżej 10 osób
2. 10 do 49 osób
3. 50 do 249 osób
4. 250 lub więcej
-8. NIE WIEM
6. Pracuje sam, nikogo nie zatrudniam

-420. Brak danych przez odmowę odpowiedzi

{P / AB}

[G19] Czy zatrudnia Pan(i) kogoś na stałe?

0. nie

1. tak 2. Tylko sezonowo

{P / AB}

[G19.1] Ile osób? Chodzi o liczbę osób zatrudnionych bez względu na formę umowy i wymiar czasu.

JEŚLI NIE ZNA DOKŁADNEJ LICZBY, POPROSIĆ O PRZYBLIŻENIE.

JEŚLI NIE WIE WPISAĆ -8

|__|__|__|__|__| osób

-8. NIE WIE

{Pytania G21.1-3 dążą do ustalenia zawodu wg polskiej adaptacji klasyfikacji ISCO-08. Pyt. G21.1
powinno być wspomagane prekodowaną listą zgodną z aktualną wersją „Klasyfikacji Zawodów i
Specjalności na potrzeby rynku pracy”.}

{PREUN / ABC}

[G21.1] Jaką pracę Pan(i) wykonuje? Jak się nazywa Pana(i) zawód lub zajęcie? (Jeśli w ramach swojego
głównego zatrudnienia wykonuje Pan(i) kilka rodzajów pracy, proszę wskazać ten dla Pana(-i)
najważniejszy.)

{Zadać, jeśli zawodu nie udało się ustalić jednoznacznie w pyt. G21.1.}

{PREUN / ABC}

[G21.2] Co Pan(i) robi w pracy? Jakie są Pana(-i) główne obowiązki?

[G21.3] – w zbiorze tylko kod: Kod ISCO: |__|__|__|__|__|__| {zm. G21_ISCO, tekst 6 znaków,
kodowanie po wywiadzie}

{PREUN / AB}

[G22] Gdzie wykonuje Pan(i) swoją pracę? Można wskazać więcej niż jedno miejsce.

{Pytanie wielokrotnego wyboru z polami wyboru do zaznaczenia.}

{CAPI: {Sugestia: pokazać respondentowi listę odpowiedzi.}}

1. w domu
2. w biurze
3. na świeżym powietrzu
4. w pojeździe (np. samochód, pociąg, samolot, statek)
5. u klienta
6. w zakładzie przemysłowym (np. hala produkcyjna, magazyn)
7. w placówce handlowej lub usługowej (np. sklep, salon, warsztat)
8. w placówce medycznej lub edukacyjnej (np. szkoła, szpital)
9. praca mobilna (w wielu miejscach, częste przemieszczanie się)
10. w innym miejscu (proszę podać jakim)

{PREUN / AB} {Jeśli G22=1: w domu}

[G22.1] Jaką część Pana(-i) czasu pracy stanowi praca wykonywana w domu? Proszę wpisać wartość
procentową, albo liczbę dni w tygodniu bądź miesiącu, jak Panu(-i) wygodniej.

|__|__|__| % ALBO |__|__| dni w tygodniu ALBO |__|__| dni w miesiącu

{PREUN / AB}

[G23] Jaki jest Pana(-i) typowy harmonogram pracy? Pracuje Pan(i):

{CAPI: {Sugestia: pokazać respondentowi listę odpowiedzi.}}

{Jeśli P: własna działalność: {Prawdopodobne są opcje 6 i 7, zadbać, żeby R był ich świadom.}}

1. w stałych godzinach w ciągu dnia
2. w stałych godzinach w ciągu nocy
3. w regularnym trybie zmianowym, rano albo po południu
4. w regularnym trybie zmianowym, czasem dniem, czasem nocą
5. w ramach elastycznego czasu pracy (ruchoma godzina rozpoczęcia)
6. w nieregularnych godzinach według potrzeb pracodawcy lub klienta
7. w nieregularnych godzinach wedle własnego uznania
8. inaczej – jak?

{E / AB}

[G24] Czy ma Pan(i) w pracy bezpośredniego przełożonego?

0. nie
1. tak

{E / AB} {Jeśli G24=1 tak}

[G24.1] Czy jest to kobieta, czy mężczyzna?

0. mężczyzna
1. kobieta

[G24.1] - Poprawna Czy jest to kobieta, czy mężczyzna?

0. kobieta
1. mężczyzna

{PREUN / AB}

[G27] Biorąc wszystko pod uwagę, samą pracę, jej warunki i zarobki, na ile ta praca Panu(-i) odpowiada?

1. bardzo nie odpowiada
2. raczej nie odpowiada
3. ani odpowiada, ani nie odpowiada
4. raczej odpowiada
5. bardzo odpowiada

{PRE / A} {Jeśli G12.1 = 1 tak, wykonuje tę pracę od przynajmniej 12 miesięcy}

[G32] Czy w ciągu ostatnich 12 miesięcy sytuacja Pana(-i) {PR: firmy/gospodarstwa} {E: zakładu pracy}…

1. znacznie się pogorszyła
2. trochę się pogorszyła
3. pozostała bez zmian
4. trochę się polepszyła
5. znacznie się polepszyła
-8. TRUDNO POWIEDZIEĆ (nie czytać)

{PREN / A}

[G34] Czy myśli Pan(i), że przez najbliższe 12 miesięcy nadal będzie Pan(i) {P: prowadzić tę działalność}
{R: pomagać w tej działalności} {E: pracować w tym zakładzie} {N: wykonywać tę pracę}?

0. nie
1. tak
-8. TRUDNO POWIEDZIEĆ (nie czytać)

Zawody a płeć

{Nie zadajemy R. z kategorii D}

[F1] Kto, Pana(-i) zdaniem, bardziej nadaje się do pracy w zawodzie, który Pan(i) {A: wykonuje}{BC:
wykonywał(a)}?

{Skalę odpowiedzi najlepiej zaprezentować w poziomie.}

1. zdecydowanie kobiety
2. raczej kobiety
3. bez różnicy kobiety i mężczyźni
4. raczej mężczyźni
5. zdecydowanie mężczyźni

[F1.1] Dlaczego Pan(i) tak uważa?

{Eksperyment dot. feminatywów – F2 – nie jest przekazywany w tej wersji zbioru}

Praca za granicą

{Jeśli PZ5 = 0: nigdy nie pracował zarobkowo, przejść do CU1.}

[ZG1] Czy kiedykolwiek pracował(a) Pan(i) zarobkowo za granicą?

0. nie
1. tak

{Jeżeli ZG1=1: tak, kiedykolwiek pracował za granicą}

[ZG2] Kiedy miało to miejsce ostatni raz? Proszę podać rok powrotu do Polski.

rok: |__|__|__|__|

Rok nie może być niższy od M2, a w przypadku kiedy X = rok_badania minus M2 < 15, wyświetlić monit
„Miał(a) Pan(i) wtedy X lat. Zgadza się?”

{Jeżeli ZG1=1: tak, kiedykolwiek pracował za granicą}

[ZG3] Ile trwał najdłuższy okres Pana(-i) pracy za granicą? Proszę podać w przybliżeniu liczbę lat,
miesięcy albo dni.

Poniżej miesiąca: |__|__| dni / Poniżej roku: |__|__| miesięcy / Powyżej roku: |__|__| lat

Rok nie może być niższy od M2, a w przypadku kiedy X = rok_badania minus M2 < 15, wyświetlić monit
„Miał(a) Pan(i) wtedy X lat. Zgadza się?”

{Jeżeli wg informacji w ZG3 pracował za granicą przynajmniej 6 miesięcy}

[ZG4] Dlaczego zdecydował(a) się Pan(i) wrócić do Polski?

{SKRYPT: Pytanie zadajemy wszystkim respondentom, którzy pracowali}

[ZG5] A czy w najbliższych 12 miesiącach zamierza Pan(i) pracować zarobkowo za granicą?

0. nie
1. tak
-8. TRUDNO POWIEDZIEĆ (nie czytać)

Współpraca z cudzoziemcami

[CU1] Jaka jest Pana(-i) narodowość?

{CAPI: {Nie czytać, tylko zaznaczyć wg spontanicznej odpowiedzi R.}}

1. polska
2. ukraińska
3. inna, jaka? ….

{Jeśli PZ5 = 0: nigdy nie pracował zarobkowo, po zadaniu CU1 przejść do bloku K „Kompetencje”.}

{Resztą bloku CU zadawać tylko grupom A: aktualnie pracujący i B: pracujący w ostatnich 12 miesiącach.}

{Jeśli CU1=1 narodowość polska}

[CU2] Czy na co dzień w pracy ma Pan(i) kontakt z osobami innej narodowości niż polska?

{Pytanie nie dotyczy kontrahentów.}

0. nie
1. tak, ze współpracownikami
2. tak, z klientami
3. tak, zarówno ze współpracownikami, jak i klientami

{Jeśli CU2=1,2,3 tak}

[CU2.1] Jakiej narodowości są to osoby?

{CATI: Zapisz po przecinku.}

{Najlepiej autouzupełnianie z prekodowanej listy.}

{Jeśli CU1=1 narodowość polska oraz CU2=1,3 ma współpracowników obcokrajowców}

[CU3] Jak układają się Pana(-i) relacje ze współpracownikami obcokrajowcami?

1. bardzo źle
2. raczej źle
3. ani dobrze, ani źle / różnie
4. raczej dobrze
5. bardzo dobrze

[CU3.1] Dlaczego?

{CATI: Zanotuj możliwie krótko po przecinku.}

{Jeśli CU1=1 narodowość polska}

[CU6] Czy obawia się Pan(i) utraty swojej pracy lub obniżki zarobków z powodu konkurencji ze strony
obcokrajowców?

1. zdecydowanie nie
2. raczej nie
3. trudno powiedzieć
4. raczej tak
5. zdecydowanie tak

Odczucia związane z pracą

{A: Aktualnie pracujący}

[OD] Kolejne stwierdzenia dotyczą różnych aspektów pracy. Proszę ocenić, na ile pasują one do Pana(-i)
sytuacji, używając skali od 1 („zdecydowanie nie”) do 5 („zdecydowanie tak”).

{Losowa rotacja itemów.}

1. {Nie wyświetlać kategorii P, gdy G19=0 nie zatrudniają nikogo} Czuję, że moja praca jest doceniana
przez współpracowników/przełożonych.
2. Czuję, że praca szkodzi mojemu zdrowiu.
3. Moja praca jest dla mnie pasją.
4. Praca zostawia mi sporo czasu dla siebie i bliskich.
5. Kiedy w pracy pojawia się problem, to ja wychodzę z inicjatywą, jak go rozwiązać.
6. W pracy jestem pochłonięty(-a) tym, co robię.
7. W pracy często muszę wykonywać zadania, które są zbyt proste w stosunku do moich umiejętności.
8. {Jeśli pracownik najemny: EUN} Mój pracodawca jest otwarty na moje potrzeby.
9. W pracy ciągle uczę się nowych rzeczy.
10. Czuję się wypalony(-a) przez moją pracę.
11. W pracy zwracam uwagę, aby moje działania jak najmniej szkodziły środowisku.
12. {PE} Z dumą mogę powiedzieć innym, że {P: prowadzę swoją własną działalność} {E: jestem częścią}
{G14=1,2: firmy} {G14=3: instytucji} {G14=4: organizacji}, w której pracuję.
13. W pracy czuję się pełen(-na) energii.
14. W pracy często proponuję, jak zrobić coś lepiej, w inny sposób niż dotychczas.

1. zdecydowanie nie
2. raczej nie
3. trudno powiedzieć
4. raczej tak
5. zdecydowanie tak

{Item niewyświetlony – puste.}

Zadowolenie z pracy

{AB: Aktualnie pracujący i pracujący w minionych 12 miesiącach}

[ZA2] Czy polecił(a)by Pan(i) osobie znajomej {E: pracę w firmie/instytucji, w której Pan(i) pracuje}{UN:
pracę dla zleceniodawcy, dla którego Pan(i) pracuje}{PR: prowadzenie takiej działalności, jak Pana(-i)}?
Proszę użyć skali od 0 („zdecydowanie nie polecił(a)bym”) do 10 („zdecydowanie polecił(a)bym”).
Poprawka – ostateczna wersja, jest kodowana odwrotnie od 0 („zdecydowanie polecił(a)bym”) do 10 („zdecydowanie nie polecił(a)bym”) (brać pod uwagę przy eksporcie).

0. zdecydowanie nie polecił(a)bym
1.
2.
3.
4.
5.
6.
7.
8.
9.
10. zdecydowanie polecił(a)bym
-1. NIE DOTYCZY

Kompetencje

[K] Teraz przeczytam Panu(-i) kilka typów zadań, jakie trzeba czasem wykonać w pracy. Proszę wyobrazić
sobie takie zadanie i odpowiedzieć, w jakim stopniu odpowiadałoby ono Pana(-i) umiejętnościom…

{Losowa kolejność itemów.} {Kolejność zapisywana w metadanych: kolejnosc_k}

{Jeśli {CAPI: R.} nigdy nie wykonywał(a) {CAWI: Pan(i)} danej czynności, {CAPI: powinien(-nna)} {CAWI:
proszę} sobie po prostu wyobrazić, że ma ją {CAWI: Pan(i)} wykonać.}

{CAPI: {Sugestia: pokazać respondentowi listę odpowiedzi.}}

1. Trzeba przeanalizować dostępne dane i podsumować płynące z nich wnioski.
2. Trzeba sprawdzić, czy przedstawione w internecie informacje dotyczące konkurencyjnej firmy są
prawdziwe.
3. Trzeba wyjaśnić komuś, jak wykonać dość skomplikowane zadanie.
4. Trzeba zacząć samodzielnie posługiwać się nowym programem komputerowym.
5. Trzeba napisać tekst opisujący ważne wydarzenie na stronę internetową firmy.
6. Trzeba przekonać niezdecydowanych do rozwiązania, które jest pożyteczne, ale kosztowne.
7. Trzeba stanowczo zażądać od kogoś dostosowania się do przyjętych reguł współpracy.
8. Trzeba jasno wyrazić swoje zdanie podczas spotkania zespołu, wiedząc, że nie spodoba się to
większości obecnych.
9. Trzeba rozmontować urządzenie techniczne i wymienić w nim zepsutą część.
10. Trzeba znaleźć, pobrać i uruchomić darmową aplikację na telefon.
11. Trzeba pokierować pracą zespołu i wziąć odpowiedzialność za terminowe wykonanie zadania.
12. Trzeba obliczyć, który model urządzenia opłaca się kupić spośród kilku wariantów różniących się
ceną, wydajnością, kosztem obsługi i rabatem przy zakupie większej liczby egzemplarzy.

1. bardzo małym
2. małym
3. średnim
4. dużym
5. bardzo dużym

Emerytura

{Blok zadajemy, jeżeli rok_badania minus M2 >= 44. TEN WARUNEK ODNOSI SIĘ DO WSZYSTKICH PYTAŃ
W BLOKU!} Dla badania w roku 2025 jest to równoznaczne z warunkiem M2<=1981

Kolejne pytania dotyczą kwestii emerytalnych.

{Jeżeli nie w wieku emerytalnym, czyli kobiety <60 lat, mężczyźni <65 lat; na podstawie M2.} JEŚLI M1=1
i M2>1965 (kobieta urodzona po 1965 r., czyli poniżej 60 r.ż.) LUB JEŚLI M1=0 i M2>1960 (mężczyzna
urodzony po 1960 r., czyli poniżej 65 r.ż.)

[E1] Czy ma Pan(-i) możliwość rozpocząć pobieranie emerytury przed {kobiety: 60. / mężczyźni: 65.}
rokiem życia?

0. nie→ przejść do E4
1. tak
-8. NIE WIEM

{E1=-8 traktować jak E1=0}

{Pytanie dla osób w wieku emerytalnym oraz młodszych osób mających prawo do emerytury} JEŚLI
M1=1 i M2<1966 LUB JEŚLI M1=0 i M2<1961 LUB JEŚLI M1=1 i M2>1965 ORAZ E1=1 LUB JEŚLI M1=0 i
M2>1960 ORAZ E1=1.

[E2] Czy pobiera Pan(i) emeryturę?

0. nie
1. tak→ przejść E5

{Jeżeli w wieku emerytalnym, ale nie pobiera emerytury} JEŚLI M1=1 i M2<1966 ORAZ E2=0 LUB JEŚLI
M1=0 i M2<1961 ORAZ E2=0

[E3] Czy ma Pan prawo do pobierania emerytury / uprawnienia emerytalne?

0. nie
1. tak
-8. NIE WIEM

{Pytanie dla: osób w wieku emerytalnym mających prawo do emerytury, ale niepobierających
emerytury; młodszych osób niepobierających emerytury} JEŚLI (wiek emerytalny) ORAZ E2=0 ORAZ E3=1
LUB (poniżej wieku emerytalnego) ORAZ (E1=0 LUB E2=0)

[E4] W jakim wieku planuje Pan(-i) rozpocząć pobieranie emerytury?

|__|__| lat

-8. NIE WIEM/TRUDNO POWIEDZIEĆ

{Po tym pytaniu przejść do E10}

{Jeżeli pobiera emeryturę} JEŚLI E2=1

[E5] Od którego roku pobiera Pan(i) emeryturę?

|__|__|__|__|

-8. NIE PAMIĘTAM

{Jeżeli nie pracuje} Tutaj stosuje się warunek dla całego bloku E (Respondent w wieku 45 lat lub więcej)
oraz dodatkowy warunek przynależności do kat. B, C lub D na podstawie bloku PZ.

[E10] Czy zamierza Pan(-i) jeszcze pracować zawodowo?

0. nie  pominąć E11
1. tak  przejść do E11

{Pytanie dla pracujących oraz niepracujących, którzy jeszcze zamierzają pracować; kontrola z wiekiem w
oparciu o M1.} JEŚLI R. należy do grupy A LUB JEŚLI R. należy do grup B/C/D ORAZ E10=1

[E11] W jakim wieku planuje Pan(i) definitywnie zakończyć pracę zawodową?

|__|__| lat {nie może być niższy od rok_badania minus M2.}

99. jak najpóźniej
-8. NIE WIEM/TRUDNO POWIEDZIEĆ

Wartości

Dalej będą krótkie opisy różnych ludzi. W jakim stopniu każda z tych osób jest lub też nie jest podobna
do Pana(-i).

{Dopasować formę gramatyczną do płci R.}

{CAPI: {Sugestia: pokazać R. listę odpowiedzi.}}

[WA1] Ważne jest dla niego/niej wymyślanie nowych rzeczy i twórcze podejście. Lubi robić wszystko na
swój własny, oryginalny sposób.

[WA2] Ważne jest dla niego/niej to, aby być bogatym. Chce mieć dużo pieniędzy i różnych kosztownych
przedmiotów.

[WA3] Uważa, że ludzie powinni postępować zgodnie z nakazami. Sądzi, że ludzie powinni zawsze
stosować się do zasad i przepisów, nawet gdy nikt nie widzi tego, co robią.

[WA4] Ważne jest dla niego/niej, aby sam(a) podejmował(a) decyzje w swoich własnych sprawach. Lubi
wolność i niezależność od innych.

[WA5] Ważne jest dla niego/niej odnoszenie znaczących sukcesów. Ma nadzieję, że ludzie docenią
jego/jej osiągnięcia.

[WA6] Ważne jest dla niego/niej, aby być lojalnym wobec przyjaciół. Chce poświęcić się dla bliskich sobie
osób.

[WA7] Jest głęboko przekonany(-a), że ludzie powinni dbać o przyrodę. Ważna jest dla niego/niej troska
o środowisko naturalne.

[WA8] Poszukuje okazji, aby zabawić się. Ważne jest dla niego/niej, aby robić to, co sprawia mu/jej
przyjemność.

[WA9] Ważny jest dla niego/niej dobry poziom życia jego/jej rodziny. Gotów/Gotowa jest pracować
ponad siły, aby go zapewnić.

1. bardzo podobny(-a) do mnie
2. podobny(-a) do mnie
3. w pewnym stopniu podobny(-a) do mnie
4. tylko trochę podobny(-a)
5. niepodobny(-a) do mnie

6. zupełnie niepodobny(a)
-8. NIE WIEM

[WA10] Jak określił(a)by Pan(i) swoje poglądy w sferze obyczajowej na skali od 0 do 10, gdzie 0 oznacza
przywiązanie do tradycyjnych wartości, a 10 otwarcie na zmieniające się normy?

0. przywiązanie do tradycyjnych wartości
1.
2.
3.
4.
5. (jestem pośrodku)
6.
7.
8.
9.
10. otwarcie na zmieniające się normy
-8. nie potrafię tak określić swoich poglądów

[WA11] Jaki rodzaj państwa bardziej by Panu(-i) odpowiadał? Proszę określić na skali od 0 do 10, gdzie 0
oznacza, że są niskie podatki i ludzie samodzielnie dbają o swój dobrobyt, a 10, że są wysokie podatki i to
państwo odpowiada za zapewnienie ludziom dobrobytu?

0. niskie podatki i ludzie samodzielnie dbają o swój dobrobyt
1.
2.
3.
4.
5. (jestem pośrodku)
6.
7.
8.
9.
10. wysokie podatki i to państwo odpowiada za zapewnienie ludziom dobrobytu
-8. nie potrafię tak określić swoich poglądów

[WA12] Jak określił(a)by Pan(i) swoje poglądy polityczne na skali od 0 do 10, gdzie 0 oznacza lewicę, a 10
prawicę?

0. lewica
1.
2.
3.
4.
5. (jestem pośrodku)
6.
7.

8.
9.
10. prawica
-8. nie potrafię tak określić swoich poglądów

[WA13] Czy uważa się Pan(i) za osobę związaną, czy też niezwiązaną z określoną religią, kościołem,
wyznaniem?

0. tak, związaną
1. niezwiązaną

[WA14] Poza sytuacjami szczególnymi, takimi jak śluby czy pogrzeby, mniej więcej jak często bierze
Pan(i) obecnie udział w mszach, nabożeństwach lub spotkaniach religijnych?

{CAPI: {Dopasować odpowiedź do spontanicznej wypowiedzi R., w razie potrzeby pokazać listę
odpowiedzi.}}

1. wcale
2. rzadziej niż raz do roku
3. mniej więcej raz lub dwa w roku
4. kilka razy w roku
5. mniej więcej raz w miesiącu
6. dwa-trzy razy w miesiącu
7. co tydzień
8. częściej niż raz w tygodniu

Wolontariat

[V1] Czy w ciągu ostatnich 12 miesięcy pracował(a) Pan(i) nieodpłatnie jako wolontariusz(ka) dla jakiejś
organizacji bądź instytucji?

0. nie
1. tak, raz bądź dwa
2. tak, kilka razy
3. tak, więcej niż kilka razy

Szukanie pracy

Wróćmy teraz do kwestii zawodowych.

[S1] {BCD: Jeśli obecnie nie pracuje} Czy obecnie poszukuje Pan(i) pracy zarobkowej? / {A: Jeśli obecnie
pracuje} Czy obecnie poszukuje Pan(i) jakiejś pracy poza tą, którą Pan(i) wykonuje?

0. nie {przejść do O1}
1. tak

[S2] Od ilu miesięcy lub lat aktywnie poszukuje Pan(i) {A: jeśli pracuje: innej} pracy?

ok. |__|__|__| miesięcy albo ok. |__|__| lat

Liczba lat X nie może być większa od rok_badania minus M2 minus 15.

[S3] Czy w ciągu ostatnich 30 dni szukał(a) Pan(i) pracy poprzez…

{Pytanie wielokrotnego wyboru z polami wyboru do zaznaczenia.}

{CAPI: {Sugestia: pokazać R. listę odpowiedzi.}}

1. urząd pracy
2. zamieszczenie własnego ogłoszenia w internecie
3. odpowiadanie na ogłoszenia o pracę internecie
4. odpowiadanie na ogłoszenia o pracę w prasie
5. bezpośredni kontakt z wybranym pracodawcą, np. rozmowę lub wysłanie CV
6. poszukiwanie informacji u rodziny lub znajomych
7. w inny sposób (jaki?)

[S8] Jaka forma zatrudnienia byłaby najbardziej odpowiednia w Pana(-i) sytuacji?

{Pytanie wielokrotnego wyboru z polami wyboru do zaznaczenia.} {NIE rotować odpowiedzi.}

1. umowa na czas próbny
2. umowa na czas określony
3. umowa na czas nieokreślony
4. umowa B2B
5. kontrakt menadżerski
6. umowa o dzieło
7. umowa zlecenie
8. bez formalnej umowy
-8. NIE WIEM

{-8 wyklucza pozostałe opcje; w zbiorze przy -8 wartość -8 we wszystkich S8_1–S8_8}

Oczekiwania zarobkowe

Załóżmy, że {A: pracujący: zakończył(a) Pan(i) obecną pracę i} może Pan(i) podjąć odpowiadającą Panu(-
i) pracę w wymiarze 40 godzin tygodniowo. Proszę pomyśleć o miesięcznych zarobkach, jakie
mógłby/mogłaby Pan(i) otrzymywać za taką pracę (chodzi o zarobki netto, czyli „na rękę”). Zapytam
Pana(-ią) o zarobki minimalne, zadowalające i bardzo zadowalające.

{W razie wątpliwości – chodzi o pracę w Polsce.}

[O1] Jakie są najniższe zarobki, przy których podjąłby(-ęłaby) Pan(i) tę pracę?

|__|__|__|__|__| zł

[O2] Jakie zarobki uznał(a)by Pan(i) za w miarę zadowalające?

|__|__|__|__|__| zł {kwota nie może być niższa od poprzedniej}

[O3] Jakie zarobki uznał(a)by Pan(i) za bardzo zadowalające?

|__|__|__|__|__| zł {kwota nie może być niższa od poprzedniej}

Preferencje

{CAPI: {ANKIETER: Pokaż R. listę 5 cech pracy (wysokie dochody, brak zagrożenia…, itd.) i kolejno zadaj
poniższe pytania.}}

{CAPI: Jeśli to możliwe, w przypadku respondentów łatwo posługujących się komputerem lepsze byłoby
sortowanie przez przeciągnięcie odpowiednich tekstów na ekranie zamiast odpytywania przez
ankietera.}

{CAWI: Sortowanie przez przeciągnięcie. Jeśli się nie da, przy kolejnych pytaniach dobrze byłoby, gdyby
na liście cech pracy te, które już zostały wcześniej wskazane, były wyróżnione jako „nieaktywne”, np.
jasnoszarą czcionką – i ich R nie mógłby ponownie wskazać bez korekty wcześniejszych odpowiedzi.}

[PR1] Jakie rzeczy w pracy zawodowej są dla Pana(-i) najważniejsze? Proszę posortować je od
najważniejszej do najmniej ważnej.

1. Co uważa Pan(i) za najbardziej pożądane w pracy zawodowej?
2. Co wymienił(a)by Pan(i) na drugim miejscu?
3. Co na trzecim miejscu?
4. A co na czwartym miejscu?
5. Co na piątym?

1. wysokie dochody
2. brak zagrożenia utratą pracy
3. krótki czas pracy, dużo czasu wolnego
4. możliwości awansu lub założenia własnej działalności
5. praca ważna i dająca poczucie dokonania czegoś sensownego

{W zbiorze: PR1_1 = kod cechy na 1. miejscu … PR1_5 = kod cechy na 5. miejscu; miejsce bez wskazania -
9}

[PR2] Czy na tej liście brakuje rzeczy, która jest dla Pana(-i) kluczowa w pracy zawodowej?

0. nie {przejść do PR3}
1. tak

[PR2.1] Jaka to rzecz?

{CAPI: {Zapisać dokładnie.}}

{Z wyłączeniem niepracujących osób pobierających emeryturę.}

[PR3] Jaki rodzaj pracy najbardziej by Panu(-i) odpowiadał? Mając do wyboru dwie wskazane opcje,
którą z nich by Pan(i) wybrał(a)? Wolał(a)by Pan(i) zdecydowanie pierwszą z nich, raczej pierwszą, raczej
drugą, zdecydowanie drugą, czy coś pomiędzy?

{Itemy podawane w losowej kolejności dla każdego R}

{CAPI: {Sugestia: pokazać R. listę stwierdzeń.}}

{Każdy item powinien wyświetlać się w sposób graficznie wyróżniający przeciwstawne opisy, najlepiej w
poziomie z możliwością zaznaczenia 5 opcji, poprzez przesunięcie suwaka, albo wybór opcji oznaczonej
strzałkami ←← ← o → →→}

1. zarobki zależą: od efektów pracy –czy– od liczby przepracowanych godzin
2. doceniana jest: rywalizacja –czy– współpraca
3. działa się: samodzielnie –czy– w zespole
4. w pracy: trzeba ciągle uczyć się nowych rzeczy –czy– wystarcza wiedza, którą już się ma
5. w pracy: są stałe planowe obowiązki –czy– często pojawiają się niespodziewane wyzwania
6. w pracy: ma się ciągły kontakt z ludźmi –czy– kontakt z ludźmi jest ograniczony
7. pracuje się: zdalnie z domu –czy– stacjonarnie w zakładzie pracy lub u klienta
8. wymagana jest głównie: praca umysłowa –czy– praca manualna lub fizyczna
9. pracuje się: z ludźmi w swoim wieku –czy– w zespole zróżnicowanym wiekowo
10. w pracy: wykonuje się polecenia –czy– wydaje się polecenia
11. pracuje się: wśród rodaków –czy– w środowisku międzynarodowym
12. w pracy jest: spokojnie –czy– dynamicznie

1. zdecydowanie pierwsza opcja
2. raczej pierwsza opcja
3. coś pomiędzy
4. raczej druga opcja
5. zdecydowanie druga opcja

{Jeśli A: pracuje /B: pracował w ostatnich 12 mies. / C: pracował dawniej} {Z wyłączeniem niepracujących
osób pobierających emeryturę.} Pytanie nie może być zadawane osobom, które nie odpowiadały na blok
PR3.

[PR4] Wiem już jak wyglądałaby praca, w której czuł(a)by się Pan(i) najlepiej. Proszę powiedzieć, na ile
Pana(-i) {A: obecna}{BC: ostatnia} praca {A: przypomina}{BC: przypominała} taką idealną pracę?

1. w ogóle nie przypomina
2. trochę przypomina
3. całkiem przypomina
4. bardzo przypomina

Wykształcenie

Teraz kilka pytań dotyczących Pana(-i) wykształcenia.

[W1] Jakie ma Pan(-i) wykształcenie? Chodzi o ukończoną szkołę najwyższego szczebla.

{CAPI: {Sugestia: pokazać R. listę odpowiedzi.}}

1. brak formalnego wykształcenia
2. szkoła podstawowa
3. gimnazjum
4. szkoła zasadnicza zawodowa lub branżowa I stopnia
5. liceum ogólnokształcące

6. technikum, liceum zawodowe lub szkoła branżowa II stopnia
7. szkoła policealna lub pomaturalna
8. studia licencjackie lub inżynierskie
9. studia magisterskie lub lekarskie
10. doktorat
13. paszport Polsatu

11. habilitacja
12. profesura

{Jeśli W1=5, 6,7: wykształcenie średnie}

[W2] Czy zdał(a) Pan(i) maturę?

0. nie
1. tak

{Jeśli W1 >= 8: wykształcenie wyższe}

{SKRYPT: podpięta lista ISCED}

[W3] Jaki kierunek Pan(i) ukończył(a)? Jeśli ukończył(a) Pan(i) więcej niż jeden kierunek na tym poziomie,
proszę skupić się na tym, który uważa Pana(-i) za najważniejszy.

{Jeśli W1 >= 8: wykształcenie wyższe}

[W3.1] W którym to było roku?

|__|__|__|__|

-8. NIE PAMIĘTAM

rok ukończenia X powinien być większy od M2 plus 17.

[W5] Czy nadal Pan(i) uczy się lub studiuje?

0. nie
1. tak

{Jeśli W5=1: tak, nadal się uczy}

{SKRYPT: podpięta lista ISCED}

[W5.1] W jakiej szkole?

1. w szkole branżowej I stopnia
2. w szkole branżowej II stopnia
3. w liceum
4. w technikum
5. w szkole pomaturalnej
6. na uczelni wyższej

Języki obce

[J1] Czy zna Pan(i) jakiś język obcy, w stopniu umożliwiającym swobodną komunikację w mowie i piśmie?

0. nie
1. tak

{Jeśli J1=1 tak}

[J2] Jeśli tak, jaki(e) to język(i)?

{Pytanie wielokrotnego wyboru z polami wyboru do zaznaczenia.} {NIE rotować odpowiedzi.}

1. angielski
2. niemiecki
3. francuski
4. hiszpański
5. włoski
6. rosyjski
7. ukraiński
8. inny – jaki?

Internet i sztuczna inteligencja

[SI1] Jak często korzysta Pan(i) z Internetu w celach zawodowych lub prywatnych?

1. codziennie
2. kilka razy w tygodniu
3. kilka razy w miesiącu
4. rzadziej niż kilka razy w miesiącu
5. nie korzystam z Internetu

{Jeżeli SI1 < 5 korzysta z internetu.}

[SI3] Czy korzysta Pan(i) z generatorów treści opartych o sztuczną inteligencję, takich jak Chat GPT,
Gemini lub Copilot?

1. dotąd nigdy nie korzystałem(-am) {Przejść do SI4.}
2. korzystałem(-am) kilka razy
3. korzystam sporadycznie (raz na kilka tygodni)
4. korzystam regularnie (kilka razy w tygodniu lub codziennie)

{Jeżeli SI3 > 1 korzystał ze sztucznej inteligencji.}

[SI3.1] Czy używa ich Pan(i)…?

1. głównie na potrzeby prywatne
2. głównie w celach zawodowych
3. zarówno prywatnie, jak i zawodowo

[SI5] {A: Jeżeli aktualnie pracuje.} Czy obawia się Pan(i) utraty pracy z powodu sztucznej inteligencji? /
{BCD & S1=”tak”: Jeżeli aktualnie nie pracuje, ale szuka pracy).} Czy obawia się Pan(i), że z powodu
sztucznej inteligencji trudniej będzie Panu(-i) znaleźć pracę?

1. zdecydowanie nie
2. raczej nie
3. trudno powiedzieć
4. raczej tak
5. zdecydowanie tak

Rozwijanie kompetencji

Chciał(a)bym teraz przez chwilę porozmawiać o różnych sposobach zdobywania i rozwijania przez Pana(-
ią) umiejętności i wiedzy.

Na początku porozmawiajmy o różnych sposobach rozwoju zawodowego. Umiejętności związane z pracą
możemy rozwijać poprzez udział w szkoleniach i innych zajęciach zarówno organizowanych przez
pracodawcę, jak i podejmowanych we własnym zakresie, nawet jeśli aktualnie nie pracujemy.

[RK1] Czy w ciągu ostatnich 12 miesięcy rozwijał(a) Pan(i) swoje umiejętności zawodowe poprzez udział
w…

{Przy każdej opcji wymusić odpowiedź tak/nie.}

1. studiach podyplomowych, zaocznych, MBA
2. szkołach dla dorosłych
3. szkoleniach BHP, ppoż.
4. kursach i szkoleniach stacjonarnych (innych niż BHP, ppoż.)
5. kursach i szkoleniach zdalnych, przez Internet (innych niż BHP, ppoż.)
6. kursach i szkoleniach hybrydowych, prowadzonych częściowo przez Internet, częściowo stacjonarnie
7. stażach, praktykach
8. konferencjach, seminariach, webinariach

0. nie
1. tak

[RK4] Czy w ciągu najbliższych 12 miesięcy chciał(a)by Pan(i) w jakikolwiek sposób rozwijać swoje
umiejętności i poszerzać wiedzę zawodową?

0. nie
1. tak
-8. TRUDNO POWIEDZIEĆ

[RK4] - poprawne Czy w ciągu najbliższych 12 miesięcy chciał(a)by Pan(i) w jakikolwiek sposób rozwijać swoje umiejętności i poszerzać wiedzę zawodową?

0. tak
1. nie
-7. TRUDNO POWIEDZIEĆ

Sytuacja osobista i rodzinna – Zdrowie

Wiadomo, że sytuacja zawodowa może być silnie powiązana z sytuacją osobistą i rodzinną. Tego będą
dotyczyły następne pytania.

[Z1] Jak ogólnie oceni(a) Pan(i) stan swojego zdrowia fizycznego?

1. bardzo zły
2. raczej zły

3. ani dobry, ani zły
4. raczej dobry
5. bardzo dobry

[Z3] Czy Pana(i) obecny stan zdrowia (fizycznego i/lub psychicznego) utrudnia podjęcie lub wykonywanie
pracy zarobkowej?

1. zdecydowanie nie
2. raczej nie
3. i tak, i nie
4. raczej tak
5. zdecydowanie tak
-1. NIE DOTYCZY

[Z4] Czy w wykonywaniu codziennych czynności napotyka Pan(i) na jakieś utrudnienia wynikające z
długotrwałej choroby, niepełnosprawności, jakichś dolegliwości czy też problemów natury psychicznej?

0. nie
1. tak, w lekkim stopniu
2. tak, w umiarkowanym stopniu
3. tak, w znacznym stopniu
-7. ODMOWA ODPOWIEDZI

[Z5] Czy ma Pani orzeczony jakiś stopień niepełnosprawności?

0. nie
1. tak, lekki
2. tak, umiarkowany
3. tak, znaczny
-7. ODMOWA ODPOWIEDZI

Metryczka rodzinna

[MR1] Jaki jest Pana(-i) obecny stan cywilny?

1. zamężna/żonaty {→ używać dalej określeń mąż/żona}
2. związek nieformalny / konkubinat {→ używać dalej określeń partner/partnerka}
3. w separacji
4. rozwiedziony(-a)
5. wdowiec/wdowa
6. wolny(-a)

[MR4] Czy ma Pan(i) dzieci? Chodzi o dzieci biologiczne i te, które traktuje Pan(i) jako własne.

0. nie
1. tak

{Jeśli MR4=1 tak, ma dzieci}

[MR4.1] Ile ma Pan(i) dzieci? Chodzi o dzieci biologiczne i te, które traktuje Pan(i) jako własne.

|__|__| dzieci

Metryczka

[M3] Jakie wykształcenie miała Pana(-i) matka lub opiekunka prawna, kiedy Pan(i) miał(a) 14 lat?

1. podstawowe, gimnazjalne, zasadnicze zawodowe
2. średnie (liceum lub technikum)
3. wyższe
-1. NIE DOTYCZY (gdy R. miał 14 lat, nie opiekowała się nim żadna kobieta)
-8. NIE WIEM / TRUDNO POWIEDZIEĆ

[M4] Jakie wykształcenie miał Pana(-i) ojciec lub opiekun prawny, kiedy Pan(i) miał(a) 14 lat?

1. podstawowe, gimnazjalne, zasadnicze zawodowe
2. średnie (liceum lub technikum)
3. wyższe
-1. NIE DOTYCZY (gdy R. miał 14 lat, nie opiekował się nim żaden mężczyzna)
-8. NIE WIEM / TRUDNO POWIEDZIEĆ

[M5] Ile osób, łącznie z Panem(-ią), mieszka w Pana(-i) gospodarstwie domowym? Proszę uwzględnić
także osoby, które mają tu swoje miejsce, ale czasowo przebywają poza domem.

|__|__| osób

Kontrolka: Y = 1 (respondent) + 1 (partner(ka), jeśli MR1=1 LUB 2) + liczba dzieci mieszkających z R
podana w MR4.2. Jeśli liczba X jest mniejsza od Y wyświetlić monit.

{PREUN / A}

[M6] Ile godzin pracuje Pan(i) zarobkowo w ciągu tygodnia? Proszę wziąć pod uwagę wszystkie Pana(i)
prace, w tym pracę po godzinach. W ostatnich 4 tygodniach było to przeciętnie...

|__|__|__| godzin tygodniowo

maksymalnie 112

{PREUN / A}

[M7] Biorąc pod uwagę ostatnie 12 miesięcy, proszę powiedzieć, ile wynoszą Pana(-i) przeciętne
miesięczne zarobki netto, czyli tyle, ile Pan(-i) otrzymuje „na rękę” ze wszystkich rodzajów pracy, jakie
Pan(i) wykonuje.

Przypominam, że wszystkie uzyskane od Pana(-i) dane traktujemy w pełni poufnie. Dane o zarobkach są
dla nas bardzo ważne, ponieważ służą do ustalenia struktury płac w Polsce.

|__|__|__|__|__|__| zł

-7. ODMOWA
-8. NIE WIE

{odmowa → -7, nie wie → -8, następnie M7.1}

{W wypadku odmowy lub trudności w odpowiedzi na M7.}

[M7.1] Bardzo prosił(a)bym przynajmniej o wskazanie przedziału.

{CAPI: {Sugestia: pokazać R. listę odpowiedzi.}}

1. 0-999 zł
2. 1000-1499 zł
3. 1500-1999 zł
4. 2000-2499 zł
5. 2500-2999 zł
6. 3000-3499 zł
7. 3500-3999 zł
8. 4000-4999 zł
9. 5000-5999 zł
10. 6000-6999 zł
11. 7000-7999 zł
12. 8000-8999 zł
13. 9000-9999 zł
14. 10.000 zł lub więcej
-7. ODMOWA ODPOWIEDZI
-8. NIE WIE / TRUDNO POWIEDZIEĆ

[M8] Jaki był przeciętnie łączny miesięczny dochód netto Pana(-i) {jeśli M5>1: oraz wszystkich osób z
Pana(-i) gospodarstwa domowego} ze wszystkich źródeł w ostatnich 12 miesiącach. Proszę uwzględnić
zarówno zarobki, jak i wszelkie inne dochody, takie jak emerytura, renty, stypendia, zasiłki, dochody z
najmu, wsparcie od rodziny itp.

|__|__|__|__|__|__| zł

-7. ODMOWA
-8. NIE WIE

nie może być niższe niż M7 bądź dolna granica przedziału wskazanego w M7.1.

{odmowa → -7, nie wie → -8, następnie M8.1}

{W wypadku odmowy lub trudności w odpowiedzi na M8.}

[M8.1] Bardzo prosił(a)bym przynajmniej o wskazanie przedziału.

{CAPI: {Sugestia: pokazać R. listę odpowiedzi.}}

1. 0-999 zł
2. 1000-1999 zł
3. 2000-2999 zł
4. 3000-3999 zł
5. 4000-4999 zł
6. 5000-5999 zł
7. 6000-6999 zł

8. 7000-7999 zł
9. 8000-8999 zł
10. 9000-9999 zł
11. 10.000-10.999 zł
12. 11.000-11.999 zł
13. 12.000-12.999 zł
14. 13.000 zł lub więcej
-7. ODMOWA ODPOWIEDZI
-8. NIE WIEM / TRUDNO POWIEDZIEĆ

górna granica przedziału nie może być niższa niż M7 bądź dolna granica przedziału wskazanego w M7.1

[M11] Czy przy aktualnym dochodzie Pana(-i) gospodarstwa domowego związanie końca z końcem jest…

1. bardzo trudne
2. trudne
3. raczej trudne
4. raczej łatwe
5. łatwe
6. bardzo łatwe

{Pominąć w przypadku grupy D: nigdy niepracujący.}

[M12] Ile łącznie lat przepracował(a) Pan(i) zawodowo, wliczając wszystkie Pana(-i) prace? Można podać
w przybliżeniu.

|__|__| lat

0. krócej niż rok
-1. nigdy nie pracowałem(-am)
-8. NIE WIEM/TRUDNO POWIEDZIEĆ

Liczba lat X nie może być większa od rok_badania minus M2. Gdy liczba lat X > rok_badania minus M2
minus 15, wyświetlić monit „To oznacza, że musiał(a) Pan(i) rozpocząć pracę najpóźniej w wieku
[rok_badania minus M2 minus X] lat. Zgadza się?”

Test wiedzy komputerowej

Na sam koniec chciałem(-am) Pana(-ią) poprosić jeszcze o chwilę skupienia i rozwiązanie króciutkiego
quizu. Dotyczy on komputerów, ale jest przeznaczony także dla osób, które nie korzystają z komputera
na co dzień. Jeśli nie zna Pan(i) odpowiedzi, proszę po prostu wskazać opcję „POMIŃ PYTANIE”.

{Ankieter: przekaż R komputer w taki sposób, żebyś nie mógł widzieć odpowiedzi samodzielnie
wpisywanych przez R. Nie ułatwiaj rozwiązania, nie sugeruj odpowiedzi i nie udzielaj informacji, czy
zaznaczone przez R odpowiedzi są prawidłowe. W szczególnych wypadkach, gdy R nie jest w stanie sam
zaznaczać odpowiedzi, możesz udzielić pomocy przez zaznaczanie odpowiedzi wskazywanych przez R.}

{Ankieter: zadbaj o to, aby nastrój podczas testu wiedzy komputerowej był swobodny, zbliżony do
zabawy, aby respondent patrzył na ten element jako na urozmaicenie standardowej ankiety}

{W pytaniach bloku T wszystkie pytania powinny wyświetlać się po kolei. R powinien móc „próbnie”
zaznaczać różne odpowiedzi. Ostateczny wybór powinien być zatwierdzany osobnym przyciskiem
(„GOTOWE”). Przy opcjach odpowiedzi nie wyświetlać numerów kodowych.}

{Rotacja: odpowiedzi podawać w losowej kolejności dla każdego R, pytania zgodnie z kolejnością
poniżej.}

{CATI: blok T pominąć (brak możliwości przekazania urządzenia R.)}

[TK1] W którym programie można najłatwiej dokonywać obliczeń?

1. Access
2. Excel
3. Paint
4. PowerPoint
5. Word
-8. POMIŃ PYTANIE

[TK2] Które z rozszerzeń oznacza plik graficzny?

1. *.docx
2. *.ini
3. *.jpg
4. *.mp3
5. *.xls
-8. POMIŃ PYTANIE

[TK3] Firewall to:

1. nazwa wyszukiwarki internetowej
2. program do odtwarzania filmów i muzyki
3. program do blokowania nieautoryzowanych połączeń z internetem
4. urządzenie do łączenia się z zewnętrznymi monitorami
5. nośnik przechowujący kopie bezpieczeństwa
-8. POMIŃ PYTANIE

[TK4] Która z wymienionych nazw jest nazwą systemu operacyjnego?

1. AdBoCa
2. Crunch
3. Firefox
4. Linux
5. XChange
-8. POMIŃ PYTANIE

[TK5] Która z wymienionych nazw NIE jest nazwą języka programowania?

1. Booklet
2. C++
3. JAVA

4. Pascal
5. Visual Basic
-8. POMIŃ PYTANIE

Załącznik: zmienne techniczne

Dane techniczne przekazywane przez wykonawcę badania w dwóch tabelach. Tabela metadane ma
jeden wiersz na wywiad i łączy się z tabelą odpowiedzi po id_resp; tabela ankieterzy łączy się z
metadanymi po id_ankietera (CAWI – brak ankietera).

Tabela metadane

Zmienna

id_resp

Typ

Opis

Kody / format

INTEGER

Identyfikator
respondenta

klucz; łączy z tabelą odpowiedzi

id_ankietera

INTEGER

Identyfikator ankietera

tryb

TEXT

Tryb realizacji wywiadu
(tekst: CAPI / CATI /
CAWI)

data_wywiadu

DATE

Data wywiadu

start_ts

TIMESTAMP

Data i godzina
rozpoczęcia wywiadu

klucz obcy do tabeli ankieterów;
puste dla CAWI

CAPI – wywiad osobisty wspomagany
komputerowo; CATI – wywiad
telefoniczny wspomagany
komputerowo; CAWI – ankieta
internetowa

data rozpoczęcia wywiadu (RRRR-
MM-DD)

RRRR-MM-DD GG:MM:SS

koniec_ts

TIMESTAMP

Data i godzina
zakończenia wywiadu

RRRR-MM-DD GG:MM:SS; puste dla
wywiadów przerwanych

czas_trwania_s

INTEGER

Czas trwania wywiadu
(sekundy)

koniec_ts minus start_ts; puste dla
wywiadów przerwanych

status

INTEGER

Status wywiadu

ostatnie_pyt

TEXT

Ostatnie pytanie z
odpowiedzią (wywiady
przerwane)

1 – wywiad pełny; 2 – wywiad
przerwany (częściowy, przyjęty do
zbioru)

numer pytania; puste dla wywiadów
pełnych

urzadzenie

INTEGER

Urządzenie respondenta
(CAWI) (kod; puste dla
CAPI i CATI)

1 – komputer; 2 – smartfon; 3 –
tablet; -9 – nie ustalono (brak
informacji z przeglądarki)

Zmienna

Typ

Opis

Kody / format

liczba_sesji

INTEGER

Liczba sesji logowania
(CAWI)

liczba wejść do ankiety; puste dla
CAPI i CATI

wersja_skryptu

TEXT

Wersja skryptu ankiety

tekst, np. 2.3.1

woj

INTEGER

Województwo (TERYT)
(kod TERYT
województwa)

klasa_m

INTEGER

Klasa wielkości
miejscowości

waga

DOUBLE
PRECISION

Waga
poststratyfikacyjna

2 – dolnośląskie; 4 – kujawsko-
pomorskie; 6 – lubelskie; 8 –
lubuskie; 10 – łódzkie; 12 –
małopolskie; 14 – mazowieckie; 16 –
opolskie; 18 – podkarpackie; 20 –
podlaskie; 22 – pomorskie; 24 –
śląskie; 26 – świętokrzyskie; 28 –
warmińsko-mazurskie; 30 –
wielkopolskie; 32 –
zachodniopomorskie

1 – wieś; 2 – miasto do 20 tys.; 3 –
miasto 20–99 tys.; 4 – miasto 100–
499 tys.; 5 – miasto 500 tys. i więcej

liczba rzeczywista, średnia ≈ 1

kolejnosc_k

TEXT

czas_ts

INTEGER

czas_pz

INTEGER

czas_g

INTEGER

czas_k

INTEGER

Kolejność wyświetlania
itemów K (rotacja)

numery itemów K oddzielone
średnikami, w kolejności
wyświetlenia

Czas bloku Rozgrzewka
(TS) (sekundy)

sekundy; puste, gdy blok nie był
wyświetlany lub wywiad przerwano
wcześniej

Czas bloku Praca
zarobkowa (PZ)
(sekundy)

sekundy; puste, gdy blok nie był
wyświetlany lub wywiad przerwano
wcześniej

Czas bloku Praca główna
(G) (sekundy)

Czas bloku Kompetencje
(K) (sekundy)

sekundy; puste, gdy blok nie był
wyświetlany lub wywiad przerwano
wcześniej

sekundy; puste, gdy blok nie był
wyświetlany lub wywiad przerwano
wcześniej

sekundy; puste, gdy blok nie był
wyświetlany lub wywiad przerwano
wcześniej

czas_wa

INTEGER

Czas bloku Wartości
(WA) (sekundy)

Zmienna

czas_pr

Typ

Opis

Kody / format

INTEGER

Czas bloku Preferencje
(PR) (sekundy)

czas_m

INTEGER

Czas bloku Metryczka
(M) (sekundy)

sekundy; puste, gdy blok nie był
wyświetlany lub wywiad przerwano
wcześniej

sekundy; puste, gdy blok nie był
wyświetlany lub wywiad przerwano
wcześniej

czas_tk

INTEGER

kontrola

INTEGER

Czas bloku Test wiedzy
komputerowej (TK)
(sekundy)

sekundy; puste, gdy blok nie był
wyświetlany lub wywiad przerwano
wcześniej

Kontrola wywiadu
(back-check) (kod; puste
dla CAWI)

0 – nie kontrolowano; 1 – kontrola –
wywiad potwierdzony; 2 – kontrola –
zastrzeżenia (wywiad przyjęty)

uwagi_ank

TEXT

Uwagi ankietera po
wywiadzie

tekst swobodny; puste dla CAWI

Tabela ankieterzy

Zmienna

Typ

Opis

Kody / format

id_ankietera

INTEGER

Identyfikator
ankietera

klucz

ank_plec

TEXT

Płeć ankietera (tekst:
K / M)

K – kobieta; M – mężczyzna

ank_rok_ur

INTEGER

ank_wykszt

INTEGER

ank_staz

INTEGER

Rok urodzenia
ankietera

Wykształcenie
ankietera

Staż pracy ankietera
(lata)

rok; puste – ankieter nie podał

1 – średnie; 2 – wyższe I stopnia; 3 –
wyższe II stopnia; -9 – brak danych

pełne lata; puste – brak danych

ank_typ

TEXT

Typ ankietera (tekst:
CAPI / CATI)

CAPI – ankieter terenowy; CATI –
ankieter studia telefonicznego

ank_woj

INTEGER

Województwo pracy
ankietera (TERYT) (kod
TERYT; puste dla
ankieterów CATI
(studio))

2 – dolnośląskie; 4 – kujawsko-
pomorskie; 6 – lubelskie; 8 – lubuskie;
10 – łódzkie; 12 – małopolskie; 14 –
mazowieckie; 16 – opolskie; 18 –
podkarpackie; 20 – podlaskie; 22 –
pomorskie; 24 – śląskie; 26 –

Zmienna

Typ

Opis

Kody / format

świętokrzyskie; 28 – warmińsko-
mazurskie; 30 – wielkopolskie; 32 –
zachodniopomorskie

ank_data_szkol

DATE

Data szkolenia
ankietera

RRRR-MM-DD

ank_ocena

DOUBLE
PRECISION

Ocena jakości pracy
ankietera (0-100)

punkty; puste – nie oceniono

ank_uwagi

TEXT

Uwagi koordynatora o
ankieterze

tekst swobodny

{Kody braków w zmiennych technicznych: -9 brak danych; puste – nie dotyczy / brak informacji. Typy wg
zrzutu SQL: DATE = RRRR-MM-DD, TIMESTAMP = RRRR-MM-DD GG:MM:SS.}


