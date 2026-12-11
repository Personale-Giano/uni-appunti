from comune import *
import sympy as sp

# ===================== DECISORE COMBINATORIA =====================
DECISORE = [
    {"id": "inizio", "domanda": "Che cosa chiede il problema?", "risposte": [
        {"testo": "Una scelta di k oggetti da un unico insieme di n, senza altri vincoli", "va_a": "ordine"},
        {"testo": "Anagrammi di una parola (riordinare tutte le lettere)", "va_a": "anagrammi"},
        {"testo": "k da un gruppo e h da un altro gruppo separato", "formula": "(n su k) · (m su h)  (scelte successive: si moltiplica)",
         "esempio": "4 uomini su 10 e 4 donne su 12: 210 · 495 = 103 950, non (22 su 8)", "cap": [13]},
        {"testo": "Casi alternativi che non si sovrappongono («o piccolo, o medio, o grande»)", "formula": "somma dei conteggi dei casi",
         "esempio": "coni da 1, 2 o 3 gusti su 15: 15 + 105 + 455 = 575", "cap": [13]},
        {"testo": "«Almeno uno», «almeno un …»", "formula": "totale − configurazioni con nessuno",
         "esempio": "3 libri in fila su 12, almeno uno dei 4 di informatica: 1320 − 336 = 984", "cap": [10]},
        {"testo": "«Divisibili per a o per b», insiemi che si sovrappongono", "va_a": "inclusione"},
        {"testo": "Elementi che devono stare vicini", "formula": "incollare in un blocco: (oggetti − (b − 1))! · b! per un blocco di b elementi distinti",
         "esempio": "6 amici, B e D vicini: 5! · 2 = 240. Attenzione se nel blocco entra una lettera ripetuta: MATEMATICA con A, E, I vicine fa 27 720, non 30 240", "cap": [46, 48]},
        {"testo": "«Quanti oggetti servono per essere sicuri che …»", "formula": "principio dei cassetti: n(k − 1) + 1",
         "esempio": "5 colori, almeno 5 rose uguali: 21", "cap": [12, 46]},
        {"testo": "Quante permutazioni di S<sub>n</sub> hanno un certo tipo", "formula": "n! / (1<sup>m<sub>1</sub></sup> m<sub>1</sub>! · 2<sup>m<sub>2</sub></sup> m<sub>2</sub>! ⋯)",
         "esempio": "tipo (3, 2, 2) in S<sub>8</sub>: 1680", "cap": [49]},
        {"testo": "Quante funzioni da A (m elementi) in B (n elementi)", "va_a": "funzioni"},
        {"testo": "Quanti sottoinsiemi in tutto", "formula": "2<sup>n</sup>", "esempio": "|𝒫({a, b, c})| = 8", "cap": [2]},
    ]},
    {"id": "ordine", "domanda": "L'ordine conta? (posti diversi, podio, codice, fila = sì; gruppo, mazzo, mano, sottoinsieme = no)", "risposte": [
        {"testo": "Sì, l'ordine conta", "va_a": "ordine-si"},
        {"testo": "No, conta solo chi viene scelto", "va_a": "ordine-no"},
    ]},
    {"id": "ordine-si", "domanda": "Lo stesso oggetto si può scegliere più volte?", "risposte": [
        {"testo": "Sì (codici, colori assegnati a oggetti diversi)", "formula": "D<sup>r</sup><sub>n,k</sub> = n<sup>k</sup>",
         "esempio": "PIN di 4 cifre: 10<sup>4</sup>; 5 oggetti con 4 colori: 4<sup>5</sup> = 1024", "cap": [11]},
        {"testo": "No, e si usano tutti gli n oggetti", "formula": "n!", "esempio": "6 amici su 6 sedie: 720", "cap": [11]},
        {"testo": "No, e se ne usano solo k &lt; n", "formula": "D<sub>n,k</sub> = n!/(n − k)!", "esempio": "podio con 8 atleti: 8 · 7 · 6 = 336", "cap": [11]},
    ]},
    {"id": "ordine-no", "domanda": "Lo stesso tipo si può prendere più volte?", "risposte": [
        {"testo": "No: è un sottoinsieme", "formula": "C<sub>n,k</sub> = (n su k)", "esempio": "sestine del superenalotto: (90 su 6)", "cap": [13]},
        {"testo": "Sì: conta solo quanti per tipo (mazzi, vassoi, monomi)", "va_a": "ripetizione"},
    ]},
    {"id": "ripetizione", "domanda": "Ogni tipo deve comparire almeno una volta?", "risposte": [
        {"testo": "No, nessun vincolo", "formula": "C<sup>r</sup><sub>n,k</sub> = (k + n − 1 su n − 1)",
         "esempio": "mazzi di 12 rose con 5 colori: (16 su 4) = 1820", "cap": [14]},
        {"testo": "Sì, tutti i tipi presenti", "formula": "si fissa uno per tipo: C<sup>r</sup><sub>n,k−n</sub> = (k − 1 su n − 1)",
         "esempio": "12 rose con tutti i 5 colori: (11 su 4) = 330 (non 462)", "cap": [14, 46]},
        {"testo": "Almeno uno di un tipo preciso", "formula": "totale − quelli senza quel tipo: C<sup>r</sup><sub>n,k</sub> − C<sup>r</sup><sub>n−1,k</sub>",
         "esempio": "cesti di 6 ovetti in 5 colori con almeno un blu: 210 − 84 = 126", "cap": [10, 14]},
    ]},
    {"id": "anagrammi", "domanda": "Ci sono vincoli sulle posizioni?", "risposte": [
        {"testo": "No", "formula": "ℓ!/(r<sub>1</sub>! · r<sub>2</sub>! ⋯)", "esempio": "MATEMATICA: 10!/(3! · 2! · 2!) = 151 200", "cap": [11]},
        {"testo": "Lettere fissate agli estremi", "formula": "si mettono le lettere fisse (un solo modo se sono uguali) e si anagrammano le altre",
         "esempio": "MATEMATICA con A all'inizio e alla fine: 8!/(2! · 2!) = 10 080", "cap": [34]},
        {"testo": "Alcune lettere consecutive", "formula": "blocco + correzione per le parole contate due volte",
         "esempio": "MATEMATICA con A, E, I consecutive: 30 240 − 2520 = 27 720", "cap": [48]},
    ]},
    {"id": "inclusione", "domanda": "Quanti insiemi si sovrappongono?", "risposte": [
        {"testo": "Due", "formula": "|A ∪ B| = |A| + |B| − |A ∩ B|",
         "esempio": "tra 1 e 3000, né multipli di 3 né di 5: 3000 − (1000 + 600 − 200) = 1600", "cap": [10]},
        {"testo": "Tre", "formula": "|A| + |B| + |C| − |A ∩ B| − |A ∩ C| − |B ∩ C| + |A ∩ B ∩ C|",
         "esempio": "tra 1 e 660, multipli di 5, 6 o 11: 260 (le intersezioni sono i multipli del mcm)", "cap": [10]},
    ]},
    {"id": "funzioni", "domanda": "Che tipo di funzioni?", "risposte": [
        {"testo": "Qualunque", "formula": "n<sup>m</sup>", "esempio": "da 3 elementi in 5: 125", "cap": [10]},
        {"testo": "Iniettive", "formula": "D<sub>n,m</sub> = n!/(n − m)! (0 se m &gt; n)", "esempio": "da 3 elementi in 5: 60", "cap": [11]},
        {"testo": "Biettive (m = n)", "formula": "n!", "esempio": "da 3 in 3: 6 su 27", "cap": [11, 16]},
    ]},
]
check("decisore numeri", comb(16, 4) == 1820 and comb(11, 4) == 330 and comb(9, 4) == 126 and comb(10, 4) - comb(9, 3) == 126)

