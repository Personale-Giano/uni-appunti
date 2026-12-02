# Capitolo 24: Laboratorio 8: Matrici Ragged e i Dati degli Iris
## Es 4: il file iris.c
Il quarto esercizio chiede di completare `iris.c` del codice iniziale, seguendo i prototipi delle funzioni da implementare. I dati sono le lunghezze dei petali, in centimetri, di tre specie di iris (Iris Setosa, Iris Versicolor, Iris Virginica), un estratto del famoso insieme di dati pubblicato dallo statistico Ronald Fisher nel 1936. Il programma calcola per ogni specie la media e i valori estremi, poi elimina i campioni con valori estremi e ricalcola la media.

## Le matrici ragged
I campioni non sono lo stesso numero per ogni specie: 23 per la Setosa, 18 per la Versicolor, 31 per la Virginica. Il file li memorizza in una matrice rettangolare `float mat[ROWS][COLS]` con `ROWS` uguale a 3 e `COLS` uguale a 40, una riga per specie, più un array di lunghezze:

```c
size_t rags[ROWS] = { 23, 18, 31 };
```

**Definizione.** Una **matrice ragged** (in inglese ~ragged~ vuol dire «sfrangiato», «irregolare») è una matrice in cui ogni riga ha una sua lunghezza. Nel file è realizzata con una matrice rettangolare di capacità `ROWS × COLS` e un array `rags[]`: la riga `r` usa solo gli elementi di indice in [0, rags[r]), con 0 ≤ rags[r] ≤ COLS.

(In parole povere: è una tabella in cui ogni riga si ferma a un punto diverso, come le righe di una pagina di testo. Si prepara un foglio abbastanza largo per la riga più lunga e si annota a parte dove finisce ciascuna.)

È il modello dimensione-capacità del capitolo 17 di questo laboratorio applicato riga per riga: `COLS` è la capacità di ogni riga, `rags[r]` la sua dimensione. Gli elementi oltre `rags[r]` esistono in memoria ma non fanno parte dei dati. Nel file valgono 0, perché quando un inizializzatore tra graffe elenca meno valori della dimensione, il C mette a zero tutti gli elementi restanti (precisazione aggiunta); le funzioni però non devono mai leggerli.

Per leggere i dati di una riga il ciclo usa quindi `rags[r]` come limite, non `COLS`:

```c
for (size_t j = 0; j < rags[r]; j++) {
    // mat[r][j] è un campione valido della specie r
}
```

Il file usa anche un array di stringhe per i nomi delle specie, `const char* specie[ROWS]`: ogni elemento è un puntatore al primo carattere di una stringa letterale, e il `main` lo stampa con `%-20s`, cioè allineato a sinistra su 20 caratteri.

## Le tre funzioni
Seguono soluzioni possibili (non nelle slide), controllate a mano e simulando il programma in Python con numeri `float`. Tutte ricevono la matrice, l'array `rags` e l'indice di riga `r`, e lavorano solo su quella riga.

**media_riga.** Calcola e restituisce la media dei valori della riga `r`:

```c
float media_riga(const float mat[ROWS][COLS],
                 const size_t rags[ROWS],
                 const size_t r)
{
    float somma = 0;
    for (size_t j = 0; j < rags[r]; j++) {
        somma += mat[r][j];
    }
    float media = 0;
    if (rags[r] > 0) {
        media = somma / rags[r];
    }
    return media;
}
```

È la somma degli elementi del capitolo 24 della teoria, divisa per il numero di campioni. Nella divisione `somma / rags[r]` il `size_t` viene convertito in `float`, quindi la divisione è reale e non intera. Il caso della riga vuota non è nella specifica: restituire 0 evita una divisione per zero, ma è una scelta (considerazione aggiunta).

**minmax_riga.** Trova il minimo e il massimo della riga `r` e li scrive in `*pMin` e `*pMax`. Servono due risultati, quindi la funzione li restituisce attraverso due puntatori, con il passaggio per riferimento simulato del capitolo 32 della teoria:

```c
void minmax_riga(const float mat[ROWS][COLS],
                 const size_t rags[ROWS],
                 const size_t r, float *pMin, float* pMax)
{
    if (rags[r] > 0) {
        float min = mat[r][0];
        float max = mat[r][0];
        for (size_t j = 1; j < rags[r]; j++) {
            if (mat[r][j] < min) {
                min = mat[r][j];
            }
            if (mat[r][j] > max) {
                max = mat[r][j];
            }
        }
        *pMin = min;
        *pMax = max;
    }
}
```

Minimo e massimo partono dal primo elemento, che quindi deve esistere: con una riga vuota non c'è un minimo da restituire, e la funzione lascia invariati `*pMin` e `*pMax` (scelta nostra: la specifica non dice cosa fare). Il `main` la chiama con `&min_vals[i]` e `&max_vals[i]`, gli indirizzi di due elementi di array, così i risultati di ogni specie finiscono negli array `min_vals` e `max_vals`.

