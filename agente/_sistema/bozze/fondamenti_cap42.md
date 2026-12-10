# 42. Riusare i circuiti: sottrazione, NOR, confronto, zero e overflow

L'idea dei lucidi è che l'ALU non ha un circuito nuovo per ogni operazione: **riusa** quelli che ha, aggiungendo poche linee di controllo che modificano i dati in ingresso o l'uscita. Funziona perché esistono identità tra le operazioni (come tra logaritmo ed esponenziale), e qui le identità sono quelle della logica e dell'aritmetica binaria.

## La sottrazione con l'addizionatore

Il complemento a due di b (capitolo 4) si può calcolare in due modi equivalenti, perché il complemento a due è uno solo:
- regola già vista: da destra, si copiano le cifre fino al primo 1 compreso e si scambiano tutte le altre;
- regola usata dall'ALU: **si scambia ogni bit** (si fa il NOT bit per bit) e poi **si aggiunge 1**.

Per esempio con 4 bit, b = 0101 (5): NOT bit per bit dà 1010, più 1 dà 1011, che è −5. Perché funziona: guardando b da destra, le cifre fino al primo 1 compreso sono del tipo 10…0; dopo il NOT diventano 01…1 e sommare 1 le riporta a 10…0 con un riporto che si propaga fino a quello zero; le cifre più a sinistra restano scambiate. È la regola precedente (per esempio b = 0100: NOT = 1011, più 1 = 1100 = −4).

**Proposizione.** In complemento a due, a − b = a + ¬b + 1, dove ¬b è il NOT di ogni bit di b.

