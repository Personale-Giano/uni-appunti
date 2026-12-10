# 43. I laterali di un sottogruppo e il teorema di Lagrange

## Due relazioni di equivalenza

Per un sottogruppo H ≤ G si può chiedere: quali elementi di G «differiscono» tra loro per un elemento di H? Il modo più semplice è con due relazioni, le due relazioni sono uguali quando il gruppo è commutativo, e per H = Nℤ in ℤ si ritrovano le classi resto (capitolo 30).

**Definizione.** Sia G un gruppo e H ≤ G. Si definiscono su G due relazioni: x ∼_{1} y se x y^{−1} ∈ H; x ∼_{2} y se y^{−1} x ∈ H.

(In parole povere: la relazione x ∼_{1} y dice che x si ottiene da y moltiplicandolo a sinistra per un elemento di H (x y^{−1} = h significa x = h y); la relazione x ∼_{2} y dice che x si ottiene da y moltiplicandolo a destra per un elemento di H (y^{−1} x = h significa x = y h).)

**Proposizione.** ∼_{1} e ∼_{2} sono relazioni di equivalenza su G.

(In parole povere: le due relazioni dividono G in classi senza sovrapposizioni, come le classi resto dividono ℤ.)

Dimostrazione per ∼_{1} (dagli appunti del docente).

- Riflessiva: x ∼_{1} x significa x x^{−1} = e ∈ H, vero perché H è un sottogruppo.
- Simmetrica: se x y^{−1} ∈ H, allora anche il suo inverso (x y^{−1})^{−1} = (y^{−1})^{−1} x^{−1} = y x^{−1} sta in H (capitolo 38, punto 3), cioè y ∼_{1} x.
- Transitiva: se x y^{−1} ∈ H e y z^{−1} ∈ H, il loro prodotto x y^{−1} y z^{−1} = x z^{−1} sta in H, cioè x ∼_{1} z.

Per ∼_{2} la dimostrazione è analoga (non scritta negli appunti): x^{−1}x = e ∈ H; se y^{−1}x ∈ H allora (y^{−1}x)^{−1} = x^{−1}y ∈ H, cioè y ∼_{2} x; se y^{−1}x ∈ H e z^{−1}y ∈ H, allora (z^{−1}y)(y^{−1}x) = z^{−1}x ∈ H, cioè x ∼_{2} z. ∎

**Definizione.** Le classi di equivalenza rispetto a ∼_{1} si dicono **laterali destri** di H in G; quelle rispetto a ∼_{2} **laterali sinistri** di H in G.

Il nome viene dal lato su cui sta x: in Hx l'elemento x moltiplica da destra (laterale destro), in xH da sinistra (laterale sinistro).

## Descrizione dei laterali

(Dal libro, cap. 6, def. 6.13 e prop. 6.14; non è negli appunti, ma coincide con le definizioni precedenti.) Per g ∈ G si pone

- gH = { gh : h ∈ H } (laterale sinistro di g),
- Hg = { hg : h ∈ H } (laterale destro di g).

Il legame con le relazioni: x ∼_{2} y ⟺ y^{−1}x = h ∈ H ⟺ x = yh ∈ yH, quindi la classe di y per ∼_{2} è yH; analogamente x ∼_{1} y ⟺ x = hy ∈ Hy, e la classe di y per ∼_{1} è Hy. In notazione additiva (gruppo abeliano) i laterali si scrivono g + H.

**Proprietà** (dal libro, prop. 6.14, per i laterali sinistri; per i destri è analogo).

- Ogni laterale gH è in biezione con H, tramite h ↦ gh: è iniettiva per la cancellazione (capitolo 38) ed è suriettiva per definizione. Quindi |gH| = |H|.
- g_{1}H = g_{2}H se e solo se g_{1}^{−1}g_{2} ∈ H. In particolare xH = H se e solo se x ∈ H.
- I laterali formano una **partizione** di G: ogni g sta nel proprio laterale (g = ge), e due laterali o coincidono o sono disgiunti (è la proprietà delle classi di equivalenza, capitolo 4).

(In parole povere: i laterali «tagliano» il gruppo in fette tutte della stessa dimensione di H, senza sovrapposizioni.)

## Esempi

**H = Nℤ in ℤ** (dal libro, p. 115). Il gruppo è abeliano, quindi laterali destri e sinistri coincidono. Il laterale di r è r + Nℤ = { r + Nk : k ∈ ℤ }, cioè la classe di resto [r]_{N}. I laterali di 3ℤ in ℤ sono tre: 3ℤ, 1 + 3ℤ, 2 + 3ℤ. Per esempio 8ℤ + 3 = 8ℤ + 11 = 8ℤ − 5 = 8ℤ + 19: si può sempre scegliere il rappresentante tra 0 e N − 1.

**H = {id, (1 2)} in S_{3}** (dal libro, p. 115). Composizione da destra a sinistra. Elementi di S_{3}: id, (1 2), (1 3), (2 3), (1 2 3), (1 3 2).

- Laterali sinistri gH: {id, (1 2)}, {(2 3), (1 3 2)}, {(1 2 3), (1 3)}.
- Laterali destri Hg: {id, (1 2)}, {(2 3), (1 2 3)}, {(1 3 2), (1 3)}.

I due elenchi **non coincidono**: per σ = (1 2 3), σH = {σ, (1 3)} mentre Hσ = {σ, (2 3)}. In un gruppo non abeliano laterali sinistri e destri possono essere diversi.

Trappola d'esame: ∼_{1} e ∼_{2} hanno lo stesso aspetto ma giocano a destra e a sinistra: x y^{−1} ∈ H non è la stessa condizione di y^{−1} x ∈ H quando G non è commutativo. Se G è abeliano, le due relazioni coincidono.

## Il teorema di Lagrange

(Dal libro, cap. 6, teorema 6.15; non fa parte degli appunti del docente, ma è la conseguenza diretta dei laterali.)

**Teorema (Lagrange).** Sia G un gruppo finito di ordine n e H un sottogruppo di ordine d. Allora d divide n. Più precisamente n = d · t, dove t è il numero dei laterali sinistri di H.

(In parole povere: l'ordine di un sottogruppo divide sempre l'ordine del gruppo.)

Dimostrazione. I laterali sinistri formano una partizione di G e hanno tutti d elementi, quindi |G| = |g_{1}H| + ⋯ + |g_{t}H| = t · d. ∎

Esempi e uso.

- S_{3} ha 6 elementi, quindi i suoi sottogruppi possono avere solo 1, 2, 3 o 6 elementi: non esistono sottogruppi di ordine 4 o 5. (Esistono davvero quelli di ordine 1, 2 ({id, (1 2)}), 3 (il sottogruppo A_{3} = {id, (1 2 3), (1 3 2)}) e 6.)
- ℤ_{12}^{×} = {[1], [5], [7], [11]} (esempio nostro) ha 4 elementi: un suo sottogruppo ha ordine 1, 2 o 4.
- Un sottogruppo di (ℤ_{N}, +) ha ordine che divide N.

Trappola d'esame: Lagrange non si inverte. Se d | n non è detto che esista un sottogruppo con d elementi (e per questo bisogna sempre costruirlo, non solo contare). Un esempio noto, non dimostrato qui: A_{4}, di ordine 12, non ha sottogruppi di ordine 6 anche se 6 divide 12. Serve solo per **escludere**: se d non divide n, un sottogruppo di ordine d non esiste.