# ===================== METODI =====================
METODI = []


def M(id_, titolo, passi, esempio, cap):
    METODI.append({"id": id_, "titolo": titolo, "passi": passi, "esempio_svolto": esempio, "cap": cap})


check("M1", [divmod(1392, 120), divmod(120, 72), divmod(72, 48), divmod(48, 24)] == [(11, 72), (1, 48), (1, 24), (2, 0)] and 2 * 1392 - 23 * 120 == 24)
M("euclide-bezout", "Euclide esteso e identità di Bézout", [
    "Si divide il maggiore per il minore: a = q<sub>1</sub>b + r<sub>1</sub>.",
    "Si continua dividendo il divisore per il resto, finché il resto è 0.",
    "Il MCD è l'ultimo resto non nullo.",
    "Si riscrive ogni riga come «resto = dividendo − quoziente · divisore».",
    "Si parte dalla penultima riga e si sostituisce un resto alla volta, il più recente, raccogliendo i coefficienti senza fare i prodotti.",
    "Si fa la prova moltiplicando: A · a + B · b deve dare il MCD."],
  "MCD(1392, 120): 1392 = 11 · 120 + 72; 120 = 1 · 72 + 48; 72 = 1 · 48 + 24; 48 = 2 · 24 + 0, quindi MCD = 24. "
  "Risalendo: 24 = 72 − 48 = 72 − (120 − 72) = 2 · 72 − 120 = 2 · (1392 − 11 · 120) − 120 = 2 · 1392 − 23 · 120. Prova: 2784 − 2760 = 24.",
  [24, 25])

