# 46. Progettare automi, automi equivalenti e limiti degli automi

(Libro §12.2 e lezione dell'11 dic 2026.)

## Come si progetta un automa

Il metodo è quello delle macchine (capitolo 44): gli stati sono ciò che serve ricordare della parte già letta, lo stato iniziale è quello della **stringa vuota**, da ogni stato esce una freccia per ciascun simbolo. In più si cerchiano due volte gli stati in cui la risposta deve essere sì, e la prova si fa anche sulla stringa vuota.

**Esempio (Esempio 12.2.8, svolto a lezione).** Un automa che accetta le stringhe su {a, b} che **non contengono a**. Due stati: NA («nessuna a finora») e A («ho trovato una a»). NA è iniziale (nella stringa vuota non ci sono a) ed è l'unico di accettazione. Da NA con b si resta in NA, con a si va in A. Da A non si esce più, qualunque cosa si legga: una a trovata non si può cancellare. A è uno stato **bloccante** (pozzo) di rifiuto. L'automa accetta correttamente anche la stringa vuota.

**Esempio (Esempio 12.2.9, svolto a lezione).** Le stringhe su {a, b} con un numero **dispari** di a. Due stati: E (numero pari di a finora) e O (dispari). Ogni a fa passare da E a O e da O a E; ogni b (e, osserva il docente, qualunque altro simbolo si aggiungesse) lascia lo stato com'è. Lo stato iniziale è E, perché la stringa vuota contiene 0 a e 0 è pari; lo stato di accettazione è O.

![L'automa che accetta le stringhe con un numero dispari di a (Figura 12.2.7): E iniziale, O di accettazione.](figure/fond/automa_dispari_a.png|6)

Per esempio bab è accettata (una a), abab no (due a). Un uso indicato dal docente: un primo controllo sulle parentesi, il cui numero totale deve essere pari. È solo una condizione necessaria: «)(» ha parità giusta ma è sbagliata.

## L'automa come algoritmo

Un automa è in sostanza un algoritmo che decide se una stringa è accettata. Per l'automa di E e O:

```
fsa(s, n) {
  state = 'E'
  for i = 1 to n {
    if (state == 'E' && s[i] == 'a')
      state = 'O'
    else if (state == 'O' && s[i] == 'a')
      state = 'E'
  }
  if (state == 'O') return "Accept"
  else return "Reject"
}
```

Attenzione: nell'Algoritmo 12.2.10 del libro i due `if` sono scritti uno dopo l'altro, senza `else`. Così, leggendo una a nello stato E, il primo `if` porta in O e il secondo riporta subito in E: l'algoritmo del libro resta sempre in E e **non accetta mai nessuna stringa** (per esempio «a», che ha una sola a e va accettata). Lo stesso errore c'è nella soluzione ufficiale dell'Esercizio 32. Serve l'`else` (o un'istruzione `switch`).

## Automi equivalenti

**Definizione.** Gli automi a stati finiti A e A′ sono **equivalenti** se Ac(A) = Ac(A′).

(In parole povere: due automi sono equivalenti se dicono sì esattamente alle stesse stringhe, anche se dentro sono fatti in modo diverso, per esempio con un numero diverso di stati.)

La relazione «A è equivalente ad A′» è una relazione di equivalenza sugli automi: ogni classe contiene automi che accettano tutti lo stesso insieme di stringhe.

**Esempio (Esempio 12.2.12, svolto a lezione).** L'automa a tre stati della Figura 12.2.8 è equivalente a quello di NA e A.

![(a) L'automa che accetta le stringhe senza a (Figura 12.2.6); (b) un automa equivalente con tre stati (Figura 12.2.8).](figure/fond/automi_nessuna_a.png|15)

Perché accettano le stesse stringhe: con sole b l'automa (b) resta in σ₀, che è di accettazione. Alla prima a passa in σ₁; da lì tutte le frecce portano in σ₁ o in σ₂, e nessuno dei due è di accettazione, quindi non si torna più ad accettare. Il docente lo prova con solo b, con una a seguita da b e con più a; per esempio: bbbbb accettata (resta in σ₀), bbabbb rifiutata (finisce in σ₁), bbabbaabb rifiutata (finisce in σ₂, bloccante). In più l'automa (b) distingue «nessuna a», «una a» e «due o più a», ma questa informazione è sprecata: l'uscita di un automa è un solo bit.

Anche i due automi del capitolo 45 per «finisce per a» (con tre e con due stati) sono equivalenti.

## Che cosa un automa non può fare

Il numero di stati è fissato, quindi un automa può contare solo fino a un limite deciso prima: può distinguere «0, 1, 2, …, 10, più di 10» ma non tenere un contatore che cresce senza limite. Per questo, a lezione:
- **Non** esiste un automa che decida se le a sono più delle b: quando le a superano le b bisogna ricordare di quanto, altrimenti leggendo altre b non si sa quando si torna in parità.
- **Non** esiste un automa che controlli che le parentesi siano bilanciate: bisogna ricordare quante parentesi sono ancora da chiudere (un numero senza limite superiore) e controllare che non diventi mai negativo. Con circa 100 stati (uno per ogni numero di parentesi aperte da 0 a 100, più uno di rifiuto) si controllano le espressioni con al più 100 parentesi aperte, ma oltre bisogna rifiutare per mancanza di stati: risolve solo un'approssimazione del problema. Un calcolatore vero (architettura di von Neumann) può invece chiedere altra memoria.

Le parentesi bilanciate sono il tipico linguaggio context-free (capitolo 48) che non è regolare, e quindi non è riconosciuto da nessun automa.

## Esercizi

**Esercizio 1 (Esercizio 22 del libro).** Stringhe su {a, b} con almeno una b. Due stati: σ₀ («nessuna b», iniziale, non di accettazione) con cappio a e freccia b verso σ₁; σ₁ («almeno una b», di accettazione) con cappio a, b.

**Esercizio 2 (Esercizio 24 del libro).** Esattamente due a. Quattro stati che contano le a: 0, 1, 2 e «3 o più» (bloccante). Ogni a fa avanzare di uno, ogni b lascia dove si è; si parte da 0 e solo lo stato 2 è di accettazione. Per esempio baab è accettata, aaba no.

**Esercizio 3 (quiz di ripasso svolto a lezione, registrazione 2025).** Che cosa accetta un automa uguale ad A ma con gli stati di accettazione scambiati con gli altri? Le frecce sono le stesse, quindi ogni stringa porta nello stesso stato finale: cambia solo la risposta. Accetta il **complemento** di Ac(A), cioè tutte le stringhe rifiutate da A (Esercizio 35 del libro). Vale solo perché l'automa è deterministico: da ogni stato esce esattamente una freccia per simbolo.

Trappola d'esame: in un automa (deterministico) da **ogni** stato esce **una e una sola** freccia per ogni simbolo di I. Gli stati «pozzo» vanno disegnati: se manca una freccia non è un automa a stati finiti secondo la definizione (lo diventa solo nella versione non deterministica, capitolo 49).
