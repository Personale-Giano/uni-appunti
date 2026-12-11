/* Test degli strumenti di Algebra lineare e Geometria. Uso: node test_strumenti_algebra.js
   I valori attesi sono stati calcolati a parte con Python/SymPy 1.14 (det, inv, rank, linsolve, eigenvals,
   is_diagonalizable, GramSchmidt, solve(z**3 - I), distanze e angoli con Matrix.cross/dot/norm). */
'use strict';
var S = require('./strumenti_algebra.js');
var T = S.strumenti, ok = 0, ko = 0;
function verifica(nome, ottenuto, atteso) {
  var a = String(ottenuto), b = String(atteso);
  if (a === b) { ok++; console.log('  ok  ' + nome); } else { ko++; console.log('  NO  ' + nome + ': ottenuto «' + a + '», atteso «' + b + '»'); }
}
function r(nome, x) { if (x && x.errore) { ko++; console.log('  NO  ' + nome + ': errore «' + x.errore + '»'); return null; } return x; }
function M(t) { return t.map(function (riga) { return riga.join(' '); }).join('\n'); }
function fm(A) { return A.map(function (riga) { return riga.map(S.fs).join(' '); }).join(' | '); }
function vv(v) { return v.map(S.fs).join(','); }
function testo(html) { return html.replace(/<sup>/g, '^').replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').replace(/\s+/g, ' '); }

console.log('Determinanti');
var x = r('det 3×3', T.determinante(M([[2, 1, 3], [0, -1, 4], [1, 2, 0]])));
if (x) { verifica('det 3×3 = −9 (Sarrus)', S.fs(x.det), '−9'); verifica('det 3×3: controllo Laplace ✓', /Laplace[^<]*✓/.test(x.html), true); }
x = r('det 4×4', T.determinante(M([[1, 2, 0, 1], [3, 1, 2, 0], [0, 1, 1, 2], [2, 0, 3, 4]])));
if (x) verifica('det 4×4 = −21 (Gauss)', S.fs(x.det), '−21');
x = r('det 4×4 nullo', T.determinante(M([[1, 2, 0, 1], [3, 1, 2, 0], [0, 1, 1, 2], [2, 0, 3, 1]])));
if (x) verifica('det 4×4 = 0', S.fs(x.det), '0');
x = r('det con frazioni', T.determinante('1/2 1\n3 4'));
if (x) verifica('det [[1/2,1],[3,4]] = −1', S.fs(x.det), '−1');

console.log('Inversa e prodotto');
x = r('inversa', T.inversa(M([[2, 1, 1], [1, 3, 2], [1, 0, 0]])));
if (x) { verifica('inversa 3×3', fm(x.inversa), '0 0 1 | −2 1 3 | 3 −1 −5'); verifica('controllo A·A⁻¹ = I ✓', /A·A<sup>−1<\/sup> = I ✓/.test(x.html), true); }
x = r('non invertibile', T.inversa('1 2\n2 4')); if (x) verifica('[[1,2],[2,4]] non invertibile', x.inversa, null);
x = r('prodotto', T.prodotto('1 2\n3 4', '0 1\n1 0')); if (x) verifica('prodotto 2×2', fm(x.C), '2 1 | 4 3');
verifica('prodotto con dimensioni sbagliate → errore', !!T.prodotto('1 2 3', '1 2').errore, true);

console.log('Rango, sistemi, nucleo, span');
verifica('rango con k = 1/2 sostituito: 2', S.rango(S.leggiMatrice('1 2 1/2\n2 4 1\n1/2 2 1')), 2);
verifica('rango con k = 1 sostituito: 2', S.rango(S.leggiMatrice('1 2 1\n2 4 1\n1 2 1')), 2);
verifica('rango con k = 0 sostituito: 3', S.rango(S.leggiMatrice('1 2 0\n2 4 1\n0 2 1')), 3);
x = r('gauss', T.gauss('1 2 1/2\n2 4 1\n1/2 2 1')); if (x) verifica('strumento Gauss: rk = 2 con pivot nelle colonne 1, 2', x.rango + ' ' + x.pivot.join(','), '2 0,1');
x = r('sistema ∞¹', T.sistema(M([[1, 1, 1, 3], [1, 2, 3, 6], [2, 3, 4, 9]])));
if (x) { verifica('sistema con ∞¹ soluzioni', x.soluzioni, 1); verifica('soluzione particolare (0, 3, 0)', vv(x.p0), '0,3,0'); verifica('direzione (1, −2, 1)', vv(x.dir[0]), '1,−2,1'); }
x = r('sistema impossibile', T.sistema('1 1 1\n1 1 2')); if (x) verifica('sistema impossibile', x.compatibile, false);
x = r('sistema unico', T.sistema('2 1 5\n1 -1 1')); if (x) verifica('sistema con una sola soluzione (2, 1)', x.soluzioni + ' ' + vv(x.p0), '0 2,1');
x = r('nucleo', T.nucleoImmagine(M([[1, 2, 3], [2, 4, 6], [1, 0, 1]])));
if (x) { verifica('Ker = Span(−1, −1, 1)', x.ker.map(vv).join(' ; '), '−1,−1,1'); verifica('Im: colonne 1 e 2', x.im.map(vv).join(' ; '), '1,2,1 ; 2,4,0'); }
x = r('span', T.span('1 2 3\n2 1 0\n3 3 3'));
if (x) { verifica('vettori dipendenti, rk 2', x.indipendenti + ' ' + x.rango, 'false 2'); verifica('relazione −v1 − v2 + v3 = 0', vv(x.relazione), '−1,−1,1'); }
x = r('span indip', T.span('1 0 0\n1 1 0\n1 1 1')); if (x) verifica('vettori indipendenti', x.indipendenti, true);

console.log('Autovalori e diagonalizzazione');
function autov(A) { return A.autovalori.map(function (s) { return S.fs(s.r) + '(' + s.ma + ',' + s.mg + ')'; }).join(' '); }
x = r('diag ripetuto', T.autovalori(M([[4, -1, -1], [-1, 4, -1], [-1, -1, 4]])));
if (x) { verifica('3×3 con autovalore doppio 5: diagonalizzabile', x.diagonalizzabile, true); verifica('autovalori 2 (1,1) e 5 (2,2)', autov(x), '2(1,1) 5(2,2)'); verifica('controllo P⁻¹AP = D ✓', /P<sup>−1<\/sup>AP = D ✓/.test(x.html), true); }
x = r('diag E4', T.autovalori(M([[3, 1, 1], [1, 3, 1], [1, 1, 3]])));
if (x) verifica('[[3,1,1],[1,3,1],[1,1,3]] diagonalizzabile (2 doppio, 5)', x.diagonalizzabile + ' ' + autov(x), 'true 2(2,2) 5(1,1)');
x = r('non diag', T.autovalori(M([[2, 1, 1], [1, 2, 1], [0, 0, 3]])));
if (x) { verifica('non diagonalizzabile: 3 doppio con m_g = 1', x.diagonalizzabile + ' ' + autov(x), 'false 1(1,1) 3(2,1)'); verifica('polinomio −λ³ + 7λ² − 15λ + 9', /p\(λ\) = −λ³ \+ 7λ² − 15λ \+ 9/.test(testo(x.html)), true); }
x = r('non diag E', T.autovalori(M([[3, -1, 1], [0, 2, 1], [0, 0, 2]]))); if (x) verifica('[[3,−1,1],[0,2,1],[0,0,2]] non diagonalizzabile', x.diagonalizzabile, false);
x = r('irrazionali', T.autovalori('1 2\n3 4'));
if (x) { verifica('[[1,2],[3,4]]: radici irrazionali, diagonalizzabile', x.diagonalizzabile, true); verifica('Δ = 33 e λ = 5/2 ± √33/2', /Δ = b² − 4ac = 33/.test(testo(x.html)) && /5\/2 ± √33\/2/.test(testo(x.html)), true); }
x = r('complessi', T.autovalori('0 -1\n1 0')); if (x) verifica('rotazione: non diagonalizzabile su ℝ', x.diagonalizzabile, false);
x = r('3×3 con complesse', T.autovalori(M([[1, 1, 0], [0, 1, 1], [1, 0, 1]]))); if (x) verifica('(λ−2)(λ²−λ+1): non diagonalizzabile su ℝ', x.diagonalizzabile, false);

console.log('Gram-Schmidt');
x = r('GS', T.gramSchmidt('1 1 0\n1 0 1\n0 1 1'));
if (x) { verifica('u1, u2, u3', x.ortogonali.map(vv).join(' ; '), '1,1,0 ; 1/2,−1/2,1 ; −2/3,2/3,2/3'); verifica('norme √2, √(3/2) = √6/2, √(4/3) = 2√3/3', /√6\/2/.test(x.html) && /2√3\/3/.test(x.html), true); }

console.log('Numeri complessi');
x = r('radici di i', T.complessi('radici', { z: 'i', n: '3' }));
if (x) verifica('radici cubiche di i', x.radici.join(' ; '), '√3/2 + i/2 ; −√3/2 + i/2 ; −i');
x = r('radici di 8', T.complessi('radici', { z: '8', n: '3' })); if (x) verifica('radici cubiche di 8', x.radici.join(' ; '), '2 ; −1 + i√3 ; −1 − i√3');
x = r('radici di −8', T.complessi('radici', { z: '-8', n: '3' })); if (x) verifica('radici cubiche di −8', x.radici.join(' ; '), '1 + i√3 ; −2 ; 1 − i√3');
x = r('potenza', T.complessi('potenza', { z: '1 + i', n: '8' })); if (x) verifica('(1 + i)⁸ = 16', x.esatto, '16');
x = r('potenza 5', T.complessi('potenza', { z: '1+i', n: '5' })); if (x) verifica('(1 + i)⁵ = −4 − 4i', x.esatto, '−4 − 4i');
x = r('quoziente', T.complessi('quoziente', { z: '3 + 2i', w: '1 - i' })); if (x) verifica('(3 + 2i)/(1 − i) = 1/2 + 5/2 i', S.fs(x.re) + ' ' + S.fs(x.im), '1/2 5/2');
x = r('polare', T.complessi('polare', { z: '-1 + i' })); if (x) verifica('arg(−1 + i) = 3π/4', S.fs(x.arg), '3/4');
x = r('modulo', T.complessi('modulo', { z: '√3/2 + 1/2 i' })); if (x) verifica('|√3/2 + i/2| = 1', S.ss(x.modulo), '1');

console.log('Geometria in ℝ³');
x = r('sghembe', T.geometria('distrr', { P: '1, 0, 0', d: '1, 1, 0', P2: '0, 0, 2', d2: '1, -1, 1' }));
if (x) verifica('distanza fra rette sghembe = 5√6/6', x.posizione + ' ' + S.ss(x.distanza), 'sghembe 5√6/6');
x = r('angolo piani', T.geometria('angpp', { pi: 'x + y = 1', pi2: 'x + z = 0' }));
if (x) verifica('angolo fra i piani = π/3 (cos = 1/2)', S.fs(x.cos2) + ' ' + /θ = π\/3/.test(testo(x.html)), '1/4 true');
x = r('punto-piano', T.geometria('distpp', { P: '1, 2, 3', pi: '2x - y + 2z - 3 = 0' })); if (x) verifica('d(P, π) = 1', S.ss(x.distanza), '1');
x = r('incidenti', T.geometria('rette', { P: '1, 0, 0', d: '1, 1, 0', P2: '0, 1, 2', d2: '0, 1, 1' })); if (x) verifica('rette incidenti', x.posizione, 'incidenti');
x = r('parallele', T.geometria('rette', { P: '0, 0, 0', d: '1, 2, 3', P2: '1, 0, 0', d2: '2, 4, 6' })); if (x) verifica('rette parallele', x.posizione, 'parallele');
x = r('retta piano', T.geometria('rettapiano', { P: '0, 0, 0', d: '1, 1, 1', pi: 'x + y + z = 3' })); if (x) verifica('retta–piano: incidente in (1, 1, 1)', x.posizione + ' ' + vv(x.punto), 'incidente 1,1,1');
x = r('piano 3 punti', T.geometria('piano3p', { P: '1, 0, 0', Q: '0, 1, 0', R: '0, 0, 1' })); if (x) verifica('piano per 3 punti: x + y + z − 1 = 0', vv(x.piano), '1,1,1,−1');
x = r('vettoriale', T.geometria('vett', { u: '1, 0, 0', v: '0, 1, 0' })); if (x) verifica('e1 × e2 = e3', vv(x.prodotto), '0,0,1');
verifica('tre punti allineati → errore', !!T.geometria('piano3p', { P: '0,0,0', Q: '1,1,1', R: '2,2,2' }).errore, true);
x = r('retta 2 punti', T.geometria('retta2p', { P: '1, 2, 3', Q: '2, 2, 5' })); if (x) verifica('retta per due punti: controllo ✓', /Controllo[^<]*✓/.test(x.html), true);

console.log('Errori gentili');
verifica('cella non numerica', /Non capisco «a»/.test(T.determinante('1 a\n2 3').errore), true);
verifica('matrice non quadrata', /quadrata/.test(T.determinante('1 2 3\n4 5 6').errore), true);
verifica('righe di lunghezza diversa', /stesso numero/.test(T.gauss('1 2\n3').errore), true);

console.log('\n' + ok + ' superati, ' + ko + ' falliti');
process.exit(ko ? 1 : 0);