check("M2", 1392 * 6 + 120 * (-69) == 72 and 10 % 24 and all(1392 * (6 + 5 * k) + 120 * (-69 - 58 * k) == 72 for k in range(-5, 6)))
M("diofantea", "Equazione diofantina a·x + b·y = c", [
    "Si calcola d = MCD(a, b) con Euclide.",
    "Se d ∤ c non ci sono soluzioni intere: ci si ferma.",
    "Si scrive Bézout d = A·a + B·b.",
    "Si moltiplica per c/d: x<sub>0</sub> = A · c/d, y<sub>0</sub> = B · c/d.",
    "Tutte le soluzioni: x = x<sub>0</sub> + (b/d)k, y = y<sub>0</sub> − (a/d)k, con k ∈ ℤ.",
    "Prova: sostituire (x<sub>0</sub>, y<sub>0</sub>) nell'equazione."],
  "1392x + 120y = 10: d = 24 ∤ 10, nessuna soluzione. 1392x + 120y = 72: 72 = 3 · 24, Bézout per 3: 72 = 6 · 1392 − 69 · 120, quindi (x<sub>0</sub>, y<sub>0</sub>) = (6, −69). "
  "Con b/d = 5 e a/d = 58: x = 6 + 5k, y = −69 − 58k. Prova: 8352 − 8280 = 72.",
  [26])

check("M3", [divmod(125, 73), divmod(73, 52), divmod(52, 21), divmod(21, 10)] == [(1, 52), (1, 21), (2, 10), (2, 1)] and 12 * 73 - 7 * 125 == 1 and 876 == 7 * 125 + 1)
M("inverso-mod-n", "Inverso modulo N", [
    "Si controlla MCD(a, N) = 1; se è &gt; 1, [a] non è invertibile (è un divisore dello zero).",
    "Euclide tra N e a.",
    "Si risale fino a scrivere 1 = A · a + B · N.",
    "[a]<sup>−1</sup> = [A]; se A è negativo o ≥ N, si prende il resto della divisione per N.",
    "Prova: a · A ≡ 1 (mod N)."],
  "[73] in ℤ<sub>125</sub>: 125 = 1 · 73 + 52; 73 = 1 · 52 + 21; 52 = 2 · 21 + 10; 21 = 2 · 10 + 1. Risalendo: 1 = 21 − 2 · 10 = 5 · 21 − 2 · 52 = 5 · 73 − 7 · 52 = 12 · 73 − 7 · 125. "
  "Quindi [73]<sup>−1</sup> = [12]. Prova: 12 · 73 = 876 = 7 · 125 + 1.",
  [32, 35])

