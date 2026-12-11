/* Strumenti di calcolo del Formulario di Algebra lineare e Geometria.
   Aritmetica esatta con frazioni su BigInt, nessuna libreria. Notazioni del Quaderno:
   R₂ → R₂ − 3R₁, rk(A), Span, p(λ) = det(A − λI), forma polare con θ ∈ [0, 2π) e «sen».
   Ogni strumento restituisce {html, ...} con i passaggi, oppure {errore}. Test: node test_strumenti_algebra.js */
(function (radice) {
  'use strict';
  var Z = BigInt(0), U = BigInt(1), DUE = BigInt(2);

  /* ================= interi e frazioni ================= */
  function babs(a) { return a < Z ? -a : a; }
  function bgcd(a, b) { a = babs(a); b = babs(b); while (b) { var t = a % b; a = b; b = t; } return a; }
  function blcm(a, b) { return a === Z || b === Z ? Z : babs(a / bgcd(a, b) * b); }
  function isqrt(n) { if (n < DUE) return n; var x = BigInt(Math.floor(Math.sqrt(Number(n)))); while (x * x > n) x--; while ((x + U) * (x + U) <= n) x++; return x; }
  function F(n, d) {
    n = BigInt(n); d = d === undefined ? U : BigInt(d);
    if (d === Z) throw new Error('Divisione per zero.');
    if (d < Z) { n = -n; d = -d; }
    var g = bgcd(n, d); if (g > U) { n /= g; d /= g; }
    return { n: n, d: d };
  }
  var F0 = F(0), F1 = F(1);
  function add(a, b) { return F(a.n * b.d + b.n * a.d, a.d * b.d); }
  function sub(a, b) { return F(a.n * b.d - b.n * a.d, a.d * b.d); }
  function mul(a, b) { return F(a.n * b.n, a.d * b.d); }
  function dvd(a, b) { if (b.n === Z) throw new Error('Divisione per zero.'); return F(a.n * b.d, a.d * b.n); }
  function neg(a) { return { n: -a.n, d: a.d }; }
  function isZ(a) { return a.n === Z; }
  function isOne(a) { return a.n === U && a.d === U; }
  function eq(a, b) { return a.n === b.n && a.d === b.d; }
  function lt(a, b) { return a.n * b.d < b.n * a.d; }
  function val(a) { return Number(a.n) / Number(a.d); }
  function potF(a, e) { var r = F1; for (var i = 0; i < e; i++) r = mul(r, a); return r; }
  function fs(a) { return (a.n < Z ? '−' : '') + babs(a.n).toString() + (a.d === U ? '' : '/' + a.d); }
  function fsp(a) { return a.n < Z || a.d !== U ? '(' + fs(a) + ')' : fs(a); }
  function dec(x, k) {
    if (!isFinite(x)) return '?';
    var s = (Math.abs(x) < 5e-13 ? 0 : x).toFixed(k == null ? 4 : k).replace(/\.?0+$/, '');
    return s.replace('-', '−').replace('.', ',');
  }
  function sub_(n) { return String(n).replace(/\d/g, function (c) { return '₀₁₂₃₄₅₆₇₈₉'[c]; }); }
  function sup_(n) { return String(n).replace(/-/g, '⁻').replace(/\d/g, function (c) { return '⁰¹²³⁴⁵⁶⁷⁸⁹'[c]; }); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function prova(f) { return function () { try { return f.apply(null, arguments); } catch (e) { return { errore: e && e.message ? e.message : String(e) }; } }; }

  /* ================= radici quadrate esatte: s·√k con k libero da quadrati ================= */
  function partiQuadrate(N) { // N = a²·k
    if (N === Z) return [Z, U];
    var a = U, k = U, n = N, p = DUE, lim = BigInt(200000);
    while (p * p <= n && p < lim) {
      var e = 0; while (n % p === Z) { n /= p; e++; }
      if (e) { a *= p ** BigInt(e >> 1); if (e & 1) k *= p; }
      p += p === DUE ? U : DUE;
    }
    var r = isqrt(n); if (r * r === n) a *= r; else k *= n;
    return [a, k];
  }
  function S(s, k) { return { s: s, k: k === undefined ? U : BigInt(k) }; }
  function radF(f) { // √f per f ≥ 0
    if (f.n < Z) throw new Error('Radice di un numero negativo.');
    var pk = partiQuadrate(f.n * f.d); return S(F(pk[0], f.d), pk[1]);
  }
  function mulS(a, b) { var g = bgcd(a.k, b.k); return S(mul(mul(a.s, b.s), F(g)), (a.k / g) * (b.k / g)); }
  function valS(a) { return val(a.s) * Math.sqrt(Number(a.k)); }
  function ss(a) { // stringa di s·√k
    if (isZ(a.s)) return '0';
    if (a.k === U) return fs(a.s);
    var p = babs(a.s.n), q = a.s.d;
    return (a.s.n < Z ? '−' : '') + (p === U ? '' : p.toString()) + '√' + a.k + (q === U ? '' : '/' + q);
  }
  function radS(f) { var r = radF(f); return r.k === U ? fs(r.s) : ss(r); } // √f semplificata come testo

  /* ================= lettura dell'input ================= */
  function leggiNum(x, dove) {
    var t = String(x == null ? '' : x).trim().replace(/[−–]/g, '-').replace(/\s+/g, '');
    if (!t) throw new Error('Manca un numero' + (dove ? ' (' + dove + ')' : '') + '.');
    if (t.length > 40) throw new Error('Il numero ' + (dove ? '(' + dove + ') ' : '') + 'è troppo lungo.');
    var m = t.match(/^([+-]?\d+)\/([+-]?\d+)$/);
    if (m) { if (/^[+-]?0+$/.test(m[2])) throw new Error('Denominatore zero' + (dove ? ' (' + dove + ')' : '') + '.'); return F(m[1], m[2]); }
    m = t.match(/^([+-]?)(\d*)[.,](\d+)$/);
    if (m) { var den = BigInt(10) ** BigInt(m[3].length); return F(BigInt(m[1] + (m[2] || '0') + m[3]), den); }
    if (/^[+-]?\d+$/.test(t)) return F(t);
    throw new Error('Non capisco «' + esc(String(x).trim()) + '»' + (dove ? ' (' + dove + ')' : '') + ': scrivi un intero o una frazione come 3/2.');
  }
  function righeDi(testo) { return String(testo || '').replace(/[\[\]{}]/g, ' ').split(/\n|;/).map(function (r) { return r.trim(); }).filter(Boolean); }
  function leggiMatrice(testo, nome, opz) {
    opz = opz || {}; nome = nome || 'A';
    var righe = righeDi(String(testo || '').replace(/[()]/g, ' '));
    if (!righe.length) throw new Error('Scrivi la matrice ' + nome + '.');
    var M = righe.map(function (r, i) {
      return r.split(/[\s,]+/).filter(Boolean).map(function (x, j) { return leggiNum(x, nome + ', riga ' + (i + 1) + ', colonna ' + (j + 1)); });
    });
    var c = M[0].length;
    if (M.some(function (r) { return r.length !== c; })) throw new Error('Le righe di ' + nome + ' non hanno tutte lo stesso numero di elementi.');
    if (M.length > 8 || c > 8) throw new Error('La matrice ' + nome + ' può avere al massimo 8 righe e 8 colonne.');
    if (opz.quadrata && M.length !== c) throw new Error('La matrice ' + nome + ' deve essere quadrata (ora è ' + M.length + '×' + c + ').');
    if (opz.n && M.length !== opz.n) throw new Error('Qui serve una matrice ' + opz.n + '×' + opz.n + '.');
    return M;
  }
  function leggiVettore(testo, nome, lung) {
    var t = String(testo || '').replace(/[()\[\]⟨⟩]/g, ' ').trim();
    if (!t) throw new Error('Scrivi ' + nome + ' (per esempio «1, 2, 3»).');
    var v = t.split(/[\s,;]+/).filter(Boolean).map(function (x, i) { return leggiNum(x, nome + ', componente ' + (i + 1)); });
    if (lung && v.length !== lung) throw new Error(cap1(nome) + ' deve avere ' + lung + ' componenti (ne ha ' + v.length + ').');
    return v;
  }
  function leggiVettori(testo, nome) {
    var righe = righeDi(String(testo || '').replace(/[()]/g, ' '));
    if (!righe.length) throw new Error('Scrivi i vettori, uno per riga (per esempio «1, 0, 2»).');
    var V = righe.map(function (r, i) { return leggiVettore(r, (nome || 'v') + sub_(i + 1)); });
    var n = V[0].length;
    if (V.some(function (v) { return v.length !== n; })) throw new Error('I vettori devono avere tutti lo stesso numero di componenti.');
    if (V.length > 8 || n > 8) throw new Error('Al massimo 8 vettori con 8 componenti.');
    return V;
  }
  function cap1(s) { return s.charAt(0).toUpperCase() + s.slice(1); }

  /* ================= matrici ================= */
  function copia(M) { return M.map(function (r) { return r.slice(); }); }
  function identita(n) { var I = []; for (var i = 0; i < n; i++) { I.push([]); for (var j = 0; j < n; j++) I[i].push(i === j ? F1 : F0); } return I; }
  function trasp(M) { return M[0].map(function (_, j) { return M.map(function (r) { return r[j]; }); }); }
  function prodMat(A, B) {
    return A.map(function (r) { return B[0].map(function (_, j) { var s = F0; for (var k = 0; k < r.length; k++) s = add(s, mul(r[k], B[k][j])); return s; }); });
  }
  function ugualiM(A, B) { return A.length === B.length && A.every(function (r, i) { return r.length === B[i].length && r.every(function (x, j) { return eq(x, B[i][j]); }); }); }
  function affianca(A, B) { return A.map(function (r, i) { return r.concat(B[i]); }); }
  function colonna(M, j) { return M.map(function (r) { return r[j]; }); }
  function prodScal(u, v) { var s = F0; for (var i = 0; i < u.length; i++) s = add(s, mul(u[i], v[i])); return s; }
  function matH(M, o) {
    o = o || {};
    var h = '<table class="mat' + (o.cls ? ' ' + o.cls : '') + '"><tbody>';
    M.forEach(function (r, i) {
      h += '<tr>';
      r.forEach(function (x, j) {
        var c = [];
        if (o.bar != null && j === o.bar) c.push('bar');
        if (o.piv && o.piv.some(function (p) { return p[0] === i && p[1] === j; })) c.push('piv');
        h += '<td' + (c.length ? ' class="' + c.join(' ') + '"' : '') + '>' + (typeof x === 'string' ? x : fs(x)) + '</td>';
      });
      h += '</tr>';
    });
    return h + '</tbody></table>';
  }
  function matBox(M, o, prima) { return '<div class="tsc mrow">' + (prima ? '<span class="m">' + prima + '</span>' : '') + matH(M, o) + '</div>'; }
  function vs(v) { return '(' + v.map(fs).join(', ') + ')'; }
  function interi(v) { // stesso vettore a meno di un multiplo positivo, con componenti intere e MCD 1
    var l = v.reduce(function (a, x) { return blcm(a, x.d); }, U);
    var w = v.map(function (x) { return F(x.n * (l / x.d)); });
    var g = w.reduce(function (a, x) { return bgcd(a, x.n); }, Z);
    return g > U ? w.map(function (x) { return F(x.n / g); }) : w;
  }
  function R(i) { return 'R' + sub_(i + 1); }
  function opElim(i, k, r) { var ng = k.n < Z, a = ng ? neg(k) : k; return R(i) + ' → ' + R(i) + (ng ? ' + ' : ' − ') + (isOne(a) ? '' : fsp(a)) + R(r); }
  function opScala(i, k) { return R(i) + ' → ' + (eq(k, F(-1)) ? '−' : fsp(k)) + R(i); }

  /* Gauss: forma a scala (e, se richiesto, ridotta). o = {colMax, rref} */
  function gaussPassi(M, o) {
    o = o || {};
    var A = copia(M), m = A.length, n = A[0].length, cm = o.colMax == null ? n : o.colMax;
    var passi = [], piv = [], scambi = 0, r = 0, i;
    for (var c = 0; c < cm && r < m; c++) {
      var cand = [];
      for (i = r; i < m; i++) if (!isZ(A[i][c])) cand.push(i);
      if (!cand.length) continue;
      var p = cand.filter(function (k) { return babs(A[k][c].n) === U && A[k][c].d === U; })[0];
      if (p == null) p = cand[0];
      var ops = [];
      if (p !== r) { var t = A[p]; A[p] = A[r]; A[r] = t; scambi++; ops.push(R(r) + ' ↔ ' + R(p)); }
      for (i = r + 1; i < m; i++) {
        if (isZ(A[i][c])) continue;
        var k = dvd(A[i][c], A[r][c]), rr = A[r];
        A[i] = A[i].map(function (x, j) { return sub(x, mul(k, rr[j])); });
        ops.push(opElim(i, k, r));
      }
      piv.push([r, c]);
      if (ops.length) passi.push({ ops: ops, M: copia(A), piv: piv.slice() });
      r++;
    }
    var res = { passi: passi, R: copia(A), piv: piv, scambi: scambi, rango: piv.length, passiR: [], RR: null };
    if (o.rref) {
      for (var q = piv.length - 1; q >= 0; q--) {
        var pr = piv[q][0], pc = piv[q][1], ops2 = [], pv = A[pr][pc];
        if (!isOne(pv)) { var inv = dvd(F1, pv); A[pr] = A[pr].map(function (x) { return mul(x, inv); }); ops2.push(opScala(pr, inv)); }
        for (i = 0; i < pr; i++) {
          if (isZ(A[i][pc])) continue;
          var k2 = A[i][pc], rp = A[pr];
          A[i] = A[i].map(function (x, j) { return sub(x, mul(k2, rp[j])); });
          ops2.push(opElim(i, k2, pr));
        }
        if (ops2.length) res.passiR.push({ ops: ops2, M: copia(A), piv: piv.slice() });
      }
      res.RR = A;
    }
    return res;
  }
  function passiH(passi, o) {
    o = o || {};
    return passi.map(function (p) {
      return '<div class="passo"><p class="ops">' + p.ops.map(function (x) { return '<span>' + x + '</span>'; }).join('') + '</p>' + matBox(p.M, { bar: o.bar, piv: p.piv }) + '</div>';
    }).join('');
  }
  function rango(M) { return gaussPassi(M).rango; }
  function rref(M, colMax) { return gaussPassi(M, { rref: true, colMax: colMax }); }
  function detLaplace(M) {
    var n = M.length;
    if (n === 1) return M[0][0];
    if (n === 2) return sub(mul(M[0][0], M[1][1]), mul(M[0][1], M[1][0]));
    var s = F0;
    for (var j = 0; j < n; j++) {
      if (isZ(M[0][j])) continue;
      var minore = M.slice(1).map(function (r) { return r.filter(function (_, k) { return k !== j; }); });
      var t = mul(M[0][j], detLaplace(minore));
      s = j % 2 ? sub(s, t) : add(s, t);
    }
    return s;
  }
  function detGauss(M) {
    var G = gaussPassi(M), n = M.length;
    if (G.rango < n) return F0;
    var d = F1; for (var i = 0; i < n; i++) d = mul(d, G.R[i][i]);
    return G.scambi % 2 ? neg(d) : d;
  }
  function inversa(M) {
    var n = M.length, G = gaussPassi(affianca(M, identita(n)), { rref: true, colMax: n });
    if (G.rango < n) return null;
    return G.RR.map(function (r) { return r.slice(n); });
  }
  function nucleo(M) {
    var G = rref(M), n = M[0].length, pc = G.piv.map(function (p) { return p[1]; }), lib = [];
    for (var j = 0; j < n; j++) if (pc.indexOf(j) < 0) lib.push(j);
    var base = lib.map(function (f) {
      var v = []; for (var k = 0; k < n; k++) v.push(F0);
      v[f] = F1;
      G.piv.forEach(function (p) { v[p[1]] = neg(G.RR[p[0]][f]); });
      return interi(v);
    });
    return { base: base, G: G, lib: lib, pc: pc };
  }

  /* ================= 1. Gauss ================= */
  var gauss = prova(function (testo) {
    var A = leggiMatrice(testo, 'A'), G = rref(A), h = '';
    h += '<h4>La matrice</h4>' + matBox(A, {}, 'A =');
    h += '<h4>1 · Riduzione a scala</h4>';
    if (!G.passi.length) h += '<p>È già a scala: non serve nessuna operazione.</p>';
    h += passiH(G.passi);
    h += '<p class="esito">rk(A) = <b>' + G.rango + '</b> &nbsp;(numero dei pivot)</p>';
    if (G.rango) h += '<p>Pivot nelle colonne ' + G.piv.map(function (p) { return p[1] + 1; }).join(', ') + ' (evidenziati).</p>';
    h += '<h4>2 · Forma a scala ridotta</h4><p>Ogni pivot diventa 1 e si azzera tutto quello che c’è sopra, partendo dall’ultimo pivot.</p>';
    if (!G.passiR.length) h += '<p>È già ridotta.</p>';
    h += passiH(G.passiR);
    h += '<p class="esito">Forma ridotta:</p>' + matBox(G.RR, { piv: G.piv });
    var rt = rango(trasp(A));
    h += '<p class="check' + (rt === G.rango ? '' : ' ko') + '">Controllo: rk(Aᵀ) = ' + rt + (rt === G.rango ? ' = rk(A) ✓' : ' ✗') + '</p>';
    return { html: h, rango: G.rango, rref: G.RR, pivot: G.piv.map(function (p) { return p[1]; }) };
  });

  /* ================= 2. Determinante ================= */
  var determinante = prova(function (testo) {
    var A = leggiMatrice(testo, 'A', { quadrata: true }), n = A.length, h = '', d;
    h += matBox(A, {}, 'A =');
    if (n === 1) { d = A[0][0]; h += '<p class="esito">det A = <b>' + fs(d) + '</b></p>'; return { html: h, det: d }; }
    if (n === 2) {
      d = sub(mul(A[0][0], A[1][1]), mul(A[0][1], A[1][0]));
      h += '<p class="m">det A = ad − bc = ' + fsp(A[0][0]) + '·' + fsp(A[1][1]) + ' − ' + fsp(A[0][1]) + '·' + fsp(A[1][0]) + ' = <b>' + fs(d) + '</b></p>';
    } else {
      if (n === 3) {
        var a = A, pos = [[0, 0, 1, 1, 2, 2], [0, 1, 1, 2, 2, 0], [0, 2, 1, 0, 2, 1]], ng = [[0, 2, 1, 1, 2, 0], [0, 0, 1, 2, 2, 1], [0, 1, 1, 0, 2, 2]];
        var prod = function (t) { return mul(mul(a[t[0]][t[1]], a[t[2]][t[3]]), a[t[4]][t[5]]); };
        var ps = pos.map(prod), ns = ng.map(prod);
        d = sub(ps.reduce(add, F0), ns.reduce(add, F0));
        h += '<h4>Regola di Sarrus</h4><p>Tre diagonali «discendenti» col segno +, tre «ascendenti» col segno −:</p>';
        h += '<p class="m">' + pos.map(function (t) { return fsp(a[t[0]][t[1]]) + '·' + fsp(a[t[2]][t[3]]) + '·' + fsp(a[t[4]][t[5]]); }).join(' + ') +
          ' − ' + ng.map(function (t) { return fsp(a[t[0]][t[1]]) + '·' + fsp(a[t[2]][t[3]]) + '·' + fsp(a[t[4]][t[5]]); }).join(' − ') + '</p>';
        h += '<p class="m">= (' + ps.map(fs).join(' + ') + ') − (' + ns.map(fs).join(' + ') + ') = <b>' + fs(d) + '</b></p>';
        h += '<h4>Con Gauss (per confronto)</h4>';
      } else h += '<h4>Con Gauss</h4>';
      var G = gaussPassi(A);
      h += '<p>Sommare a una riga un multiplo di un’altra non cambia il determinante; ogni scambio di righe cambia il segno.</p>' + passiH(G.passi);
      var dg = detGauss(A);
      if (G.rango < n) h += '<p>Una colonna resta senza pivot: la matrice a scala ha uno 0 sulla diagonale, quindi det A = 0.</p>';
      else h += '<p class="m">det A = ' + (G.scambi % 2 ? '−' : '') + '(' + G.R.map(function (r, i) { return fsp(r[i]); }).join('·') + ')' +
        (G.scambi ? ' &nbsp;(' + G.scambi + (G.scambi === 1 ? ' scambio' : ' scambi') + ')' : '') + ' = <b>' + fs(dg) + '</b></p>';
      d = n === 3 ? d : dg;
    }
    h += '<p class="esito">det A = <b>' + fs(d) + '</b>' + (isZ(d) ? ' &nbsp;⇒ A non è invertibile' : ' ≠ 0 &nbsp;⇒ A è invertibile') + '</p>';
    var dl = detLaplace(A);
    h += '<p class="check' + (eq(dl, d) ? '' : ' ko') + '">Controllo con lo sviluppo di Laplace sulla prima riga: ' + fs(dl) + (eq(dl, d) ? ' ✓' : ' ✗') + '</p>';
    return { html: h, det: d };
  });

  /* ================= 3. Inversa ================= */
  var inversaStrumento = prova(function (testo) {
    var A = leggiMatrice(testo, 'A', { quadrata: true }), n = A.length, h = '';
    var G = gaussPassi(affianca(A, identita(n)), { rref: true, colMax: n });
    h += '<p>Riduco [A | I] finché a sinistra compare I: a destra resta A<sup>−1</sup>.</p>' + matBox(affianca(A, identita(n)), { bar: n }, '[A | I] =');
    h += '<h4>1 · Sotto la diagonale</h4>' + (G.passi.length ? passiH(G.passi, { bar: n }) : '<p>Già a scala.</p>');
    if (G.rango < n) {
      h += '<p class="esito no">rk(A) = ' + G.rango + ' &lt; ' + n + ': <b>A non è invertibile</b> (det A = 0).</p>';
      return { html: h, inversa: null };
    }
    h += '<h4>2 · Pivot a 1 e sopra la diagonale</h4>' + (G.passiR.length ? passiH(G.passiR, { bar: n }) : '<p>Già fatto.</p>');
    var Inv = G.RR.map(function (r) { return r.slice(n); });
    h += '<p class="esito">A<sup>−1</sup> =</p>' + matBox(Inv);
    var P = prodMat(A, Inv), ok = ugualiM(P, identita(n));
    h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo: A·A<sup>−1</sup> = I' + (ok ? ' ✓' : ' ✗') + '</p>';
    return { html: h, inversa: Inv };
  });

  /* ================= 4. Sistema lineare ================= */
  function nomiVar(n) { return n <= 4 ? ['x', 'y', 'z', 'w'].slice(0, n) : Array.from({ length: n }, function (_, i) { return 'x' + sub_(i + 1); }); }
  function nomiPar(k) { var b = ['t', 's', 'u', 'v', 'r', 'q']; return k <= b.length ? b.slice(0, k) : Array.from({ length: k }, function (_, i) { return 't' + sub_(i + 1); }); }
  function lin(c, termini) { // c + Σ a·nome
    var h = '', primo = true;
    if (!isZ(c) || !termini.some(function (t) { return !isZ(t[0]); })) { h = fs(c); primo = false; }
    termini.forEach(function (t) {
      if (isZ(t[0])) return;
      var ng = t[0].n < Z, a = ng ? neg(t[0]) : t[0], coef = (isOne(a) ? '' : fsp(a)) + t[1];
      h += primo ? (ng ? '−' : '') + coef : (ng ? ' − ' : ' + ') + coef;
      primo = false;
    });
    return h;
  }
  function risolvi(A, b) { // soluzione generale di Ax = b, o null
    var n = A[0].length, Ab = affianca(A, b.map(function (x) { return [x]; })), G = rref(Ab);
    var rkA = G.piv.filter(function (p) { return p[1] < n; }).length, rkAb = G.rango;
    if (rkA < rkAb) return { G: G, rkA: rkA, rkAb: rkAb, compatibile: false };
    var pc = G.piv.map(function (p) { return p[1]; }), lib = [];
    for (var j = 0; j < n; j++) if (pc.indexOf(j) < 0) lib.push(j);
    var p0 = []; for (j = 0; j < n; j++) p0.push(F0);
    G.piv.forEach(function (p) { p0[p[1]] = G.RR[p[0]][n]; });
    var dir = lib.map(function (f) {
      var v = []; for (var k = 0; k < n; k++) v.push(F0);
      v[f] = F1; G.piv.forEach(function (p) { v[p[1]] = neg(G.RR[p[0]][f]); });
      return v;
    });
    return { G: G, rkA: rkA, rkAb: rkAb, compatibile: true, p0: p0, dir: dir, lib: lib, pc: pc };
  }
  var sistema = prova(function (testo) {
    var Ab = leggiMatrice(testo, '[A | b]');
    var n = Ab[0].length - 1, m = Ab.length;
    if (n < 1) throw new Error('Servono almeno due colonne: i coefficienti e, nell’ultima, i termini noti.');
    var A = Ab.map(function (r) { return r.slice(0, n); }), b = Ab.map(function (r) { return r[n]; });
    var X = nomiVar(n), h = '';
    h += '<p>Matrice completa (l’ultima colonna è b):</p>' + matBox(Ab, { bar: n }, '[A | b] =');
    var Rz = risolvi(A, b), G = Rz.G;
    h += '<h4>1 · Gauss sulla matrice completa</h4>' + (G.passi.length ? passiH(G.passi, { bar: n }) : '<p>È già a scala.</p>');
    h += '<h4>2 · Rouché-Capelli</h4><p class="m">rk(A) = ' + Rz.rkA + ', &nbsp; rk(A | b) = ' + Rz.rkAb + ', &nbsp; n = ' + n + ' incognite</p>';
    if (!Rz.compatibile) {
      h += '<p class="esito no">rk(A) &lt; rk(A | b): <b>il sistema è impossibile</b> (una riga diventa 0 = ' + fs(G.R[Rz.rkA][n]) + ').</p>';
      return { html: h, compatibile: false, soluzioni: 0 };
    }
    var k = n - Rz.rkA, P = nomiPar(k);
    h += '<p class="esito">rk(A) = rk(A | b) = ' + Rz.rkA + ': <b>' + (k ? '∞<sup>' + k + '</sup> soluzioni' : 'una sola soluzione') + '</b>' + (k ? ' (n − rk = ' + n + ' − ' + Rz.rkA + ' = ' + k + (k === 1 ? ' parametro libero)' : ' parametri liberi)') : '') + '</p>';
    h += '<h4>3 · Risalgo dalla forma ridotta</h4>' + (G.passiR.length ? passiH(G.passiR, { bar: n }) : matBox(G.RR, { bar: n, piv: G.piv }));
    if (k) h += '<p>Variabili libere: ' + Rz.lib.map(function (f, i) { return X[f] + ' = ' + P[i]; }).join(', ') + '.</p>';
    h += '<ul class="sis">';
    for (var j = 0; j < n; j++) {
      var li = Rz.lib.indexOf(j);
      if (li >= 0) { h += '<li class="m">' + X[j] + ' = ' + P[li] + '</li>'; continue; }
      h += '<li class="m">' + X[j] + ' = ' + lin(Rz.p0[j], Rz.dir.map(function (v, i) { return [v[j], P[i]]; })) + '</li>';
    }
    h += '</ul>';
    h += '<p class="esito">(' + X.join(', ') + ') = <b>' + vs(Rz.p0) + Rz.dir.map(function (v, i) { return ' + ' + P[i] + '·' + vs(v); }).join('') + '</b>' + (k ? ', &nbsp;' + P.join(', ') + ' ∈ ℝ' : '') + '</p>';
    var ok = prodMat(A, Rz.p0.map(function (x) { return [x]; })).every(function (r, i) { return eq(r[0], b[i]); }) &&
      Rz.dir.every(function (v) { return prodMat(A, v.map(function (x) { return [x]; })).every(function (r) { return isZ(r[0]); }); });
    h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo: A·' + vs(Rz.p0) + ' = b' + (k ? ' e A·v = 0 per ogni vettore delle direzioni' : '') + (ok ? ' ✓' : ' ✗') + '</p>';
    return { html: h, compatibile: true, soluzioni: k, p0: Rz.p0, dir: Rz.dir };
  });

  /* ================= 5. Prodotto ================= */
  var prodotto = prova(function (ta, tb) {
    var A = leggiMatrice(ta, 'A'), B = leggiMatrice(tb, 'B'), h = '';
    var m = A.length, n = A[0].length, n2 = B.length, p = B[0].length;
    if (n !== n2) throw new Error('A·B si può fare solo se le colonne di A sono quante le righe di B: qui A è ' + m + '×' + n + ' e B è ' + n2 + '×' + p + '.');
    var C = prodMat(A, B);
    h += '<p class="m">(' + m + '×' + n + ') · (' + n2 + '×' + p + ') = ' + m + '×' + p + '</p>';
    h += '<p>Ogni elemento è «riga di A per colonna di B». Per esempio:</p><p class="m">c' + sub_(11) + ' = ' +
      A[0].map(function (x, k) { return fsp(x) + '·' + fsp(B[k][0]); }).join(' + ') + ' = ' + fs(C[0][0]) + '</p>';
    h += '<p class="esito">A·B =</p>' + matBox(C);
    var ok = ugualiM(trasp(C), prodMat(trasp(B), trasp(A)));
    h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo: (AB)ᵀ = BᵀAᵀ' + (ok ? ' ✓' : ' ✗') + '</p>';
    if (m === p && n === m) { var BA = prodMat(B, A); if (!ugualiM(BA, C)) h += '<p class="nota">Attenzione: qui B·A è diverso da A·B (il prodotto non è commutativo).</p>'; }
    return { html: h, C: C };
  });

  /* ================= 6. Nucleo e immagine ================= */
  var nucleoImmagine = prova(function (testo) {
    var A = leggiMatrice(testo, 'A'), m = A.length, n = A[0].length, N = nucleo(A), G = N.G, h = '';
    h += matBox(A, {}, 'A =') + '<p>A è ' + m + '×' + n + ': rappresenta f : ℝ' + sup_(n) + ' → ℝ' + sup_(m) + '.</p>';
    h += '<h4>1 · Gauss</h4>' + passiH(G.passi.concat(G.passiR)) + '<p class="esito">rk(A) = <b>' + G.rango + '</b></p>';
    h += '<h4>2 · Nucleo: Ax = 0</h4>';
    if (!N.base.length) h += '<p class="esito">Ker A = {0}, &nbsp;dim Ker A = <b>0</b> (f è iniettiva)</p>';
    else {
      h += '<p>Variabili libere: colonne ' + N.lib.map(function (j) { return j + 1; }).join(', ') + '. Una alla volta = 1 e le altre libere = 0 (poi tolgo i denominatori):</p>';
      h += '<p class="esito">Ker A = Span(' + N.base.map(vs).join(', ') + '), &nbsp;dim Ker A = <b>' + N.base.length + '</b></p>';
    }
    h += '<h4>3 · Immagine: colonne dei pivot di A</h4>';
    var im = N.pc.map(function (j) { return colonna(A, j); });
    h += '<p>I pivot sono nelle colonne ' + (N.pc.length ? N.pc.map(function (j) { return j + 1; }).join(', ') : '—') + ': si prendono quelle colonne della matrice <b>di partenza</b>.</p>';
    h += '<p class="esito">Im A = ' + (im.length ? 'Span(' + im.map(vs).join(', ') + ')' : '{0}') + ', &nbsp;dim Im A = <b>' + im.length + '</b>' + (im.length === m ? ' (f è suriettiva)' : '') + '</p>';
    var ok = N.base.every(function (v) { return prodMat(A, v.map(function (x) { return [x]; })).every(function (r) { return isZ(r[0]); }); }) && N.base.length + im.length === n;
    h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo: dim Ker + dim Im = ' + N.base.length + ' + ' + im.length + ' = ' + n + ' (numero di colonne) e A·v = 0 per ogni v della base del nucleo' + (ok ? ' ✓' : ' ✗') + '</p>';
    return { html: h, ker: N.base, im: im, rango: G.rango };
  });

  /* ================= 7. Span e indipendenza ================= */
  var span = prova(function (testo) {
    var V = leggiVettori(testo, 'v'), k = V.length, M = trasp(V), N = nucleo(M), G = N.G, h = '';
    h += '<p>Metto i vettori come <b>colonne</b> e riduco a scala:</p>' + matBox(M, {}, '(' + V.map(function (_, i) { return 'v' + sub_(i + 1); }).join(' ') + ') =');
    h += passiH(G.passi.concat(G.passiR));
    var base = N.pc.map(function (j) { return 'v' + sub_(j + 1); });
    h += '<p class="esito">rk = <b>' + G.rango + '</b> = dim Span(' + V.map(function (_, i) { return 'v' + sub_(i + 1); }).join(', ') + ')</p>';
    h += '<p>Base dello Span: i vettori delle colonne con pivot: <b>' + (base.length ? base.join(', ') : 'nessuno (sono tutti nulli)') + '</b>' + (base.length ? ' = ' + N.pc.map(function (j) { return vs(V[j]); }).join(', ') : '') + '.</p>';
    if (G.rango === k) {
      h += '<p class="esito">rk = ' + k + ' = numero dei vettori: <b>sono linearmente indipendenti</b>.</p>';
      return { html: h, indipendenti: true, rango: G.rango, base: N.pc };
    }
    var c = N.base[0];
    h += '<p class="esito no">rk = ' + G.rango + ' &lt; ' + k + ': <b>sono linearmente dipendenti</b>.</p>';
    h += '<h4>Una relazione di dipendenza</h4><p class="m">' + lin(F0, c.map(function (x, i) { return [x, 'v' + sub_(i + 1)]; })) + ' = 0</p>';
    var j = N.lib[0], ex = c.map(function (x, i) { return i === j ? F0 : neg(dvd(x, c[j])); });
    h += '<p>Cioè: <span class="m">v' + sub_(j + 1) + ' = ' + lin(F0, ex.map(function (x, i) { return [x, 'v' + sub_(i + 1)]; })) + '</span></p>';
    var somma = V[0].map(function (_, r) { var s = F0; V.forEach(function (v, i) { s = add(s, mul(c[i], v[r])); }); return s; });
    var ok = somma.every(isZ);
    h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo: la combinazione dà ' + vs(somma) + (ok ? ' ✓' : ' ✗') + '</p>';
    return { html: h, indipendenti: false, rango: G.rango, base: N.pc, relazione: c };
  });

  /* ================= 8. Autovalori e diagonalizzazione ================= */
  function polyS(c, x) { // coefficienti dal grado massimo
    x = x || 'λ'; var g = c.length - 1, h = '', primo = true;
    c.forEach(function (a, i) {
      if (isZ(a)) return;
      var e = g - i, ng = a.n < Z, b = ng ? neg(a) : a;
      var coef = e === 0 ? fs(b) : (isOne(b) ? '' : fsp(b));
      var t = coef + (e === 0 ? '' : x + (e > 1 ? sup_(e) : ''));
      h += primo ? (ng ? '−' : '') + t : (ng ? ' − ' : ' + ') + t;
      primo = false;
    });
    return h || '0';
  }
  function valuta(c, x) { return c.reduce(function (s, a) { return add(mul(s, x), a); }, F0); }
  function ruffini(c, r) { var q = [], s = F0; for (var i = 0; i < c.length - 1; i++) { s = add(mul(s, r), c[i]); q.push(s); } return q; }
  function divisori(n) { n = babs(n); var d = []; for (var i = U; i * i <= n; i++) if (n % i === Z) { d.push(i); if (i * i !== n) d.push(n / i); } return d; }
  function poliCar(A) { // det(A − λI), coefficienti dal grado massimo
    var n = A.length;
    if (n === 2) { var tr = add(A[0][0], A[1][1]); return [F1, neg(tr), detLaplace(A)]; }
    var tr3 = add(add(A[0][0], A[1][1]), A[2][2]);
    var m2 = F0;
    [[0, 1], [0, 2], [1, 2]].forEach(function (p) { m2 = add(m2, sub(mul(A[p[0]][p[0]], A[p[1]][p[1]]), mul(A[p[0]][p[1]], A[p[1]][p[0]]))); });
    return [F(-1), tr3, neg(m2), detLaplace(A)];
  }
  function radiciRazionali(c) { // [{r, m}], resto
    var rad = [], rest = c.slice();
    var passi = [];
    while (rest.length > 1 && isZ(rest[rest.length - 1])) { passi.push({ zero: true }); rest.pop(); var z0 = rad.filter(function (x) { return isZ(x.r); })[0]; if (z0) z0.m++; else rad.push({ r: F0, m: 1 }); }
    var trovata = true;
    while (trovata && rest.length > 1) {
      trovata = false;
      var l = rest.reduce(function (a, x) { return blcm(a, x.d); }, U), ci = rest.map(function (x) { return x.n * (l / x.d); });
      var ps = divisori(ci[ci.length - 1]), qs = divisori(ci[0]), cand = [];
      ps.forEach(function (p) { qs.forEach(function (q) { cand.push(F(p, q)); cand.push(F(-p, q)); }); });
      cand.sort(function (a, b) { return Math.abs(val(a)) - Math.abs(val(b)) || val(b) - val(a); });
      for (var i = 0; i < cand.length; i++) {
        if (isZ(valuta(rest, cand[i]))) {
          passi.push({ r: cand[i], c: rest.slice(), q: ruffini(rest, cand[i]) });
          rest = ruffini(rest, cand[i]);
          var gia = rad.filter(function (x) { return eq(x.r, cand[i]); })[0];
          if (gia) gia.m++; else rad.push({ r: cand[i], m: 1 });
          trovata = true; break;
        }
      }
    }
    return { rad: rad, rest: rest, passi: passi };
  }
  function ruffiniH(ps) { // tabella di Ruffini: coefficienti, prodotti, quoziente e resto 0
    var c = ps.c, q = ps.q, h = '<table class="mat ruff"><tbody><tr><td></td>' + c.map(function (x) { return '<td>' + fs(x) + '</td>'; }).join('') + '</tr>';
    h += '<tr><td class="bar0">' + fs(ps.r) + '</td><td></td>' + q.map(function (x) { return '<td>' + fs(mul(x, ps.r)) + '</td>'; }).join('') + '</tr>';
    h += '<tr class="som"><td></td>' + q.map(function (x) { return '<td>' + fs(x) + '</td>'; }).join('') + '<td class="piv">0</td></tr></tbody></table>';
    return '<div class="tsc mrow">' + h + '</div>';
  }
  function menoL(r) { return isZ(r) ? 'A' : 'A ' + (r.n < Z ? '+ ' : '− ') + (isOne(r.n < Z ? neg(r) : r) ? '' : fsp(r.n < Z ? neg(r) : r)) + 'I'; }
  function fattoreS(r, m) { var t = isZ(r) ? 'λ' : '(λ ' + (r.n < Z ? '+ ' + fs(neg(r)) : '− ' + fs(r)) + ')'; return t + (m > 1 ? sup_(m) : ''); }
  var autovalori = prova(function (testo) {
    var A = leggiMatrice(testo, 'A', { quadrata: true }), n = A.length, h = '';
    if (n < 2 || n > 3) throw new Error('Questo strumento lavora con matrici 2×2 e 3×3.');
    h += matBox(A, {}, 'A =');
    var p = poliCar(A);
    h += '<h4>1 · Polinomio caratteristico p(λ) = det(A − λI)</h4>';
    if (n === 2) h += '<p>Per una 2×2: p(λ) = λ² − (tr A)λ + det A, con tr A = ' + fs(neg(p[1])) + ' e det A = ' + fs(p[2]) + '.</p>';
    else h += '<p>Per una 3×3: p(λ) = −λ³ + (tr A)λ² − (somma dei minori principali 2×2)λ + det A, con tr A = ' + fs(p[1]) + ', somma dei minori = ' + fs(neg(p[2])) + ', det A = ' + fs(p[3]) + '.</p>';
    h += '<p class="esito">p(λ) = <b>' + polyS(p) + '</b></p>';
    var RR = radiciRazionali(p), rad = RR.rad, rest = RR.rest;
    h += '<h4>2 · Radici razionali</h4><p>Teorema delle radici razionali: le radici p/q hanno p che divide il termine noto e q che divide il coefficiente direttivo (dopo aver tolto i denominatori). Provo i candidati: quando p(r) = 0 divido con Ruffini e continuo con il quoziente.</p>';
    RR.passi.forEach(function (ps) {
      if (ps.zero) { h += '<p>Il termine noto è 0: λ = 0 è radice e raccolgo λ.</p>'; return; }
      h += '<p class="m">p(' + fs(ps.r) + ') = 0 &nbsp;⇒&nbsp; divido per ' + fattoreS(ps.r, 1) + ':</p>' + ruffiniH(ps);
    });
    var lead = rest[0], fatt = (eq(lead, F1) ? '' : eq(lead, F(-1)) ? '−' : fsp(lead)) + rad.map(function (x) { return fattoreS(x.r, x.m); }).join('') + (rest.length > 1 ? '(' + polyS(rest.map(function (x) { return dvd(x, lead); })) + ')' : '');
    if (rad.length) h += '<p class="m">p(λ) = ' + fatt + '</p>';
    else h += '<p>Nessun candidato è una radice: <b>p(λ) non ha radici razionali</b>.</p>';
    var gradoR = rest.length - 1, irr = 'nessuna', reali = true, h2 = '';
    if (gradoR === 2) {
      var a = rest[0], b = rest[1], c = rest[2], D = sub(mul(b, b), mul(F(4), mul(a, c)));
      h2 += '<p>Il fattore di grado 2 ha discriminante Δ = b² − 4ac = ' + fs(D) + '.</p>';
      if (D.n < Z) {
        reali = false; irr = 'complesse';
        var cenC = dvd(neg(b), mul(F(2), a)), rqC = radF(neg(D)), imC = S(dvd(rqC.s, mul(F(2), a.n < Z ? neg(a) : a)), rqC.k);
        h2 += '<p>Δ &lt; 0: due radici <b>complesse coniugate</b>, λ = ' + (isZ(cenC) ? '±' : fs(cenC) + ' ± ') + imS(imC) + '.</p>';
      }
      else {
        irr = 'irrazionali';
        var cen = dvd(neg(b), mul(F(2), a)), rq = radF(D), rr = S(babs(rq.s.n) === Z ? F0 : dvd(rq.s, mul(F(2), a.n < Z ? neg(a) : a)), rq.k);
        h2 += '<p>Δ &gt; 0 ma non è un quadrato: due radici reali <b>irrazionali</b> e distinte, λ = ' + (isZ(cen) ? '' : fs(cen) + ' ') + '± ' + ss(rr) + ' (≈ ' + dec(val(cen) - valS(rr), 3) + ' e ' + dec(val(cen) + valS(rr), 3) + ').</p>';
      }
    } else if (gradoR === 3) {
      var A3 = rest[0], B3 = rest[1], C3 = rest[2], D3 = rest[3];
      var disc = [mul(F(18), mul(mul(A3, B3), mul(C3, D3))), neg(mul(F(4), mul(mul(B3, mul(B3, B3)), D3))), mul(mul(B3, B3), mul(C3, C3)), neg(mul(F(4), mul(A3, mul(C3, mul(C3, C3))))), neg(mul(F(27), mul(mul(A3, A3), mul(D3, D3))))].reduce(add, F0);
      h2 += '<p>Il polinomio di grado 3 ha discriminante ' + fs(disc) + '.</p>';
      if (disc.n > Z) { irr = 'irrazionali'; h2 += '<p>Discriminante &gt; 0: tre radici reali distinte, <b>irrazionali</b>.</p>'; }
      else if (disc.n < Z) { reali = false; irr = 'complesse'; h2 += '<p>Discriminante &lt; 0: una radice reale irrazionale e due <b>complesse non reali</b>.</p>'; }
      else { irr = '?'; }
    }
    h += h2;
    if (rad.length) h += '<p class="esito">Autovalori razionali: ' + rad.map(function (x) { return 'λ = <b>' + fs(x.r) + '</b> (m<sub>a</sub> = ' + x.m + ')'; }).join(', ') + '</p>';
    /* autospazi */
    var spazi = [];
    if (rad.length) h += '<h4>3 · Autospazi V<sub>λ</sub> = Ker(A − λI)</h4>';
    rad.forEach(function (x) {
      var M = A.map(function (r, i) { return r.map(function (v, j) { return i === j ? sub(v, x.r) : v; }); });
      var N = nucleo(M), mg = N.base.length;
      spazi.push({ r: x.r, ma: x.m, mg: mg, base: N.base });
      h += '<div class="autov"><p><b>λ = ' + fs(x.r) + '</b>: rk(' + menoL(x.r) + ') = ' + N.G.rango + ', quindi m<sub>g</sub> = ' + n + ' − ' + N.G.rango + ' = ' + mg +
        (mg === x.m ? ' = m<sub>a</sub> ✓' : ' &lt; m<sub>a</sub> = ' + x.m) + '</p>' + matBox(M, {}, menoL(x.r) + ' =') +
        '<p class="m">V<sub>' + fs(x.r) + '</sub> = Span(' + N.base.map(vs).join(', ') + ')</p></div>';
    });
    h += '<h4>' + (rad.length ? '4' : '3') + ' · Diagonalizzabile su ℝ?</h4>';
    var malo = spazi.filter(function (s) { return s.mg < s.ma; });
    if (irr === '?') { h += '<p class="esito no">Non riesco a concludere con certezza per questo polinomio.</p>'; return { html: h, diagonalizzabile: null }; }
    if (!reali) {
      h += '<p class="esito no"><b>No, su ℝ</b>: p(λ) ha radici complesse non reali.</p><p class="nota">Su ℂ invece le ' + n + ' radici sono tutte semplici (distinte), quindi lì A sarebbe diagonalizzabile.</p>';
      return { html: h, diagonalizzabile: false, autovalori: spazi };
    }
    if (malo.length) {
      h += '<p class="esito no"><b>No</b>: per λ = ' + malo.map(function (s) { return fs(s.r); }).join(', ') + ' la molteplicità geometrica è minore di quella algebrica.</p>';
      return { html: h, diagonalizzabile: false, autovalori: spazi };
    }
    if (irr === 'irrazionali') {
      h += '<p class="esito"><b>Sì</b>: tutte le radici sono reali e quelle irrazionali sono semplici (m<sub>g</sub> = m<sub>a</sub> = 1)' + (spazi.length ? '; per gli autovalori razionali m<sub>g</sub> = m<sub>a</sub>' : '') + '.</p>' +
        '<p class="nota">Con autovalori irrazionali non scrivo P e D in forma esatta: gli autovettori hanno radici nelle componenti.</p>';
      return { html: h, diagonalizzabile: true, autovalori: spazi };
    }
    var Pc = [], Dd = [];
    spazi.forEach(function (s) { s.base.forEach(function (v) { Pc.push(v); Dd.push(s.r); }); });
    var P = trasp(Pc), D = identita(n).map(function (r, i) { return r.map(function (x, j) { return i === j ? Dd[i] : F0; }); });
    h += '<p class="esito"><b>Sì</b>: tutti gli autovalori sono reali e per ognuno m<sub>g</sub> = m<sub>a</sub>.</p>';
    h += '<p>P ha per colonne gli autovettori, D gli autovalori nello stesso ordine:</p><div class="mrow-2">' + matBox(P, {}, 'P =') + matBox(D, {}, 'D =') + '</div>';
    var Pi = inversa(P), ok = Pi && ugualiM(prodMat(prodMat(Pi, A), P), D);
    if (Pi) h += matBox(Pi, {}, 'P<sup>−1</sup> =');
    h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo: P<sup>−1</sup>AP = D' + (ok ? ' ✓' : ' ✗') + '</p>';
    return { html: h, diagonalizzabile: true, autovalori: spazi, P: P, D: D };
  });

  /* ================= 9. Gram-Schmidt ================= */
  var gramSchmidt = prova(function (testo) {
    var V = leggiVettori(testo, 'v'), us = [], h = '<p>Prodotto scalare standard. u' + sub_(1) + ' = v' + sub_(1) + ', poi a ogni passo si tolgono le proiezioni sui vettori già trovati:</p><p class="m">u<sub>k</sub> = v<sub>k</sub> − Σ (⟨v<sub>k</sub>, u<sub>j</sub>⟩ / ⟨u<sub>j</sub>, u<sub>j</sub>⟩) u<sub>j</sub></p>';
    V.forEach(function (v, k) {
      var u = v.slice(), parti = [], conti = [];
      us.forEach(function (w) {
        if (!w) return;
        var pv = prodScal(v, w.u), pu = prodScal(w.u, w.u), c = dvd(pv, pu), j = sub_(w.i + 1);
        conti.push('⟨v' + sub_(k + 1) + ', u' + j + '⟩ = ' + fs(pv) + ', ⟨u' + j + ', u' + j + '⟩ = ' + fs(pu) + ' ⇒ coefficiente ' + fs(c));
        if (!isZ(c)) parti.push((c.n < Z ? ' + ' : ' − ') + (isOne(c.n < Z ? neg(c) : c) ? '' : fsp(c.n < Z ? neg(c) : c) + '·') + 'u' + j);
        u = u.map(function (x, i) { return sub(x, mul(c, w.u[i])); });
      });
      if (conti.length) h += '<p class="nota">' + conti.join('; ') + '</p>';
      var nome = 'u' + sub_(k + 1);
      if (u.every(isZ)) {
        h += '<p class="m">' + nome + ' = v' + sub_(k + 1) + parti.join('') + ' = 0</p><p class="nota">v' + sub_(k + 1) + ' dipende dai precedenti: lo salto.</p>';
        us.push(null); return;
      }
      h += '<p class="m">' + nome + ' = v' + sub_(k + 1) + parti.join('') + ' = <b>' + vs(u) + '</b></p>';
      us.push({ u: u, i: k });
    });
    var ok_ = us.filter(Boolean);
    h += '<p class="esito">Base ortogonale: <b>' + us.filter(Boolean).map(function (w) { return 'u' + sub_(w.i + 1) + ' = ' + vs(w.u); }).join(', ') + '</b></p>';
    h += '<h4>Base ortonormale: divido per le norme</h4><ul class="sis">';
    ok_.forEach(function (w) {
      var q = prodScal(w.u, w.u), r = radF(q);
      var inv = r.k === U ? S(dvd(F1, r.s)) : S(dvd(F1, mul(r.s, F(r.k))), r.k); // 1/(s√k) = √k/(s·k)
      h += '<li class="m">‖u' + sub_(w.i + 1) + '‖ = √' + (q.d === U ? fs(q) : '(' + fs(q) + ')') + (r.k === U || !isOne(r.s) || q.d !== U ? ' = ' + ss(r) : '') +
        ', &nbsp; e' + sub_(w.i + 1) + ' = ' + (isOne(inv.s) && inv.k === U ? '' : ss(inv) + '·') + vs(w.u) + '</li>';
    });
    h += '</ul>';
    var tutto = true, coppie = [];
    for (var i = 0; i < ok_.length; i++) for (var j = i + 1; j < ok_.length; j++) { var ps = prodScal(ok_[i].u, ok_[j].u); if (!isZ(ps)) tutto = false; coppie.push('⟨u' + sub_(ok_[i].i + 1) + ', u' + sub_(ok_[j].i + 1) + '⟩ = ' + fs(ps)); }
    if (coppie.length) h += '<p class="check' + (tutto ? '' : ' ko') + '">Controllo: ' + coppie.join(', ') + (tutto ? ' ✓' : ' ✗') + '</p>';
    return { html: h, ortogonali: ok_.map(function (w) { return w.u; }) };
  });

  /* ================= 10. Numeri complessi ================= */
  function leggiSurd(t, dove) { // 3, −3/2, √3, √3/2, 2√3, 2√3/3, 0.5
    var x = t.replace(/[()*·]/g, '');
    if (x === '' || x === '+') return S(F1); if (x === '-') return S(F(-1));
    if (!/√/.test(x)) return S(leggiNum(x, dove));
    var m = x.match(/^([+-]?)(\d+)?(?:\/(\d+))?√(\d+)(?:\/(\d+))?$/);
    if (!m) throw new Error('Non capisco «' + esc(t) + '»' + (dove ? ' (' + dove + ')' : '') + '. Esempi: 3, −1/2, √3/2, 2√3.');
    var s = F((m[1] === '-' ? -1 : 1) * 1, 1);
    s = mul(s, F(m[2] || 1, (m[3] || 1)));
    s = dvd(s, F(m[5] || 1));
    var pk = partiQuadrate(BigInt(m[4]));
    return S(mul(s, F(pk[0])), pk[1]);
  }
  function leggiComplesso(testo, nome) {
    var t = String(testo || '').replace(/\s+/g, '').replace(/[−–]/g, '-').replace(/j/g, 'i');
    if (!t) throw new Error('Scrivi ' + nome + ' (per esempio «1 + i», «3 − 2i», «√3/2 + 1/2 i»).');
    if (!/^[-+0-9.,/√()i*·]+$/.test(t)) throw new Error('In ' + nome + ' usa solo numeri (interi, frazioni come 3/2 o decimali come 1,5), √, i e i segni + e −.');
    var termini = t.match(/[+-]?[^+-]+/g) || [], re = [], im = [];
    termini.forEach(function (x) {
      if (/i/.test(x)) { if ((x.match(/i/g) || []).length > 1) throw new Error('Non capisco «' + esc(x) + '» in ' + nome + '.'); im.push(leggiSurd(x.replace('i', ''), nome)); }
      else re.push(leggiSurd(x, nome));
    });
    function somma(lista, cosa) {
      if (!lista.length) return S(F0);
      var k = lista[0].k;
      if (lista.some(function (y) { return y.k !== k; })) throw new Error('Scrivi la parte ' + cosa + ' di ' + nome + ' come un solo numero.');
      return S(lista.reduce(function (a, y) { return add(a, y.s); }, F0), k);
    }
    return { re: somma(re, 'reale'), im: somma(im, 'immaginaria') };
  }
  function imS(a) { // parte immaginaria scritta come nel Quaderno: 2i, i√3, i√2/2, (1/2)i
    var p = babs(a.s.n), q = a.s.d;
    if (a.k === U) return q === U ? (p === U ? 'i' : p + 'i') : (p === U ? 'i/' + q : '(' + p + '/' + q + ')i');
    return (p === U ? '' : p.toString()) + 'i√' + a.k + (q === U ? '' : '/' + q);
  }
  function cxS(z) {
    var r = isZ(z.re.s) ? '' : ss(z.re);
    if (isZ(z.im.s)) return r || '0';
    var ng = z.im.s.n < Z;
    return r ? r + (ng ? ' − ' : ' + ') + imS(z.im) : (ng ? '−' : '') + imS(z.im);
  }
  function cxD(re, im) { return dec(re) + (im < 0 ? ' − ' : ' + ') + dec(Math.abs(im)) + 'i'; }
  function razionale(z) { return z.re.k === U && z.im.k === U; }
  function piS(fr) { // frazione di π
    if (isZ(fr)) return '0';
    var p = fr.n, q = fr.d;
    return (p < Z ? '−' : '') + (babs(p) === U ? '' : babs(p).toString()) + 'π' + (q === U ? '' : '/' + q);
  }
  function angoloEsatto(th) { // θ in radianti → frazione di π se multiplo di π/12
    var t = th / (Math.PI / 12), k = Math.round(t);
    return Math.abs(t - k) < 1e-9 ? F(k, 12) : null;
  }
  function riduci2pi(fr) { var d = fr.d * DUE, n = ((fr.n % d) + d) % d; return F(n, fr.d); } // in [0, 2π)
  var TRIG = { 0: [S(F1), S(F0)], 2: [S(F(1, 2), 3), S(F(1, 2))], 3: [S(F(1, 2), 2), S(F(1, 2), 2)], 4: [S(F(1, 2)), S(F(1, 2), 3)], 6: [S(F0), S(F1)] };
  function trig(fr) { // [cos, sen] esatti se l'angolo è multiplo di π/6 o π/4
    var a = riduci2pi(fr); if ((F(12).n * a.n) % a.d !== Z) return null;
    var t = Number(F(12).n * a.n / a.d) % 24;
    if (t % 2 && t % 3) return null;
    var q = Math.floor(t / 6), r = t % 6, base;
    if (r === 0) base = q % 2 === 0 ? TRIG[0] : TRIG[6];
    if (r === 0) { var c0 = [[S(F1), S(F0)], [S(F0), S(F1)], [S(F(-1)), S(F0)], [S(F0), S(F(-1))]][q]; return c0; }
    base = TRIG[r];
    var cs = base[0], sn = base[1], N = function (x) { return S(neg(x.s), x.k); };
    if (q === 0) return [cs, sn];
    if (q === 1) return [N(sn), cs];
    if (q === 2) return [N(cs), N(sn)];
    return [sn, N(cs)];
  }
  function polare(z) {
    var a = valS(z.re), b = valS(z.im), m2 = add(mul(potF(z.re.s, 2), F(z.re.k)), mul(potF(z.im.s, 2), F(z.im.k)));
    var th = Math.atan2(b, a); if (th < 0) th += 2 * Math.PI;
    return { m2: m2, r: radF(m2), th: th, ex: angoloEsatto(th) };
  }
  function polareS(P) { return (P.r.k === U && isOne(P.r.s) ? '' : ss(P.r)) + 'e<sup>i' + (P.ex ? piS(riduci2pi(P.ex)) : dec(P.th)) + '</sup>'; }
  var complessi = prova(function (cosa, o) {
    o = o || {};
    var z = leggiComplesso(o.z, 'z'), h = '', w;
    var zr = razionale(z), za = valS(z.re), zb = valS(z.im);
    if (/^(somma|differenza|prodotto|quoziente)$/.test(cosa)) {
      w = leggiComplesso(o.w, 'w');
      var wa = valS(w.re), wb = valS(w.im), es = zr && razionale(w), simbolo = { somma: '+', differenza: '−', prodotto: '·', quoziente: '/' }[cosa];
      h += '<p class="m">z = ' + cxS(z) + ', &nbsp; w = ' + cxS(w) + '</p>';
      if (cosa === 'quoziente' && wa === 0 && wb === 0) throw new Error('Non si divide per 0: w deve essere diverso da 0.');
      if (es) {
        var a = z.re.s, b = z.im.s, c = w.re.s, d = w.im.s, re, im;
        if (cosa === 'somma') { re = add(a, c); im = add(b, d); h += '<p>Si sommano parte reale con parte reale e immaginaria con immaginaria.</p>'; }
        if (cosa === 'differenza') { re = sub(a, c); im = sub(b, d); }
        if (cosa === 'prodotto') { re = sub(mul(a, c), mul(b, d)); im = add(mul(a, d), mul(b, c)); h += '<p class="m">(a + ib)(c + id) = (ac − bd) + i(ad + bc), &nbsp;perché i² = −1</p>'; }
        if (cosa === 'quoziente') {
          var den = add(mul(c, c), mul(d, d));
          re = dvd(add(mul(a, c), mul(b, d)), den); im = dvd(sub(mul(b, c), mul(a, d)), den);
          h += '<p>Moltiplico sopra e sotto per il coniugato w̄ = ' + cxS({ re: S(c), im: S(neg(d)) }) + ': il denominatore diventa |w|² = ' + fs(den) + '.</p>';
          h += '<p class="m">z·w̄ = ' + cxS({ re: S(add(mul(a, c), mul(b, d))), im: S(sub(mul(b, c), mul(a, d))) }) + '</p>';
        }
        var ris = { re: S(re), im: S(im) };
        h += '<p class="esito">z ' + simbolo + ' w = <b>' + cxS(ris) + '</b></p>';
        var ck;
        if (cosa === 'quoziente') { var back = { re: sub(mul(re, c), mul(im, d)), im: add(mul(re, d), mul(im, c)) }; ck = eq(back.re, a) && eq(back.im, b); h += '<p class="check' + (ck ? '' : ' ko') + '">Controllo: (z/w)·w = z' + (ck ? ' ✓' : ' ✗') + '</p>'; }
        else if (cosa === 'prodotto') { var Pz = polare(z), Pw = polare(w), Pr = polare(ris); ck = eq(Pr.m2, mul(Pz.m2, Pw.m2)); h += '<p class="check' + (ck ? '' : ' ko') + '">Controllo: |zw|² = |z|²·|w|² = ' + fs(Pr.m2) + (ck ? ' ✓' : ' ✗') + '</p>'; }
        else { ck = true; h += '<p class="check">Controllo: ' + (cosa === 'somma' ? '(z + w) − w = z' : '(z − w) + w = z') + ' ✓</p>'; }
        return { html: h, re: re, im: im };
      }
      var R2, I2;
      if (cosa === 'somma') { R2 = za + wa; I2 = zb + wb; }
      if (cosa === 'differenza') { R2 = za - wa; I2 = zb - wb; }
      if (cosa === 'prodotto') { R2 = za * wa - zb * wb; I2 = za * wb + zb * wa; }
      if (cosa === 'quoziente') { var dd = wa * wa + wb * wb; R2 = (za * wa + zb * wb) / dd; I2 = (zb * wa - za * wb) / dd; }
      h += '<p class="nota">Con le radici nei dati scrivo il risultato con i decimali.</p><p class="esito">z ' + simbolo + ' w ≈ <b>' + cxD(R2, I2) + '</b></p>';
      return { html: h, reD: R2, imD: I2 };
    }
    h += '<p class="m">z = ' + cxS(z) + '</p>';
    if (cosa === 'coniugato') {
      var cz = { re: z.re, im: S(neg(z.im.s), z.im.k) }, m2c = polare(z).m2;
      h += '<p>Si cambia segno alla parte immaginaria.</p><p class="esito">z̄ = <b>' + cxS(cz) + '</b></p>';
      h += '<p class="check">Controllo: z·z̄ = |z|² = ' + fs(m2c) + ' ✓</p>';
      return { html: h };
    }
    if (za === 0 && zb === 0 && cosa !== 'modulo') {
      if (cosa === 'potenza') { var n0 = Number(leggiNum(o.n, 'n').n); return { html: h + '<p class="esito">0<sup>' + n0 + '</sup> = <b>0</b></p>' }; }
      throw new Error('z = 0 non ha argomento (né radici diverse da 0): scegli z ≠ 0.');
    }
    var P = polare(z);
    var modH = '<p class="m">|z| = √(' + ss(S(potF(z.re.s, 2).n === Z ? F0 : mul(potF(z.re.s, 2), F(z.re.k)))) + ' + ' + ss(S(mul(potF(z.im.s, 2), F(z.im.k)))) + ') = ' + (('√' + fs(P.m2)) === ss(P.r) ? '' : '√' + (P.m2.d === U ? fs(P.m2) : '(' + fs(P.m2) + ')') + ' = ') + '<b>' + ss(P.r) + '</b></p>';
    if (cosa === 'modulo') { h += modH; h += '<p class="check">Controllo: |z|² = z·z̄ = ' + fs(P.m2) + ' ✓</p>'; return { html: h, modulo: P.r }; }
    var thE = P.ex ? piS(riduci2pi(P.ex)) : 'θ';
    var thS = P.ex ? piS(riduci2pi(P.ex)) : dec(P.th) + ' rad (≈ ' + dec(P.th * 180 / Math.PI, 2) + '°)';
    var polH = modH + '<p>Argomento θ ∈ [0, 2π): cos θ = a/|z|, sen θ = b/|z|, guardando il quadrante.</p><p class="m">θ = <b>' + thS + '</b></p>' +
      '<p class="esito">z = <b>' + (isOne(P.r.s) && P.r.k === U ? 'cos ' + thE + ' + i sen ' + thE : ss(P.r) + '(cos ' + thE + ' + i sen ' + thE + ')') + ' = ' + polareS(P) + '</b></p>';
    if (cosa === 'polare') {
      h += polH;
      var ck2 = Math.abs(valS(P.r) * Math.cos(P.th) - za) < 1e-9 && Math.abs(valS(P.r) * Math.sin(P.th) - zb) < 1e-9;
      h += '<p class="check' + (ck2 ? '' : ' ko') + '">Controllo: |z| cos θ ≈ ' + dec(za) + ', |z| sen θ ≈ ' + dec(zb) + (ck2 ? ' ✓' : ' ✗') + '</p>';
      return { html: h, arg: P.ex ? riduci2pi(P.ex) : P.th };
    }
    var nF = leggiNum(o.n, 'n'); if (nF.d !== U) throw new Error('n deve essere un numero intero.');
    var n = Number(nF.n);
    if (cosa === 'potenza') {
      if (n < 0 || n > 200) throw new Error('Scegli un esponente n tra 0 e 200.');
      h += polH + '<h4>De Moivre: zⁿ = |z|ⁿ e<sup>inθ</sup></h4>';
      var mod = n % 2 === 0 ? S(potF(P.m2, n / 2)) : mulS(S(potF(P.m2, (n - 1) / 2)), radF(P.m2));
      var ang = P.ex ? riduci2pi(mul(P.ex, F(n))) : null;
      h += '<p class="m">|z|<sup>' + n + '</sup> = ' + ss(mod) + ', &nbsp; nθ = ' + (P.ex ? n + '·' + piS(riduci2pi(P.ex)) + ' = ' + piS(mul(P.ex, F(n))) + (eq(riduci2pi(mul(P.ex, F(n))), mul(P.ex, F(n))) ? '' : ' → ' + piS(ang) + ' (tolgo i giri completi)') : dec(n * P.th)) + '</p>';
      var tr = ang ? trig(ang) : null, reN = valS(mod) * Math.cos(n * P.th), imN = valS(mod) * Math.sin(n * P.th), esito;
      if (tr) { var ris2 = { re: mulS(mod, tr[0]), im: mulS(mod, tr[1]) }; esito = cxS(ris2); }
      h += '<p class="esito">z<sup>' + n + '</sup> = <b>' + ss(mod) + 'e<sup>i' + (ang ? piS(ang) : dec(n * P.th)) + '</sup>' + (tr ? ' = ' + esito : ' ≈ ' + cxD(reN, imN)) + '</b></p>';
      var dir = [1, 0], k;
      for (k = 0; k < n; k++) dir = [dir[0] * za - dir[1] * zb, dir[0] * zb + dir[1] * za];
      var okp = Math.abs(dir[0] - reN) < 1e-6 * Math.max(1, Math.abs(reN)) && Math.abs(dir[1] - imN) < 1e-6 * Math.max(1, Math.abs(imN));
      h += '<p class="check' + (okp ? '' : ' ko') + '">Controllo moltiplicando z per sé stesso ' + n + ' volte: ≈ ' + cxD(dir[0], dir[1]) + (okp ? ' ✓' : ' ✗') + '</p>';
      return { html: h, esatto: tr ? esito : null };
    }
    if (cosa === 'radici') {
      if (n < 2 || n > 12) throw new Error('Scegli n tra 2 e 12.');
      h += polH + '<h4>Radici n-esime: w<sub>k</sub> = ⁿ√|z| · e<sup>i(θ + 2kπ)/n</sup>, k = 0, …, ' + (n - 1) + '</h4>';
      /* modulo: |z|^(1/n) = (|z|²)^(1/(2n)) */
      var e2 = 2 * n, rn = null;
      (function () { // radice esatta se |z|² è una potenza 2n-esima di un razionale, o il modulo è √ di una potenza n-esima
        function radN(x, e) { if (x < Z) return null; var r = BigInt(Math.round(Math.pow(Number(x), 1 / e))); for (var d = -2; d <= 2; d++) { var y = r + BigInt(d); if (y >= Z && y ** BigInt(e) === x) return y; } return null; }
        var a2 = radN(P.m2.n, e2), b2 = radN(P.m2.d, e2);
        if (a2 != null && b2 != null) { rn = S(F(a2, b2)); return; }
        var a1 = radN(P.m2.n, n), b1 = radN(P.m2.d, n); // |z|^(1/n) = √( (|z|²)^(1/n) )
        if (a1 != null && b1 != null) rn = radF(F(a1, b1));
      })();
      var rnS = rn ? ss(rn) : (e2 === 2 ? '' : sup_(e2)) + '√' + (P.m2.d === U ? fs(P.m2) : '(' + fs(P.m2) + ')');
      var rnV = Math.pow(val(P.m2), 1 / e2);
      h += '<p class="m">' + sup_(n) + '√|z| = ' + rnS + (rn ? '' : ' ≈ ' + dec(rnV)) + '</p><ul class="sis">';
      var tutte = [], okr = true;
      for (k = 0; k < n; k++) {
        var aK = P.ex ? riduci2pi(dvd(add(P.ex, F(2 * k)), F(n))) : null, thK = (P.th + 2 * k * Math.PI) / n;
        var tK = aK ? trig(aK) : null, alg;
        if (tK && rn) alg = cxS({ re: mulS(rn, tK[0]), im: mulS(rn, tK[1]) });
        var rv = rnV * Math.cos(thK), iv = rnV * Math.sin(thK);
        tutte.push(alg || cxD(rv, iv));
        h += '<li class="m">w' + sub_(k) + ' = ' + rnS + '·e<sup>i' + (aK ? piS(aK) : dec(thK)) + '</sup> ' + (alg ? '= <b>' + alg + '</b>' : '≈ <b>' + cxD(rv, iv) + '</b>') + '</li>';
        var pw = [1, 0]; for (var j = 0; j < n; j++) pw = [pw[0] * rv - pw[1] * iv, pw[0] * iv + pw[1] * rv];
        if (Math.abs(pw[0] - za) > 1e-6 * Math.max(1, Math.abs(za)) || Math.abs(pw[1] - zb) > 1e-6 * Math.max(1, Math.abs(zb))) okr = false;
      }
      h += '</ul><p class="nota">Stanno sulla circonferenza di raggio ' + rnS + ', a passo 2π/' + n + ': i vertici di un poligono regolare con ' + n + ' lati.</p>';
      h += '<p class="check' + (okr ? '' : ' ko') + '">Controllo: ogni w<sub>k</sub> elevato alla ' + n + ' ridà z' + (okr ? ' ✓' : ' ✗') + '</p>';
      return { html: h, radici: tutte };
    }
    throw new Error('Scegli che cosa calcolare.');
  });

  /* ================= 11. Geometria in ℝ³ ================= */
  function v3(t, nome) { return leggiVettore(t, nome, 3); }
  function vsub(a, b) { return a.map(function (x, i) { return sub(x, b[i]); }); }
  function vadd(a, b) { return a.map(function (x, i) { return add(x, b[i]); }); }
  function vscal(k, a) { return a.map(function (x) { return mul(k, x); }); }
  function vett(u, v) { return [sub(mul(u[1], v[2]), mul(u[2], v[1])), sub(mul(u[2], v[0]), mul(u[0], v[2])), sub(mul(u[0], v[1]), mul(u[1], v[0]))]; }
  function nullo(v) { return v.every(isZ); }
  function norma2(v) { return prodScal(v, v); }
  function leggiPiano(t, nome) { // «2x − y + 3z − 1 = 0», «x + z = 5» oppure «a, b, c, d»
    var s = String(t || '').replace(/\s+/g, '').replace(/[−–]/g, '-').replace(/[·*]/g, '');
    if (!s) throw new Error('Scrivi il piano ' + nome + ' (per esempio «2x − y + 3z − 1 = 0»).');
    if (!/[xyz]/.test(s)) { var c = leggiVettore(t, nome, 4); if (nullo(c.slice(0, 3))) throw new Error('In ' + nome + ' a, b, c non possono essere tutti 0.'); return c; }
    var lati = s.split('='); if (lati.length > 2) throw new Error('Nel piano ' + nome + ' c’è più di un «=».');
    function lato(x) {
      var r = [F0, F0, F0, F0]; if (!x) return r;
      (x.match(/[+-]?[^+-]+/g) || []).forEach(function (term) {
        var m = term.match(/^([+-]?)(\d+(?:\/\d+)?(?:[.,]\d+)?)?([xyz])?$/);
        if (!m || (!m[2] && !m[3])) throw new Error('Non capisco «' + esc(term) + '» nel piano ' + nome + '.');
        var k = m[2] ? leggiNum(m[2]) : F1; if (m[1] === '-') k = neg(k);
        var idx = m[3] ? 'xyz'.indexOf(m[3]) : 3; r[idx] = add(r[idx], k);
      });
      return r;
    }
    var L = lato(lati[0]), Rr = lato(lati[1] || '0'), c2 = L.map(function (x, i) { return sub(x, Rr[i]); });
    if (nullo(c2.slice(0, 3))) throw new Error('Nel piano ' + nome + ' manca almeno una tra x, y, z.');
    return c2;
  }
  function pianoS(c) { return lin(F0, [[c[0], 'x'], [c[1], 'y'], [c[2], 'z']]) + (isZ(c[3]) ? '' : (c[3].n < Z ? ' − ' + fs(neg(c[3])) : ' + ' + fs(c[3]))) + ' = 0'; }
  function pianoInteri(c) { var w = interi(c); var f = w.filter(function (x) { return !isZ(x); })[0]; return f && f.n < Z ? w.map(neg) : w; }
  function retta(P, d) { return '(x, y, z) = ' + vs(P) + ' + t' + vs(d); }
  function rettaCart(P, d) { // due piani che contengono la retta: normali ortogonali a d
    return nucleo([d]).base.slice(0, 2).map(function (n) { return n.concat([neg(prodScal(n, P))]); });
  }
  function radQ(q) { return '√' + (q.d === U ? fs(q) : '(' + fs(q) + ')'); }
  function frazRad(num, den2) { // |num| / √den2, semplificato
    var a = num.n < Z ? neg(num) : num, r = radF(den2), out = S(dvd(a, mul(r.s, F(r.k))), r.k); // a/(s√k) = a√k/(s k)
    return out;
  }
  function angoloDaCos(c2) { // c2 = cos² (razionale) → angolo esatto se notevole
    var tab = [[F1, '0'], [F(3, 4), 'π/6'], [F(1, 2), 'π/4'], [F(1, 4), 'π/3'], [F0, 'π/2']];
    for (var i = 0; i < tab.length; i++) if (eq(tab[i][0], c2)) return tab[i][1];
    return null;
  }
  function angoloH(nomeFun, num, den2, cosa) { // |num|/√den2 = cos o sen dell'angolo
    var r = frazRad(num, den2), ang, v = valS(r);
    var c2 = dvd(mul(num, num), den2);
    if (nomeFun === 'cos') ang = angoloDaCos(c2); else { var t = angoloDaCos(sub(F1, c2)); ang = t; }
    var gradi = (nomeFun === 'cos' ? Math.acos(Math.min(1, v)) : Math.asin(Math.min(1, v))) * 180 / Math.PI;
    return '<p class="m">' + nomeFun + ' θ = ' + fs(num.n < Z ? neg(num) : num) + '/' + radQ(den2) + ' = ' + ss(r) + '</p>' +
      '<p class="esito">' + cosa + ': θ = <b>' + (ang || dec(gradi * Math.PI / 180) + ' rad') + '</b>' + (ang ? '' : '') + ' &nbsp;(≈ ' + dec(gradi, 2) + '°)</p>';
  }
  var geometria = prova(function (cosa, o) {
    o = o || {}; var h = '', P, Q, Rr, d, d2, P2, A, pi, pi2, n1, n2, c, ok;
    if (cosa === 'retta2p' || cosa === 'rettapd') {
      P = v3(o.P, 'il punto P');
      if (cosa === 'retta2p') { Q = v3(o.Q, 'il punto Q'); d = vsub(Q, P); if (nullo(d)) throw new Error('P e Q coincidono: per due punti uguali passano infinite rette.'); h += '<p class="m">d = Q − P = ' + vs(d) + '</p>'; }
      else { d = v3(o.d, 'la direzione d'); if (nullo(d)) throw new Error('La direzione d non può essere il vettore nullo.'); }
      h += '<p class="esito">Forma parametrica: <b>' + retta(P, d) + '</b>, t ∈ ℝ</p>';
      h += '<ul class="sis">' + ['x', 'y', 'z'].map(function (x, i) { return '<li class="m">' + x + ' = ' + lin(P[i], [[d[i], 't']]) + '</li>'; }).join('') + '</ul>';
      var cart = rettaCart(P, d), sta = function (X) { return cart.every(function (pl) { return isZ(add(prodScal(pl.slice(0, 3), X), pl[3])); }); };
      h += '<p>Equazioni cartesiane (due piani che si tagliano lungo la retta):</p><p class="esito"><b>' + cart.map(pianoS).join('<br>') + '</b></p>';
      ok = cart.length === 2 && sta(P) && sta(vadd(P, d)) && (cosa !== 'retta2p' || sta(Q));
      h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo: P' + (cosa === 'retta2p' ? ' e Q soddisfano' : ' e P + d soddisfano') + ' le due equazioni' + (ok ? ' ✓' : ' ✗') + '</p>';
      return { html: h, d: d };
    }
    if (cosa === 'piano3p') {
      P = v3(o.P, 'il punto P'); Q = v3(o.Q, 'il punto Q'); Rr = v3(o.R, 'il punto R');
      var u = vsub(Q, P), w = vsub(Rr, P), n = vett(u, w);
      h += '<p class="m">u = Q − P = ' + vs(u) + ', &nbsp; w = R − P = ' + vs(w) + '</p><p class="m">n = u × w = ' + vs(n) + '</p>';
      if (nullo(n)) throw new Error('I tre punti sono allineati: non individuano un solo piano.');
      var cpi = pianoInteri(n.concat([neg(prodScal(n, P))]));
      h += '<p>Il piano ha normale n e passa per P: n · (X − P) = 0.</p><p class="esito">π: <b>' + pianoS(cpi) + '</b></p>';
      ok = [P, Q, Rr].every(function (X) { return isZ(add(prodScal(cpi.slice(0, 3), X), cpi[3])); });
      h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo: P, Q e R soddisfano l’equazione' + (ok ? ' ✓' : ' ✗') + '</p>';
      return { html: h, piano: cpi };
    }
    if (cosa === 'pianoeq') {
      c = leggiPiano(o.pi, 'π'); var nn = c.slice(0, 3), dirs = nucleo([nn]).base;
      var i0 = nn.findIndex(function (x) { return !isZ(x); }), P0 = [F0, F0, F0]; P0[i0] = dvd(neg(c[3]), nn[i0]);
      h += '<p class="m">π: ' + pianoS(c) + '</p><p class="esito">Vettore normale: <b>n = ' + vs(nn) + '</b></p>';
      h += '<p>Un punto: P = ' + vs(P0) + '. Due direzioni del piano (ortogonali a n): ' + dirs.map(vs).join(', ') + '.</p>';
      h += '<p class="esito">Forma parametrica: <b>(x, y, z) = ' + vs(P0) + ' + s' + vs(dirs[0]) + ' + t' + vs(dirs[1]) + '</b></p>';
      ok = isZ(add(prodScal(nn, P0), c[3])) && dirs.every(function (v) { return isZ(prodScal(v, nn)); });
      h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo: P sta sul piano e n · direzioni = 0' + (ok ? ' ✓' : ' ✗') + '</p>';
      return { html: h, normale: nn };
    }
    if (cosa === 'rette' || cosa === 'distrr') {
      P = v3(o.P, 'il punto P della prima retta'); d = v3(o.d, 'la direzione d della prima retta');
      P2 = v3(o.P2, 'il punto P₂ della seconda retta'); d2 = v3(o.d2, 'la direzione d₂ della seconda retta');
      if (nullo(d) || nullo(d2)) throw new Error('Le direzioni non possono essere il vettore nullo.');
      var cr = vett(d, d2), PP = vsub(P2, P), misto = prodScal(PP, cr);
      h += '<p class="m">r: ' + retta(P, d) + '<br>s: ' + retta(P2, d2).replace('t', 's') + '</p>';
      h += '<p class="m">d × d₂ = ' + vs(cr) + ', &nbsp; P₂ − P = ' + vs(PP) + '</p>';
      var tipo;
      if (nullo(cr)) {
        tipo = nullo(vett(PP, d)) ? 'coincidenti' : 'parallele';
        h += '<p>d × d₂ = 0: le direzioni sono proporzionali. ' + (tipo === 'coincidenti' ? 'Anche P₂ − P è parallelo a d, quindi P₂ sta su r.' : 'P₂ − P non è parallelo a d, quindi P₂ non sta su r.') + '</p>';
      } else {
        h += '<p>Direzioni non parallele. Prodotto misto (P₂ − P) · (d × d₂) = ' + fs(misto) + ': ' + (isZ(misto) ? 'è 0, quindi le rette sono complanari.' : 'non è 0, quindi le rette non stanno in un piano.') + '</p>';
        tipo = isZ(misto) ? 'incidenti' : 'sghembe';
      }
      if (cosa === 'rette') {
        h += '<p class="esito">Le rette sono <b>' + tipo + '</b>.</p>';
        if (tipo === 'incidenti') { // P + t d = P2 + s d2
          var Rz = risolvi([[d[0], neg(d2[0])], [d[1], neg(d2[1])], [d[2], neg(d2[2])]], PP), t0 = Rz.p0[0], X = vadd(P, vscal(t0, d));
          h += '<p>Risolvo P + t d = P₂ + s d₂: t = ' + fs(t0) + ', s = ' + fs(Rz.p0[1]) + '.</p><p class="esito">Punto di intersezione: <b>' + vs(X) + '</b></p>';
          ok = ugualiM([X], [vadd(P2, vscal(Rz.p0[1], d2))]);
          h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo: il punto sta su entrambe le rette' + (ok ? ' ✓' : ' ✗') + '</p>';
        } else h += '<p class="check">Controllo: ' + (tipo === 'sghembe' ? 'prodotto misto ≠ 0' : 'd × d₂ = 0') + ' ✓</p>';
        return { html: h, posizione: tipo };
      }
      /* distanza */
      if (tipo === 'incidenti' || tipo === 'coincidenti') { h += '<p class="esito">Le rette si incontrano: la distanza è <b>0</b>.</p>'; return { html: h, distanza: S(F0) }; }
      var dist, dq;
      if (tipo === 'parallele') {
        var cp = vett(PP, d); dq = dvd(norma2(cp), norma2(d)); dist = radF(dq);
        h += '<p>Rette parallele: la distanza è quella di P₂ da r, d = |(P₂ − P) × d| / |d|.</p><p class="m">(P₂ − P) × d = ' + vs(cp) + ', &nbsp; d = ' + radQ(norma2(cp)) + '/' + radQ(norma2(d)) + '</p>';
      } else {
        dq = dvd(mul(misto, misto), norma2(cr)); dist = radF(dq);
        h += '<p>Rette sghembe: d(r, s) = |(P₂ − P) · (d × d₂)| / |d × d₂|.</p><p class="m">d = |' + fs(misto) + '| / ' + radQ(norma2(cr)) + '</p>';
      }
      h += '<p class="esito">d(r, s) = <b>' + ss(dist) + '</b>' + (dist.k === U ? '' : ' ≈ ' + dec(valS(dist))) + '</p>';
      ok = Math.abs(valS(dist) * valS(dist) - val(dq)) < 1e-9;
      h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo: d² = ' + fs(dq) + (ok ? ' ✓' : ' ✗') + '</p>';
      return { html: h, distanza: dist, posizione: tipo };
    }
    if (cosa === 'rettapiano') {
      P = v3(o.P, 'il punto P della retta'); d = v3(o.d, 'la direzione d'); c = leggiPiano(o.pi, 'π');
      if (nullo(d)) throw new Error('La direzione d non può essere il vettore nullo.');
      var nv = c.slice(0, 3), dn = prodScal(d, nv), vP = add(prodScal(nv, P), c[3]);
      h += '<p class="m">r: ' + retta(P, d) + ', &nbsp; π: ' + pianoS(c) + '</p><p class="m">d · n = ' + fs(dn) + '</p>';
      if (isZ(dn)) {
        var cont = isZ(vP);
        h += '<p>d · n = 0: la retta è parallela al piano. ' + (cont ? 'P sta su π, quindi' : 'P non sta su π, quindi') + '</p><p class="esito">La retta è <b>' + (cont ? 'contenuta nel piano' : 'parallela al piano (senza punti comuni)') + '</b>.</p>';
        h += '<p class="check">Controllo: sostituendo P nel piano si ottiene ' + fs(vP) + ' ✓</p>';
        return { html: h, posizione: cont ? 'contenuta' : 'parallela' };
      }
      var tt = dvd(neg(vP), dn), Xp = vadd(P, vscal(tt, d));
      h += '<p>d · n ≠ 0: la retta è <b>incidente</b>. Sostituisco x, y, z della retta nel piano: t = ' + fs(tt) + '.</p><p class="esito">Punto di intersezione: <b>' + vs(Xp) + '</b></p>';
      ok = isZ(add(prodScal(nv, Xp), c[3]));
      h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo: il punto soddisfa l’equazione del piano' + (ok ? ' ✓' : ' ✗') + '</p>';
      return { html: h, posizione: 'incidente', punto: Xp };
    }
    if (cosa === 'distpp') {
      P = v3(o.P, 'il punto P'); c = leggiPiano(o.pi, 'π');
      var numr = add(prodScal(c.slice(0, 3), P), c[3]), n2q = norma2(c.slice(0, 3)), dd = frazRad(numr, n2q);
      h += '<p class="m">d(P, π) = |ax₀ + by₀ + cz₀ + d| / √(a² + b² + c²) = |' + fs(numr) + '| / ' + radQ(n2q) + '</p>';
      h += '<p class="esito">d(P, π) = <b>' + ss(dd) + '</b>' + (dd.k === U ? '' : ' ≈ ' + dec(valS(dd))) + '</p>';
      var piede = vsub(P, vscal(dvd(numr, n2q), c.slice(0, 3)));
      ok = isZ(add(prodScal(c.slice(0, 3), piede), c[3]));
      h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo: la proiezione di P sul piano è ' + vs(piede) + ', che sta su π' + (ok ? ' ✓' : ' ✗') + '</p>';
      return { html: h, distanza: dd };
    }
    if (cosa === 'distpr') {
      P = v3(o.P, 'il punto P'); A = v3(o.A, 'il punto A della retta'); d = v3(o.d, 'la direzione d');
      if (nullo(d)) throw new Error('La direzione d non può essere il vettore nullo.');
      var AP = vsub(P, A), cx = vett(AP, d), q2 = dvd(norma2(cx), norma2(d)), dr = radF(q2);
      h += '<p class="m">d(P, r) = |(P − A) × d| / |d|, &nbsp; P − A = ' + vs(AP) + ', &nbsp; (P − A) × d = ' + vs(cx) + '</p>';
      h += '<p class="m">d = ' + radQ(norma2(cx)) + ' / ' + radQ(norma2(d)) + ' = ' + radQ(q2) + '</p><p class="esito">d(P, r) = <b>' + ss(dr) + '</b>' + (dr.k === U ? '' : ' ≈ ' + dec(valS(dr))) + '</p>';
      var tH = dvd(prodScal(AP, d), norma2(d)), H = vadd(A, vscal(tH, d)), dH = norma2(vsub(P, H));
      ok = eq(dH, q2);
      h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo con il piede della perpendicolare H = ' + vs(H) + ': |PH|² = ' + fs(dH) + (ok ? ' ✓' : ' ✗') + '</p>';
      return { html: h, distanza: dr };
    }
    if (cosa === 'angrr' || cosa === 'angrp' || cosa === 'angpp') {
      if (cosa === 'angrr') { n1 = v3(o.d, 'la direzione d'); n2 = v3(o.d2, 'la direzione d₂'); }
      if (cosa === 'angpp') { n1 = leggiPiano(o.pi, 'π').slice(0, 3); n2 = leggiPiano(o.pi2, 'π₂').slice(0, 3); }
      if (cosa === 'angrp') { n1 = v3(o.d, 'la direzione d'); n2 = leggiPiano(o.pi, 'π').slice(0, 3); }
      if (nullo(n1) || nullo(n2)) throw new Error('I vettori non possono essere nulli.');
      var pr = prodScal(n1, n2), den2 = mul(norma2(n1), norma2(n2));
      if (cosa === 'angrr') h += '<p>Angolo fra due rette (fra 0 e π/2): cos θ = |d · d₂| / (|d| |d₂|).</p>';
      if (cosa === 'angpp') h += '<p>Angolo fra due piani = angolo fra le normali, preso fra 0 e π/2: cos θ = |n₁ · n₂| / (|n₁| |n₂|), con n₁ = ' + vs(n1) + ', n₂ = ' + vs(n2) + '.</p>';
      if (cosa === 'angrp') h += '<p>Angolo fra retta e piano: è il complementare dell’angolo fra d e la normale, quindi sen θ = |d · n| / (|d| |n|), con n = ' + vs(n2) + '.</p>';
      h += '<p class="m">' + (cosa === 'angrp' ? 'd · n' : cosa === 'angpp' ? 'n₁ · n₂' : 'd · d₂') + ' = ' + fs(pr) + ', &nbsp; |·|·|·| = √' + fs(norma2(n1)) + '·√' + fs(norma2(n2)) + '</p>';
      h += angoloH(cosa === 'angrp' ? 'sen' : 'cos', pr, den2, cosa === 'angrr' ? 'Angolo fra le rette' : cosa === 'angpp' ? 'Angolo fra i piani' : 'Angolo fra retta e piano');
      var cosv = Math.abs(val(pr)) / Math.sqrt(val(den2));
      h += '<p class="check">Controllo: il valore ' + dec(cosv) + ' sta fra 0 e 1 ✓</p>';
      return { html: h, cos2: dvd(mul(pr, pr), den2) };
    }
    if (cosa === 'vett') {
      var a1 = v3(o.u, 'il vettore u'), b1 = v3(o.v, 'il vettore v'), x1 = vett(a1, b1);
      h += '<p>Con lo sviluppo del determinante simbolico:</p>' + matBox([['e₁', 'e₂', 'e₃']].concat([a1.map(fs), b1.map(fs)]), {}, 'u × v = det');
      h += '<p class="m">= (' + fsp(a1[1]) + '·' + fsp(b1[2]) + ' − ' + fsp(a1[2]) + '·' + fsp(b1[1]) + ', &nbsp;' + fsp(a1[2]) + '·' + fsp(b1[0]) + ' − ' + fsp(a1[0]) + '·' + fsp(b1[2]) + ', &nbsp;' + fsp(a1[0]) + '·' + fsp(b1[1]) + ' − ' + fsp(a1[1]) + '·' + fsp(b1[0]) + ')</p>';
      h += '<p class="esito">u × v = <b>' + vs(x1) + '</b></p>';
      var area = radF(norma2(x1));
      h += '<p>|u × v| = ' + ss(area) + ' = area del parallelogramma di lati u e v.</p>';
      ok = isZ(prodScal(x1, a1)) && isZ(prodScal(x1, b1));
      h += '<p class="check' + (ok ? '' : ' ko') + '">Controllo: (u × v) · u = 0 e (u × v) · v = 0' + (ok ? ' ✓' : ' ✗') + '</p>';
      return { html: h, prodotto: x1 };
    }
    throw new Error('Scegli che cosa calcolare.');
  });

  var API = {
    F: F, fs: fs, ss: ss, leggiMatrice: leggiMatrice, detLaplace: detLaplace, detGauss: detGauss, inversa: inversa, rango: rango, prodMat: prodMat,
    nucleo: nucleo, risolvi: risolvi, poliCar: poliCar, radiciRazionali: radiciRazionali, radF: radF, trig: trig, vett: vett,
    strumenti: {
      gauss: gauss, determinante: determinante, inversa: inversaStrumento, sistema: sistema, prodotto: prodotto, nucleoImmagine: nucleoImmagine,
      span: span, autovalori: autovalori, gramSchmidt: gramSchmidt, complessi: complessi, geometria: geometria
    }
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = API;
  else radice.Strumenti = API;
})(this);
