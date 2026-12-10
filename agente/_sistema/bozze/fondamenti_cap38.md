# 38. Mezzo addizionatore e addizionatore completo

## La somma di due bit

Lo XOR è la somma modulo 2: 0 ⊕ 0 = 0, 0 ⊕ 1 = 1, 1 ⊕ 0 = 1 e 1 ⊕ 1 = 0 (perché 1 + 1 = 2 ≡ 0). Quindi basta uno XOR per ottenere la cifra di una somma binaria. Ma nel caso 1 + 1 si perde un'informazione: il risultato è 10, scrivo 0 e **riporto** 1. Servono allora due uscite: la cifra somma e il riporto (~carry~).

Un circuito con più uscite si descrive con una formula per ogni uscita. Si risolve il problema un'uscita alla volta e gli ingressi si condividono con i fan out (capitolo 34).

## Mezzo addizionatore

**Definizione.** Un **mezzo addizionatore** (~half adder~) riceve due bit x, y e produce due bit: la somma s e il riporto c, in modo che x + y sia il numero binario di due cifre cs.

(In parole povere: è l'addizione di due cifre in colonna, quando sotto non arriva nessun riporto da destra.)

```
 x  y | c  s
 1  1 | 1  0
 1  0 | 0  1
 0  1 | 0  1
 0  0 | 0  0
```

Dalla tavola si legge subito: **s = x ⊕ y** e **c = x ∧ y** (c'è riporto solo se entrambi i bit sono 1). Per lo XOR si usa la versione a quattro porte del capitolo 37, (x ∨ y) ∧ ¬(x ∧ y). L'AND x ∧ y compare due volte (come riporto e dentro lo XOR): il filo si biforca con un fan out prima della negazione e l'AND si realizza una volta sola. In tutto: OR, AND, NOT e un secondo AND, cioè 4 porte.

Il mezzo addizionatore ha due difetti:
- somma solo due bit, mentre i numeri dei calcolatori ne hanno 32 o 64: servono tanti circuiti;
- non ha un ingresso per il riporto: va bene solo per la prima colonna, ma ogni colonna successiva deve tenere conto del riporto della precedente.

## Addizionatore completo

**Definizione.** Un **addizionatore completo** (~full adder~) riceve tre bit x, y, z (z è il riporto che arriva dalla colonna precedente) e produce la somma s e il riporto c, in modo che x + y + z sia il numero binario cs.

(In parole povere: è una colonna dell'addizione a mano, con i due bit da sommare più il riporto di prima.)

```
 x  y  z | c  s
 1  1  1 | 1  1
 1  1  0 | 1  0
 1  0  1 | 1  0
 1  0  0 | 0  1
 0  1  1 | 1  0
 0  1  0 | 0  1
 0  0  1 | 0  1
 0  0  0 | 0  0
```

**Somma.** s = x ⊕ y ⊕ z, senza parentesi perché la somma modulo 2 è associativa: si possono fare due XOR in cascata (la tavola si controlla sulle otto righe).

**Riporto.** Si ragiona riga per riga, contando gli ingressi uguali a 1: con tre 1 la somma è 11, con due 1 è 10, con un solo 1 o nessuno il riporto non c'è. Quindi c = 1 se e solo se **almeno due ingressi su tre valgono 1**:

c = (x ∧ y) ∨ (x ∧ z) ∨ (y ∧ z)

Le coppie possibili sono solo tre (l'ordine non conta e (x ∧ y) ∨ (y ∧ x) è la stessa cosa per commutatività e idempotenza).

**Dalla forma normale disgiuntiva.** Il riporto vale 1 nelle righe 111, 110, 101, 011, quindi c = xyz ∨ xy¬z ∨ x¬yz ∨ ¬xyz. Si usa la regola (E ∧ a) ∨ (E ∧ ¬a) = E (infatti E ∧ (a ∨ ¬a) = E ∧ 1 = E), dopo aver scritto xyz tre volte per idempotenza:

- xyz ∨ xy¬z = xy (con E = xy, a = z);
- xyz ∨ x¬yz = xz (con E = xz, a = y);
- xyz ∨ ¬xyz = yz (con E = yz, a = x).

Resta c = xy ∨ xz ∨ yz. Raccogliendo z si ha anche c = xy ∨ z(x ∨ y), la forma disegnata dal libro.

**La forma del vecchio corso di Architettura.** I lucidi del vecchio corso di Architettura, che il docente cita, preferivano una terza formula (le prime due sono quella «a coppie» e quella del libro):

c = (x ∧ y) ∨ ((x ⊕ y) ∧ z)

che riusa lo XOR x ⊕ y già calcolato per la somma: un circuito con due XOR, due AND e un OR. È equivalente alla precedente, per casi.
- Se x ∧ y = 1, il primo termine vale 1 e quindi anche tutto il riporto, in entrambe le formule.
- Se x ∧ y = 0, il primo termine sparisce (0 è neutro per ∨) e resta da confrontare (x ⊕ y) ∧ z con z ∧ (x ∨ y). Ma con x ∧ y = 0 lo XOR coincide con l'OR (differiscono solo per x = y = 1), quindi sono uguali.

Le formule sono tutte corrette. Quale circuito conviene realizzare (meno porte, meno transistor) è un problema da ingegneri; al computer scientist spetta **certificare** che il circuito calcoli quello che deve, per esempio controllando le otto righe.

**Il mezzo addizionatore è un caso particolare.** Se in un addizionatore completo si pone z = 0, si ottiene s = x ⊕ y e c = (x ∧ y) ∨ ((x ⊕ y) ∧ 0) = x ∧ y: il mezzo addizionatore. Per questo si può usare lo stesso circuito per tutte le colonne, mettendo riporto 0 nella prima. Il libro preferisce un circuito speciale per la prima colonna.

## Somma di numeri a n bit

Per sommare due numeri di n bit si dispongono n circuiti, uno per colonna: il riporto uscente della colonna i diventa il riporto entrante della colonna i + 1 (è l'algoritmo della scuola elementare, da destra a sinistra).

```
     x3 y3              x2 y2              x1 y1
      |  |               |  |               |  |
   +--v--v--+         +--v--v--+         +--v--v--+
z4 <| FULL   |<-riporto-| FULL   |<-riporto-| HALF   |
   +----+---+         +----+---+         +----+---+
        |                  |                  |
        z3                 z2                 z1
```

**Esempio (Esempio 11.5.15 del libro).** Somma 011 + 101 con un mezzo addizionatore e due addizionatori completi.

- Colonna 1 (mezzo addizionatore): x₁ = 1, y₁ = 1, 1 + 1 = 10: z₁ = 0, riporto 1.
- Colonna 2: x₂ = 1, y₂ = 0, riporto 1, 1 + 0 + 1 = 10: z₂ = 0, riporto 1.
- Colonna 3: x₃ = 0, y₃ = 1, riporto 1, 0 + 1 + 1 = 10: z₃ = 0, riporto 1.
- Il riporto finale è z₄ = 1. Risultato: z₄z₃z₂z₁ = 1000, cioè 3 + 5 = 8.

**Il riporto finale.** L'ultimo riporto, uscente dalla colonna più significativa, non ha un posto dove andare. Si può:
- scartarlo: la somma è allora fatta modulo 2^{n} e non è una vera somma;
- usarlo come **segnalatore di overflow** (per numeri senza segno): se vale 1 il risultato non sta in n bit; per i numeri con segno in complemento a due vale la regola dei segni del capitolo 4;
- passarlo come riporto entrante a un'altra somma: due somme a 32 bit si combinano in una a 64 bit, e così per numeri di migliaia di cifre binarie (il docente cita 2048). È ciò che fa un calcolatore con numeri molto lunghi.

Trappola d'esame: il mezzo addizionatore ha due ingressi e non può ricevere un riporto; l'addizionatore completo ha tre ingressi (x, y, riporto entrante) e due uscite (somma, riporto uscente). Per verificare un addizionatore completo si controllano entrambe le uscite su tutte le otto righe.

Il circuito di questo capitolo è combinatorio: non ha cicli e non ricorda niente, ogni colonna ha bisogno del proprio circuito. Il capitolo 43 mostra come, con un po' di memoria, ne basti uno solo.