check("M4", gcd(16, 86) == 2 and pow(8, -1, 43) == 27 and 3 * 43 - 16 * 8 == 1 and (27 * 4) % 43 == 22 and (16 * 22) % 86 == 8 and (16 * 65) % 86 == 8)
M("congruenza-lineare", "Congruenza lineare ax ≡ b (mod N) (visto al tutorato)", [
    "d = MCD(a, N). Se d ∤ b: nessuna soluzione.",
    "Si dividono a, b <b>e N</b> per d: (a/d)x ≡ b/d (mod N/d).",
    "Si calcola l'inverso di a/d modulo N/d (Bézout) e si moltiplica: x ≡ x<sub>0</sub> (mod N/d).",
    "Modulo N le soluzioni sono d: x<sub>0</sub>, x<sub>0</sub> + N/d, …, x<sub>0</sub> + (d − 1)N/d.",
    "Prova sostituendo nella congruenza di partenza."],
  "16X ≡ 8 (mod 86): d = 2 e 2 | 8, quindi 8X ≡ 4 (mod 43). Inverso di 8 modulo 43: 43 = 5 · 8 + 3, 8 = 2 · 3 + 2, 3 = 1 · 2 + 1, da cui 1 = 3 · 43 − 16 · 8 e 8<sup>−1</sup> ≡ −16 ≡ 27. "
  "X ≡ 27 · 4 = 108 ≡ 22 (mod 43). In ℤ<sub>86</sub>: [22] e [65]. Prova: 16 · 22 = 352 = 4 · 86 + 8.",
  [51])

sol = [x for x in range(35) if x % 5 == 2 and (3 * x) % 7 == 1]
check("M5", sol == [12] and pow(3, -1, 7) == 5 and pow(5, -1, 7) == 3 and (3 * 3) % 7 == 2)
M("sistema-congruenze", "Sistema di congruenze (visto al tutorato)", [
    "Si risolve ogni congruenza da sola, nella forma x ≡ r (mod m) (se una è impossibile, il sistema è impossibile).",
    "Dalla prima: x = r<sub>1</sub> + m<sub>1</sub>k.",
    "Si sostituisce nella seconda e si risolve la congruenza lineare in k.",
    "Si scrive k = k<sub>0</sub> + m'h e si sostituisce in x: si ottiene x ≡ x<sub>0</sub> (mod M).",
    "Con moduli coprimi M è il prodotto dei moduli. Prova sostituendo x<sub>0</sub> in tutte le congruenze."],
  "x ≡ 2 (mod 5) e 3x ≡ 1 (mod 7). La seconda: 3<sup>−1</sup> = 5 modulo 7, quindi x ≡ 5 (mod 7). Dalla prima x = 2 + 5k: 2 + 5k ≡ 5, cioè 5k ≡ 3 (mod 7); 5<sup>−1</sup> = 3, k ≡ 9 ≡ 2 (mod 7). "
  "Allora k = 2 + 7h e x = 12 + 35h: x ≡ 12 (mod 35). Prova: 12 = 2 · 5 + 2; 3 · 12 = 36 = 5 · 7 + 1.",
  [51])