(In parole povere: per sottrarre b si somma b «rovesciato» e si aggiunge 1, così basta l'addizionatore.)

dove ¬b è il NOT di ogni bit di b. Per farlo con un'ALU a 1 bit si aggiunge un multiplexer prima dell'ingresso b, che sceglie tra b e ¬b secondo un controllo **Binvert**, e si pone il **CarryIn** della prima fetta uguale a 1 (è il «+1»; le altre fette ricevono il riporto dalla precedente). L'operazione resta la somma (codice 10): non si definisce nessun circuito nuovo; cambiano solo due controlli.

**Esempio.** 7 − 5 con 4 bit: a = 0111, ¬b = 1010, CarryIn = 1. Somma 0111 + 1010 + 1 = 10010, si butta il riporto finale e resta 0010 = 2.

Poiché per la differenza i controlli Binvert e CarryIn valgono sempre insieme 1 e per la somma entrambi 0, nei lucidi si usa **una sola linea**, chiamata **Bnegate**, per entrambi: CarryIn della prima fetta = Binvert = Bnegate.

## Il NOR dall'AND

Per il NOR si usa De Morgan: ¬(a ∨ b) = ¬a ∧ ¬b. L'ALU ha già l'AND, quindi basta invertire **entrambi** gli ingressi prima. Serve allora un secondo multiplexer sull'ingresso a, comandato da **Ainvert**, e si pone Ainvert = 1, Binvert = 1 e Operation = 00 (AND). Il NOR richiede quindi quattro bit di controllo: **1 1 0 0** (Ainvert, Binvert, Operation). Il CarryIn non ha effetto sull'AND.

## La tabella dei controlli

Le linee di controllo sono quattro: Ainvert (1 bit), Bnegate (1 bit) e Operation (2 bit).

```
funzione   Ainvert  Bnegate  Operation   controlli
AND          0        0        00         0000
OR           0        0        01         0001
ADD          0        0        10         0010
SUB          0        1        10         0110
SLT          0        1        11         0111
NOR          1        1        00         1100
```

La stessa ALU, cambiando i controlli, calcola AND, OR, somma, differenza, NOR e confronto, senza aggiungere operazioni nuove. Nei lucidi la sottrazione e la SLT hanno Binvert = 1; il NOR richiede anche Ainvert = 1. Il docente avverte che i lucidi sono a tratti incompleti: l'idea è mostrare come la logica guida la costruzione dell'ALU.

## Il confronto: slt

L'istruzione **slt** (set on less than) restituisce 1 se a < b e 0 altrimenti. Si riusa la sottrazione: a < b equivale a a − b < 0, cioè al **bit di segno** della differenza uguale a 1 (complemento a due).

Il risultato deve essere un numero di 64 bit che vale 0 o 1: tutti i bit a 0 tranne quello meno significativo, che è il risultato del confronto. Per questo:
- ogni fetta ha un quarto ingresso al multiplexer di uscita, **Less** (codice Operation 11);
- le fette dalla 1 alla 63 hanno Less = 0 (il risultato lì è 0);
- la fetta 0 (meno significativa) riceve come Less il **bit di segno** della differenza;
- l'ultima fetta (la più significativa, la 63) ha un'uscita in più, **Set**, che è il bit di somma dell'addizionatore: è il segno di a − b e viene riportato indietro, come ingresso Less della fetta 0.

In sintesi: si esegue a − b, si ignora il risultato (a parte il segno), si mettono a 0 i bit dal 63 al 1 e il bit di segno nella posizione meno significativa. Il bit di segno è già calcolato dall'ultima fetta, ma deve tornare «nel posto giusto».

(Precisazione nostra, controllata con tutte le coppie a 4 bit: il bit di segno di a − b dà il confronto giusto solo se la sottrazione **non va in overflow**. Con overflow il segno è quello sbagliato: per esempio 7 − (−8) = 15 non sta in 4 bit e dà 1111 = −1, quindi il segno direbbe 7 < −8. Il confronto corretto è segno ⊕ overflow, che usa l'uscita Overflow del prossimo paragrafo.)

## L'overflow

**Definizione.** La somma o la differenza in complemento a due (capitolo 4) ha **overflow** se i due operandi dell'addizionatore hanno lo stesso segno e il risultato ha segno opposto. In quel caso non è un vero risultato ma solo il risultato modulo 2^{n}.

(In parole povere: due numeri dello stesso segno sommati non possono cambiare segno; se succede, il risultato è uscito dall'intervallo rappresentabile.)

L'ultima fetta ha perciò un blocco **Overflow detection**, disegnato nei lucidi come una scatola nera con l'uscita Overflow. La condizione, ricavata dalla definizione (la formula non è nei lucidi): se a′ e b′ sono i bit di segno degli ingressi dell'addizionatore e s il bit di segno della somma, allora **Overflow = (a′ = b′) ∧ (s ≠ a′)**. Per la sottrazione gli ingressi dell'addizionatore sono a e ¬b.

**Esempio.** 5 + 4 con 4 bit: 0101 + 0100 = 1001, due positivi con risultato negativo: overflow, il valore 9 non sta in 4 bit.

Il segnale non blocca il calcolo: segnala che il risultato non è affidabile. Poi un programma raffinato può usarlo per decidere se fidarsi.

## Il test di uguaglianza: beq

Per l'istruzione **beq** (branch if equal: salta se due registri sono uguali) si fa la differenza a − b e si guarda se il risultato è **zero**: a − b = 0 se e solo se a = b. Per questo l'ALU ha un'uscita **Zero** che vale 1 se **tutti** i bit del risultato sono 0: è il NOR di tutti i bit di Result (un OR grande seguito da un NOT).

(Precisazione: Zero vale a = b solo se l'ALU sta eseguendo la sottrazione, controlli 0110; con altri controlli è solo il NOR dei bit di Result.) È un altro esempio di riuso: la differenza serve per calcolare l'uguaglianza, un confronto che l'ALU deve saper fare (il docente lo cita come test «importante»; lo schema con il NOR sui bit del risultato è nei lucidi dopo la fine della lezione, e a voce ha solo accennato all'uscita Zero).

## Il circuito completo

```
ingressi: a, b (64 bit), Ainvert, Bnegate, Operation (2 bit)
          (il CarryIn della fetta 0 è collegato a Bnegate)
uscite:   Result (64 bit), Overflow, Zero
```

L'ALU a 64 bit è una catena di 64 fette, con Ainvert, Bnegate e Operation duplicati a tutte. Il simbolo comune di un'ALU (un trapezio con una tacca, con le uscite Zero, Result, Overflow e CarryOut) è usato anche per l'addizionatore: per questo è prassi scrivere dentro quale dei due componenti si intende.

Trappola d'esame: la sottrazione non è un circuito nuovo ma l'addizionatore con b invertito e CarryIn = 1: a − b = a + ¬b + 1. Senza il «+1» si ottiene a + ¬b = a − b − 1.
