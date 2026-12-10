<!-- fonte: Lab09 extra - Algoritmo di Euclide esteso.pdf -->
=== PAGINA 1 ===
Algoritmo di Euclide
L'algoritmo di Euclide è un metodo per trovare il massimo 
comun divisore (MCD*) di due numeri interi a e b. 
Si basa sulla relazione ricorsiva di equivalenza:
MCD(a, b) = MCD(b, a mod b)
La base della relazione ricorsiva è:
MCD(a, 0) = a
Terminazione: la relazione ricorsiva di equivalenza riduce, 
ad ogni passo, la grandezza dei due numeri (a, b), ﬁno a 
raggiungere il caso base (a, 0).
1
*GCD in inglese (greatest common divisor).

=== PAGINA 2 ===
Algoritmo di Euclide
int mcd_euclideR(int a, int b) {
// Caso base: b==0
if (b == 0) {
return a;
}
// Passo induttivo:
return mcd_euclideR(b, a % b);
}
2
Base della relazione ricorsiva:
MCD(a, 0) = a
Relazione ricorsiva di equivalenza:
MCD(a, b) = MCD(b, a mod b)

=== PAGINA 3 ===
Algoritmo di Euclide esteso
L'algoritmo di Euclide esteso è un metodo per trovare il 
massimo comun divisore (MCD) di due numeri interi a e b, 
assieme ad una coppia di coefﬁcienti (x, y) tali che a·x + b·y 
= MCD(a, b)
Base della relazione ricorsiva:
• MCD(a, 0) = a 
• a·x + 0·y = MCD(a, 0)    
⇒    (x = 1,  y = 0)
3

=== PAGINA 4 ===
Algoritmo di Euclide esteso
Relazione ricorsiva di equivalenza:
Sia r = a mod b = a – ⌊a/b⌋· b
L’obiettivo è determinare una soluzione (x, y) per:
• a·x + b·y = MCD(a, b) = MCD(b, r)
4
Tramite ricorsione possiamo determinare la coppia (x′, y′):
• b·x′ + r·y′ = MCD(b, r)
Sapendo che r = a – ⌊a/b⌋· b possiamo riscrivere:
• b·x′ + r·y′  =  
b·x′ + (a – ⌊a/b⌋· b)· y′ = 
a·y′ + b·(x′ – ⌊a/b⌋· y′)
  ⇒  (x = y′,  y = x′ – ⌊a/b⌋· y′)

=== PAGINA 5 ===
Algoritmo di Euclide esteso
int mcd_euclideExtR(int a, int b, int* pX, int* pY) {
// Caso base: b==0
if (b == 0) {
*pX = 1;
*pY = 0;
return a;
}
// Passo induttivo:
int x1, y1;
int mcd = mcd_euclideExtR(b, a % b, &x1, &y1);
*pX = y1;
*pY = x1 - (a / b) * y1;
return mcd;
}
5

=== PAGINA 6 ===
Problema 1
Soluzione singola con x+y = c
6

=== PAGINA 7 ===
Definizione del problema
Dati a, b, d ∊ ℤ, e c ∊ ℕ. 
Determinare x, y ∊ ℤ tali che:
A. a·x + b·y = d
B. x + y = c
7
Siano g e (xbase, ybase) rispettivamente l’MCD di (a, b) e la 
coppia di soluzioni ottenuti con l’algoritmo di Euclide esteso.
• Se g divide d, allora il problema ammette soluzioni 
intere per il vincolo [A.], e possiamo procedere a 
determinare la singola soluzione che soddisfa tutti i 
vincoli.
• Viceversa, se g divide d, allora il problema non ammette 
soluzioni intere.

=== PAGINA 8 ===
Definizione del problema
La coppia (xbase, ybase) ottenuta con l’algoritmo di Euclide 
esteso soddisfa l’identità di Bézout:
a·xbase + b·ybase = MCD(a, b) = g
quindi se poniamo:
x0 = (d · xbase) / g
y0 = (d · ybase) / g
otteniamo:
a·x0 + b·y0 = d
Possiamo inoltre determinare la famiglia di soluzioni 
parametriche del problema. Deﬁniamo:
 𝛿x = b / g
𝛿y = a / g
La famiglia di soluzioni è quindi:
x = x0 + k·𝛿x
y = y0 – k·𝛿y
con k ∊ ℤ
8

=== PAGINA 9 ===
Spazio delle soluzioni
9
(x0, y0)
+𝛿x
-𝛿y
(x0 + 2·𝛿x, y0 – 2·𝛿y)
+𝛿x
-𝛿y
+𝛿x
-𝛿y
+𝛿x
-𝛿y
+𝛿x
-𝛿y
+𝛿x
-𝛿y
(x0 + 3·𝛿x, y0 – 3·𝛿y)
(x0 + 𝛿x, y0 – 𝛿y)
(x0 – 𝛿x, y0 + 𝛿y)
(x0 – 2·𝛿x, y0 + 2·𝛿y)
●
(x0 + k·𝛿x,  y0 – k·𝛿y),  k ∊ ℤ
da origine a tutte le soluzioni 
intere di a·x + b·y = d

=== PAGINA 10 ===
Soluzione del problema
Avendo quindi la famiglia di soluzioni:
x = x0 + k·𝛿x
y = y0 – k·𝛿y
con k ∊ ℤ
possiamo vincolare k per soddisfare il vincolo [B.] ed 
ottenere la soluzione cercata.
Risolviamo per k:
x = x0 + k·𝛿x 
y = y0 – k·𝛿y 
x + y = c 
[vincolo [B.] da soddisfare]
⇒(x0 + k·𝛿x) + (y0 – k·𝛿y) = c
k·(𝛿x – 𝛿y) = c – x0 – y0 
⇒
10
k =
c – x0 – y0
𝛿x – 𝛿y
Se (𝛿x – 𝛿y) divide (c – x0 – y0), allora k ∊ ℤ e quindi il 
problema ammette soluzione intera. Viceversa, k ∊ ℚ e 
quindi il problema ammette solo una soluzione razionale.

=== PAGINA 11 ===
Soluzione del problema
11
La soluzione si ottiene quindi trovando la coppia (x, y) 
usando il valore di k ∊ ℤ ottenuto.
La coppia (x, y) é unica, quindi se sussistono altri vincoli (es: 
x e y non negativi) allora il problema non ammette 
soluzione.