check("M6", gcd(7, 18) == 1 and int(sp.totient(18)) == 6 and divmod(344, 6) == (57, 2) and pow(7, 344, 18) == 13 and pow(7, 3, 18) == 1)
M("potenza-eulero", "Potenza modulare con Eulero (visto al tutorato)", [
    "Si riduce la base modulo N.",
    "Si controlla MCD(a, N) = 1; se no, si spezza la base o il modulo (Eulero non si applica).",
    "Si calcola φ(N) dalla fattorizzazione di N.",
    "Si divide l'esponente per φ(N): k = q · φ(N) + r.",
    "a<sup>k</sup> = (a<sup>φ(N)</sup>)<sup>q</sup> · a<sup>r</sup> ≡ a<sup>r</sup> (mod N), e si calcola a<sup>r</sup> riducendo a ogni passo.",
    "Se r = φ(N) − 1, a<sup>r</sup> è l'inverso di a: conviene Bézout."],
  "7<sup>344</sup> mod 18: MCD(7, 18) = 1; φ(18) = φ(2) · φ(9) = 1 · 6 = 6; 344 = 6 · 57 + 2; 7<sup>344</sup> ≡ 7<sup>2</sup> = 49 = 2 · 18 + 13. Resto 13. "
  "(Controllo: 7<sup>3</sup> = 343 = 19 · 18 + 1, quindi il periodo è 3 e 344 = 3 · 114 + 2 dà di nuovo 7<sup>2</sup>.)",
  [35, 47, 51])

se = comp([(1, 2), (5, 9, 4), (4, 2, 7), (9, 5, 6, 2, 3)], 9)
check("M7", disj(se) == [(1, 2, 3, 4), (5, 6, 7)] and se[8] == 8 and se[9] == 9)
M("cicli-disgiunti", "Da prodotto di cicli a cicli disgiunti", [
    "Si parte dal numero più piccolo non ancora usato.",
    "Lo si fa passare attraverso tutti i cicli, <b>dal più a destra al più a sinistra</b>: l'ultimo valore è la sua immagine.",
    "Si ripete con l'immagine finché si torna al numero di partenza: il ciclo è chiuso.",
    "Si riparte da un numero non ancora usato; i numeri che tornano su sé stessi sono fissi e non si scrivono.",
    "Controllo: ogni numero compare in un solo ciclo."],
  "σ = (1 2)(5 9 4)(4 2 7)(9 5 6 2 3) ∈ S<sub>9</sub>. 1: (9 5 6 2 3) lo fissa, (4 2 7) e (5 9 4) pure, (1 2) lo manda in 2: σ(1) = 2. 2 → 3 → 3 → 3 → 3: σ(2) = 3. "
  "3 → 9 → 9 → 4 → 4: σ(3) = 4. 4 → 4 → 2 → 2 → 1: σ(4) = 1, ciclo (1 2 3 4). 5 → 6: σ(5) = 6. 6 → 2 → 7: σ(6) = 7. 7 → 7 → 4 → 5: σ(7) = 5, ciclo (5 6 7). "
  "8 è fisso; 9 → 5 → 5 → 9: fisso. Quindi σ = (1 2 3 4)(5 6 7).",
  [16, 17])

check("M8", periodo(se) == 12 and not pari(se) and (1 + 2 + 2 + 4) % 2 == 1 and norm(disj(ppow(se, 8))) == [(5, 7, 6)] and 1000 % 12 == 4
      and norm(disj(ppow(se, 1000))) == [(5, 6, 7)] and norm(disj(pinv(se))) == norm([(1, 4, 3, 2), (5, 7, 6)]))
M("periodo-parita", "Tipo, periodo, potenze e parità", [
    "Si scrive la permutazione in cicli disgiunti (metodo precedente).",
    "Tipo: le lunghezze in ordine decrescente, senza i punti fissi.",
    "Periodo: mcm delle lunghezze (non il prodotto).",
    "Potenza σ<sup>k</sup>: si riduce k modulo il periodo, poi ogni ciclo di lunghezza ℓ si eleva a k mod ℓ.",
    "Inversa: ogni ciclo letto al contrario.",
    "Parità: Σ(ℓ<sub>i</sub> − 1) scambi; pari se la somma è pari. Si può fare anche sui cicli di partenza non disgiunti."],
  "σ = (1 2 3 4)(5 6 7): tipo (4, 3); periodo mcm(4, 3) = 12; 3 + 2 = 5 scambi, dispari (sui fattori di partenza: 1 + 2 + 2 + 4 = 9, dispari, coerente). "
  "σ<sup>8</sup> = (1 2 3 4)<sup>0</sup>(5 6 7)<sup>2</sup> = (5 7 6). σ<sup>1000</sup>: 1000 = 12 · 83 + 4, σ<sup>4</sup> = (5 6 7). σ<sup>−1</sup> = (1 4 3 2)(5 7 6).",
  [18, 21])