**filtra_riga_minmax.** Tiene nella riga `r` solo gli elementi strettamente maggiori di `min` e strettamente minori di `max`, e aggiorna `rags[r]`. È la riduzione sul posto del capitolo 17 di questo laboratorio, applicata a una riga:

```c
void filtra_riga_minmax(float mat[ROWS][COLS],
                        size_t rags[ROWS],
                        const size_t r,
                        float min, float max)
{
    size_t k = 0;                         // prossima posizione in cui scrivere
    for (size_t j = 0; j < rags[r]; j++) {
        if (mat[r][j] > min && mat[r][j] < max) {
            mat[r][k] = mat[r][j];
            k++;
        }
    }
    rags[r] = k;                          // nuova lunghezza della riga
}
```

Qui `rags` non è `const`, perché la funzione cambia la lunghezza della riga. Non serve un puntatore a parte, come `p_aLen` del capitolo 18 di questo laboratorio: un parametro array è già un indirizzo, quindi scrivere in `rags[r]` modifica l'array del `main`. Il filtro elimina **tutte** le copie del minimo e del massimo, non solo una: nella Setosa il valore massimo 1.7 compare tre volte, e spariscono tutte e tre.

I confronti `mat[r][j] > min` e `mat[r][j] < max` tra `float` qui sono affidabili, anche se 1.4 o 1.7 non sono rappresentabili esattamente in binario: `min` e `max` sono copie esatte di valori della stessa matrice, quindi un campione uguale al minimo ha esattamente gli stessi bit (precisazione aggiunta). Confrontare con `==` due `float` ottenuti da calcoli diversi sarebbe invece rischioso.

(In parole povere: si scorre la riga e si fanno avanzare verso sinistra solo i campioni «normali», saltando il più piccolo e il più grande; alla fine si sposta il segnaposto della fine della riga.)

## L'output e le differenze con la slide
Con i dati di `iris.c` e le funzioni sopra, la simulazione dà questo output:

```
Specie            Campioni Media  Estremi
Iris Setosa          23    1.43   (min: 1.00 max: 1.70)
Iris Versicolor      18    4.26   (min: 3.30 max: 4.90)
Iris Virginica       31    5.62   (min: 4.50 max: 6.90)

Dopo eliminazione valori estremi:
Specie            Campioni Media
Iris Setosa          19    1.41
Iris Versicolor      16    4.28
Iris Virginica       29    5.61
```

I valori si possono controllare a mano. Per la Setosa la somma dei 23 campioni è 32.9, e 32.9 / 23 ≈ 1.430; tolti l'unico 1.0 e i tre 1.7 restano 19 campioni con somma 32.9 − 1.0 − 5.1 = 26.8, e 26.8 / 19 ≈ 1.411. Per la Versicolor il minimo 3.3 e il massimo 4.9 compaiono una volta sola, quindi restano 16 campioni.

L'output atteso scritto nella slide coincide per la Versicolor, ma non per le altre due specie (precisazione aggiunta):

- la prima tabella della slide non ha la colonna `Campioni` (l'intestazione è `Specie Media Estremi`), mentre il `printf` del `main` la stampa;
- per la Setosa la slide dà media 1.41 prima del filtro e 15 campioni con media 1.40 dopo;
- per la Virginica la slide dà 25 campioni con media 5.68 dopo il filtro.

Con i dati del file questi numeri non si possono ottenere: il minimo e il massimo della slide sono gli stessi del file, e il filtro può togliere solo i campioni uguali a essi, cioè 4 nella Setosa e 2 nella Virginica. È probabile che l'output della slide sia stato prodotto con un'altra versione dei dati o del programma; per controllare la propria soluzione conviene usare i valori calcolati sopra (da verificare a lezione, se il docente lo commenta).

## Riepilogo
- Una matrice ragged ha righe di lunghezze diverse: si realizza con una matrice `ROWS × COLS` e un array `rags[]`, e la riga `r` usa solo [0, rags[r]).
- I cicli su una riga ragged si fermano a `rags[r]`, mai a `COLS`; gli elementi oltre sono residui.
- Media: somma diviso numero di campioni, con la divisione reale. Minimo e massimo: due risultati, quindi due puntatori.
- Il filtro sul posto riduce la riga e aggiorna `rags[r]`, che il chiamante vede perché un parametro array è un indirizzo.
- Con i dati di `iris.c` dopo il filtro restano 19, 16 e 29 campioni; la slide riporta numeri diversi per Setosa e Virginica.

Il capitolo 25 raccoglie gli esercizi del laboratorio che stanno sulla pagina Moodle.
