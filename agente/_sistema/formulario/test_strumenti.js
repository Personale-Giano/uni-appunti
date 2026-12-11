/* Test degli strumenti di calcolo del Formulario. Uso: node test_strumenti.js */
'use strict';
var S = require('./strumenti.js');
var T = S.strumenti, ok = 0, ko = 0;

function verifica(nome, ottenuto, atteso) {
  var a = String(ottenuto), b = String(atteso);
  if (a === b) { ok++; console.log('  ok  ' + nome); }
  else { ko++; console.log('  NO  ' + nome + ': ottenuto ' + a + ', atteso ' + b); }
}
function senzaErrore(nome, r) {
  if (r && r.errore) { ko++; console.log('  NO  ' + nome + ': errore «' + r.errore + '»'); return false; }
  return true;
}
var B = BigInt;

console.log('Casi del brief');
var e = S.egcd(1156, 75);
verifica('MCD(1156, 75) = 1', e.d, 1);
verifica('Bézout 1156, 75: x = −29', e.x, -29);
verifica('Bézout 1156, 75: y = 447', e.y, 447);
verifica('MCD(26125, 17043) = 19', S.egcd(26125, 17043).d, 19);
verifica('inverso di 35 mod 97 = 61', S.inverso(35, 97), 61);
verifica('12x ≡ 16 (mod 500)', S.congruenza(12, 16, 500).soluzioni.join(','), '43,168,293,418');
verifica('7^344 mod 18 = 13', S.potenzaMod(7, 344, 18), 13);
verifica('3^3199 mod 125 = 42', S.potenzaMod(3, 3199, 125), 42);
verifica('φ(90) = 24', S.phi(90), 24);
var L = S.leggiPermutazione('(1 2 4)(2 7)(4 5)', '7'), I = S.infoPermutazione(L.p);
verifica('σ = (1 2 4)(2 7)(4 5) in S₇', I.testo, '(1 2 7 4 5)');
verifica('periodo di σ = 5', I.periodo, 5);
verifica('σ pari', I.pari, true);
verifica('S₈ di tipo (3,2,2) = 1680', S.contaTipo(8, [3, 2, 2]).valore, 1680);
verifica('C^r_{5,7} = 330', T.combinatoria('combinazioni-r', '5', '7').valore, 330);
verifica('anagrammi di MATEMATICA = 151200', T.combinatoria('anagrammi', 'MATEMATICA').valore, 151200);
verifica('718 in base 6 = 3154', T.basi('718', '10', '6').risultato, '3154');