M("verifica-gruppo", "Verificare se un'operazione definisce un gruppo", [
    "Chiusura: il risultato sta nell'insieme? (Se togli un elemento, controlla che non lo si possa ottenere.)",
    "Associatività: si sviluppano a mano (x ∗ y) ∗ z e x ∗ (y ∗ z).",
    "Neutro: si risolve x ∗ e = x <b>per ogni</b> x (e non dipende da x); controllare anche e ∗ x se non è commutativa.",
    "Inverso: per ogni x fissato si risolve x ∗ y = e (y dipende da x); basta un elemento senza inverso per dire no.",
    "Commutatività, se richiesta: confrontare x ∗ y e y ∗ x (con operazioni strane calcolare entrambi gli ordini su un esempio)."],
  "a ∗ b = a + b − 1 su ℤ. Chiusura: ovvia. Associativa: (a ∗ b) ∗ c = a + b + c − 2 = a ∗ (b ∗ c). Neutro: a + e − 1 = a ⟺ e = 1. Inverso di a: a + y − 1 = 1 ⟺ y = 2 − a ∈ ℤ. "
  "Commutativa. Gruppo abeliano. Invece (ℤ, −) non è nemmeno un semigruppo: (1 − 2) − 3 = −4 ≠ 2 = 1 − (2 − 3).",
  [36, 42])

M("dimostrazione-induzione", "Dimostrazione per induzione", [
    "Si scrive P(n) e il primo valore n<sub>0</sub> per cui deve valere.",
    "Base: si verifica P(n<sub>0</sub>) calcolando i due membri.",
    "Ipotesi induttiva: si assume P(n) per un n ≥ n<sub>0</sub> generico.",
    "Passo: si parte da P(n + 1) e si fa comparire P(n) (somme: si separa l'ultimo addendo; disuguaglianze: si moltiplica o si somma).",
    "Si usa l'ipotesi e si arriva alla formula con n + 1 al posto di n.",
    "Conclusione: per il principio di induzione P(n) vale per ogni n ≥ n<sub>0</sub>."],
  "1<sup>2</sup> + … + n<sup>2</sup> = n(n + 1)(2n + 1)/6 per n ≥ 1. Base: 1 = 1 · 2 · 3/6. Passo: 1<sup>2</sup> + … + n<sup>2</sup> + (n + 1)<sup>2</sup> = n(n + 1)(2n + 1)/6 + (n + 1)<sup>2</sup> "
  "= (n + 1)/6 · (2n<sup>2</sup> + n + 6n + 6) = (n + 1)(n + 2)(2n + 3)/6, che è la formula con n + 1 (perché 2n + 3 = 2(n + 1) + 1).",
  [3])

fm = lambda m, k: m * m - k
check("M11", fm(1, 0) == fm(-1, 0) == 1 and all(fm(0, -a) == a for a in range(-50, 51)) and all((2 * k + 1) % 2 for k in range(-50, 51)))
M("iniettiva-suriettiva", "Iniettività e suriettività in pratica", [
    "Si leggono dominio e codominio (la stessa formula cambia proprietà).",
    "Iniettiva: si suppone f(x) = f(y) e si prova a dedurre x = y. Se non si riesce, si cercano due elementi diversi con la stessa immagine.",
    "Suriettiva: dato y nel codominio, si risolve f(x) = y e si controlla che la soluzione stia nel dominio (intera, positiva, …).",
    "Per un «no» basta un controesempio esplicito.",
    "Biettiva se valgono entrambe; allora l'inversa è x = (la soluzione trovata al passo della suriettività)."],
  "f : ℤ × ℤ → ℤ, f(m, n) = m<sup>2</sup> − n. Non iniettiva: (1, 0) ≠ (−1, 0) ma f(1, 0) = f(−1, 0) = 1. Suriettiva: dato a ∈ ℤ, f(0, −a) = a. "
  "Invece g : ℤ → ℤ, g(n) = 2n + 1 è iniettiva (2n + 1 = 2m + 1 ⟹ n = m) ma non suriettiva: g(n) = 2 darebbe n = 1/2 ∉ ℤ.",
  [8, 48])

ker30 = [a for a in range(30) if pow(2, a, 7) == 1]
check("M12", ker30 == list(range(0, 30, 3)) and sorted({pow(2, a, 7) for a in range(30)}) == [1, 2, 4]
      and sorted({pow(2, a, 7) for a in (2, 3, 5)}) == [1, 4] and [a for a in range(30) if pow(2, a, 7) in (2, 3)] == list(range(1, 30, 3)))
M("omomorfismo-nucleo", "Omomorfismo: buona definizione, nucleo, immagine (non ancora nei riassunti)", [
    "Si scrivono le due operazioni (a sinistra quella del dominio, a destra quella del codominio).",
    "Se il dominio è ℤ<sub>m</sub> e la legge usa un rappresentante: si controlla che non dipenda da esso (per [n] ↦ g<sup>n</sup> serve per(g) | m).",
    "Omomorfismo: f(x ∗ y) = f(x) ∗ f(y) con x, y generici.",
    "Nucleo: gli x con f(x) = neutro del codominio. Immagine: tutti i valori f(x).",
    "Controllo: |dominio| = |ker f| · |Im f|; f iniettiva ⟺ ker f = {neutro}.",
    "Controimmagine di un elemento: vuota oppure un laterale del nucleo."],
  "φ : ℤ<sub>30</sub> → ℤ<sub>7</sub><sup>×</sup>, [a] ↦ [2<sup>a</sup>]. [2] ha periodo 3 in ℤ<sub>7</sub><sup>×</sup> (2, 4, 1) e 3 | 30: ben definita. φ([a] + [b]) = [2<sup>a+b</sup>] = [2<sup>a</sup>][2<sup>b</sup>]: omomorfismo. "
  "ker φ = {[a] : 3 | a} = {[0], [3], …, [27]}, 10 elementi; Im φ = {[1], [2], [4]}; 30 = 10 · 3, non iniettiva. φ({[2], [3], [5]}) = {[4], [1]}; φ<sup>−1</sup>({[2], [3]}) = {[1], [4], …, [28]} (a ≡ 1 mod 3).",
  [45])

check("M13", comb(8, 3) * 2 * comb(5, 2) * comb(3, 2) // 2 == 1680 == formula_tipo(8, (3, 2, 2)))
M("permutazioni-di-un-tipo", "Contare le permutazioni di un tipo (visto al tutorato)", [
    "Si completa il tipo con i punti fissi come cicli di lunghezza 1.",
    "Si scelgono gli elementi del primo ciclo, (n su ℓ<sub>1</sub>), e i modi di disporli in ciclo, (ℓ<sub>1</sub> − 1)!.",
    "Si ripete con gli elementi rimasti per ogni ciclo.",
    "Si divide per m<sub>j</sub>! per ogni gruppo di m<sub>j</sub> cicli con la stessa lunghezza.",
    "Controllo con la formula n!/(1<sup>m<sub>1</sub></sup>m<sub>1</sub>! · 2<sup>m<sub>2</sub></sup>m<sub>2</sub>! ⋯)."],
  "Tipo (3, 2, 2) in S<sub>8</sub> (un punto fisso): (8 su 3) · 2! · (5 su 2) · 1 · (3 su 2) · 1 / 2! = 56 · 2 · 10 · 3 / 2 = 1680. Con la formula: 8!/(3 · 2<sup>2</sup> · 2! · 1) = 40 320/24 = 1680.",
  [17, 49])