console.log('Strumenti completi (con i passaggi)');
var r = T.mcd('1156', '75');
if (senzaErrore('mcd', r)) { verifica('strumento MCD: x, y', r.x + ',' + r.y, '-29,447'); verifica('strumento MCD: controllo nei passaggi', /check(?! ko)/.test(r.html), true); }
r = T.mcd('75', '1156');
if (senzaErrore('mcd scambiato', r)) verifica('MCD con a < b: 447·75 − 29·1156', r.x + ',' + r.y, '447,-29');
r = T.mcd('-1156', '75');
if (senzaErrore('mcd negativo', r)) verifica('MCD con a negativo: a·x + b·y = d', B(-1156) * r.x + B(75) * r.y, 1);
r = T.mcd('26125', '17043');
if (senzaErrore('mcd 26125', r)) verifica('Bézout 26125, 17043 torna', B(26125) * r.x + B(17043) * r.y, 19);
r = T.mcd('12', '4'); if (senzaErrore('mcd 12,4', r)) verifica('MCD(12, 4) = 4 = 0·12 + 1·4', r.d + ':' + r.x + ',' + r.y, '4:0,1');
r = T.mcd('7', '0'); if (senzaErrore('mcd 7,0', r)) verifica('MCD(7, 0) = 7', r.d, 7);
verifica('MCD(0, 0) dà errore', !!T.mcd('0', '0').errore, true);
verifica('input non numerico dà errore', !!T.mcd('abc', '3').errore, true);
r = T.diofantea('1156', '75', '3'); if (senzaErrore('diofantea', r)) verifica('diofantea 1156x + 75y = 3', B(1156) * r.x0 + B(75) * r.y0, 3);
verifica('diofantea 6x + 4y = 3 senza soluzioni', T.diofantea('6', '4', '3').risolubile, false);
r = T.inverso('35', '97'); if (senzaErrore('inverso', r)) verifica('strumento inverso 35 mod 97', r.inverso, 61);
verifica('6 non invertibile mod 9', T.inverso('6', '9').inverso, null);
r = T.congruenza('12', '16', '500'); if (senzaErrore('congruenza', r)) verifica('strumento congruenza', r.soluzioni.join(','), '43,168,293,418');
verifica('4x ≡ 3 (mod 6) senza soluzioni', T.congruenza('4', '3', '6').soluzioni.length, 0);
r = T.sistema('x ≡ 2 (mod 3)\nx ≡ 3 (mod 5)\nx ≡ 2 (mod 7)'); if (senzaErrore('sistema', r)) verifica('TCR: 23 mod 105', r.soluzione + ' mod ' + r.modulo, '23 mod 105');
r = T.sistema('3x ≡ 2 (mod 5)\nx ≡ 1 (mod 4)'); if (senzaErrore('sistema con coefficiente', r)) verifica('3x≡2 (5), x≡1 (4) → 9 mod 20', r.soluzione + ' mod ' + r.modulo, '9 mod 20');
r = T.sistema('x ≡ 1 (mod 4)\nx ≡ 3 (mod 6)'); if (senzaErrore('sistema non coprimi', r)) verifica('moduli non coprimi compatibili: 9 mod 12', r.soluzione + ' mod ' + r.modulo, '9 mod 12');
verifica('moduli non coprimi incompatibili', T.sistema('x ≡ 1 (mod 4)\nx ≡ 2 (mod 6)').soluzione, null);
r = T.sistema('2, 3\n3, 5'); if (senzaErrore('sistema forma breve', r)) verifica('forma «a, n»: 8 mod 15', r.soluzione + ' mod ' + r.modulo, '8 mod 15');
r = T.phi('90'); if (senzaErrore('phi', r)) verifica('strumento φ(90)', r.phi, 24);
verifica('φ(97) = 96', S.phi(97), 96);
verifica('φ(1000) = 400', S.phi(1000), 400);
r = T.potenza('7', '344', '18'); if (senzaErrore('potenza', r)) verifica('strumento 7^344 mod 18', r.valore, 13);
r = T.potenza('3', '3199', '125'); if (senzaErrore('potenza 2', r)) verifica('strumento 3^3199 mod 125', r.valore, 42);
r = T.potenza('6', '100', '9'); if (senzaErrore('potenza MCD≠1', r)) { verifica('6^100 mod 9 (MCD ≠ 1)', r.valore, 0); verifica('avviso Eulero non applicabile', /Eulero non si può usare/.test(r.html), true); }
verifica('periodo di 2 in Z_7^× = 3', S.periodo(2, 7), 3);
verifica('periodo di 3 in Z_7^× = 6', S.periodo(3, 7), 6);
r = T.periodo('2', '7'); if (senzaErrore('periodo', r)) verifica('strumento periodo', r.periodo, 3);
verifica('periodo con MCD ≠ 1', T.periodo('2', '8').periodo, null);
r = T.permutazione('(1 2 4)(2 7)(4 5)', '7', '3'); if (senzaErrore('permutazione', r)) { verifica('strumento permutazione', r.cicli + ' ' + r.periodo + ' ' + (r.pari ? 'pari' : 'dispari'), '(1 2 7 4 5) 5 pari'); }
var P = S.leggiPermutazione('(1 2 3)', '3').p;
verifica('(1 2 3)^2 = (1 3 2)', S.scriviCicli(S.cicliDisgiunti(S.potenzaPerm(P, 2))), '(1 3 2)');
verifica('(1 2)(2 3) = (1 2 3) da destra a sinistra', S.infoPermutazione(S.leggiPermutazione('(1 2)(2 3)').p).testo, '(1 2 3)');
verifica('riga delle immagini 2 3 1 = (1 2 3)', S.infoPermutazione(S.leggiPermutazione('2 3 1').p).testo, '(1 2 3)');
verifica('(1 2)(3 4 5) dispari, periodo 6', (function () { var x = S.infoPermutazione(S.leggiPermutazione('(1 2)(3 4 5)').p); return x.periodo + ' ' + x.pari; })(), '6 false');
r = T.contaTipo('8', '3, 2, 2'); if (senzaErrore('conta tipo', r)) verifica('strumento S₈ tipo (3,2,2)', r.valore, 1680);
verifica('4-cicli in S₆ = 90', S.contaTipo(6, [4]).valore, 90);
verifica('C(90, 6) = 622614630', S.binom(90, 6), 622614630);
verifica('D_{5,3} = 60', T.combinatoria('disposizioni', '5', '3').valore, 60);
verifica('D^r_{2,10} = 1024', T.combinatoria('disposizioni-r', '2', '10').valore, 1024);
verifica('10! = 3628800', T.combinatoria('fattoriale', '10').valore, 3628800);
verifica('11110 base 2 → base 10 = 30', T.basi('11110', '2', '10').risultato, '30');
verifica('FF base 16 → base 2', T.basi('FF', '16', '2').risultato, '11111111');
verifica('cifra non valida in base 2', !!T.basi('102', '2', '10').errore, true);

verifica('controllo dell’inverso scritto bene', /35·61 = 2135 = 22·97 \+ 1 ≡ 1 \(mod 97\) ✓/.test(T.inverso('35', '97').html), true);
verifica('controllo della congruenza scritto bene', /12·43 = 516 = 1·500 \+ 16 ≡ 16 \(mod 500\) ✓/.test(T.congruenza('12', '16', '500').html), true);
verifica('nessun «≡ =» nei controlli', ['inverso', 'congruenza'].some(function (k) { return /≡ =/.test(k === 'inverso' ? T.inverso('17', '60').html : T.congruenza('7', '3', '15').html); }), false);

console.log('\n' + ok + ' superati, ' + ko + ' falliti');
process.exit(ko ? 1 : 0);
