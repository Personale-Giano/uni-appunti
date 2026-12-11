/* Strumenti di calcolo del Formulario di Matematica discreta.
   Funzioni pure (niente DOM): ogni strumento restituisce {html} con i passaggi oppure {errore}.
   Le funzioni «nude» (egcd, inverso, ...) servono anche al test: node test_strumenti.js
   Il file viene incorporato nella pagina da scripts/formulario_html.py. */
(function (radice) {
  'use strict';

  /* ---------- utilità BigInt ---------- */
  var Z = BigInt(0), U = BigInt(1), DUE = BigInt(2);
  function abs(a) { return a < Z ? -a : a; }
  function mod(a, n) { var r = a % n; return r < Z ? r + n : r; }
  function gcd(a, b) { a = abs(a); b = abs(b); while (b) { var t = a % b; a = b; b = t; } return a; }
  function lcm(a, b) { return a && b ? abs(a / gcd(a, b) * b) : Z; }
  function fatt(n) { n = BigInt(n); var r = U; for (var i = DUE; i <= n; i++) r *= i; return r; }
  function binom(n, k) {
    n = BigInt(n); k = BigInt(k);
    if (k < Z || k > n) return Z;
    if (k > n - k) k = n - k;
    var r = U;
    for (var i = U; i <= k; i++) r = r * (n - k + i) / i;
    return r;
  }
  function powmod(a, e, n) {
    var r = U % n; a = mod(a, n);
    while (e > Z) { if (e & U) r = r * a % n; a = a * a % n; e >>= U; }
    return r;
  }

  /* numeri leggibili: 151200 → 151 200 (come nel Quaderno) */
  function fmt(x) {
    var s = abs(BigInt(x)).toString(), neg = BigInt(x) < Z;
    if (s.length > 4) s = s.replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
    return (neg ? '−' : '') + s;
  }
  function par(x) { return x < Z ? '(' + fmt(x) + ')' : fmt(x); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* ---------- lettura dell'input ---------- */
  var MAXCIFRE = 400;
  function intero(s, nome, opz) {
    opz = opz || {}; nome = chiama(nome);
    var t = String(s == null ? '' : s).trim().replace(/[\s  .']/g, '').replace(/[−–]/g, '-');
    if (!t) throw new Error('Scrivi ' + nome + '.');
    if (!/^[+-]?\d+$/.test(t)) throw new Error(cap1(nome) + ' deve essere un numero intero (hai scritto «' + String(s).trim() + '»).');
    if (t.replace(/^[+-]/, '').length > MAXCIFRE) throw new Error(cap1(nome) + ' è troppo grande.');
    var v = BigInt(t);
    if (opz.min != null && v < BigInt(opz.min)) throw new Error(cap1(nome) + ' deve essere almeno ' + opz.min + '.');
    if (opz.max != null && v > BigInt(opz.max)) throw new Error(cap1(nome) + ' può essere al massimo ' + fmt(BigInt(opz.max)) + ' (altrimenti i passaggi diventano troppo lunghi).');
    return v;
  }
  function cap1(s) { return s.charAt(0).toUpperCase() + s.slice(1); }
  function chiama(nome) { return nome.length <= 2 ? 'il valore «' + nome + '»' : nome; }
  function prova(f) {
    return function () {
      try { return f.apply(null, arguments); }
      catch (e) { return { errore: e && e.message ? e.message : String(e) }; }
    };
  }

  /* ---------- 1. Euclide esteso ---------- */
  /* Restituisce d = MCD(a,b) e x, y con a·x + b·y = d, più le righe delle divisioni e della risalita. */
  function egcd(a, b) {
    a = BigInt(a); b = BigInt(b);
    var A = abs(a), B = abs(b), scambio = A < B;
    if (scambio) { var t = A; A = B; B = t; }
    var r = [A, B], q = [null];
    while (r[r.length - 1] !== Z) {
      var k = r.length - 1;
      q[k] = r[k - 1] / r[k];
      r.push(r[k - 1] % r[k]);
    }
    var m = r.length - 1, d = r[m - 1], u, v, risalita = [];
    if (m - 1 === 0) { u = U; v = Z; }            // B = 0: d = A
    else if (m - 1 === 1) { u = Z; v = U; }       // B divide A: d = B
    else {
      var j = m - 3;
      u = U; v = -q[m - 2];                        // d = r[m-3] − q·r[m-2]
      risalita.push({ j: j, u: u, v: v });
      while (j > 0) {
        var nu = v, nv = u - v * q[j];
        u = nu; v = nv; j--;
        risalita.push({ j: j, u: u, v: v, sost: j + 1 });
      }
    }
    var x = scambio ? v : u, y = scambio ? u : v;
    if (a < Z) x = -x;
    if (b < Z) y = -y;
    return { d: d, x: x, y: y, r: r, q: q, scambio: scambio, risalita: risalita, A: A, B: B };
  }

  function tabellaDivisioni(E) {
    var h = '<div class="tsc"><table class="tdiv"><thead><tr><th>dividendo</th><th></th><th>quoziente</th><th></th><th>divisore</th><th></th><th>resto</th></tr></thead><tbody>';
    for (var k = 1; k < E.r.length - 1; k++) {
      h += '<tr' + (E.r[k + 1] === E.d && E.r[k + 1] !== Z ? ' class="ultimo"' : '') + '><td>' + fmt(E.r[k - 1]) + '</td><td>=</td><td>' + fmt(E.q[k]) +
        '</td><td>·</td><td>' + fmt(E.r[k]) + '</td><td>+</td><td>' + fmt(E.r[k + 1]) + '</td></tr>';
    }
    return h + '</tbody></table></div>';
  }
  function comb(u, p, v, s) { // u·p + v·s scritto bene
    return (u < Z ? '−' : '') + fmt(abs(u)) + '·' + fmt(p) + (v < Z ? ' − ' : ' + ') + fmt(abs(v)) + '·' + fmt(s);
  }
  function righeRisalita(E) {
    if (!E.risalita.length) return '';
    var r = E.r, q = E.q, h = '<ol class="risalita">';
    E.risalita.forEach(function (p, i) {
      var j = p.j;
      if (i === 0) {
        h += '<li>Dalla penultima riga: <span class="m">' + fmt(E.d) + ' = ' + fmt(r[j]) + ' − ' + fmt(q[j + 1]) + '·' + fmt(r[j + 1]) + '</span></li>';
      } else {
        var s = p.sost; // si sostituisce r[s+1] = r[s-1] − q[s]·r[s]
        h += '<li>Sostituisco <span class="m">' + fmt(r[s + 1]) + ' = ' + fmt(r[s - 1]) + ' − ' + fmt(q[s]) + '·' + fmt(r[s]) + '</span>: ' +
          '<span class="m">' + fmt(E.d) + ' = ' + comb(p.u, r[j], p.v, r[j + 1]) + '</span></li>';
      }
    });
    return h + '</ol>';
  }

  var mcd = prova(function (sa, sb) {
    var a = intero(sa, 'il primo numero'), b = intero(sb, 'il secondo numero');
    if (a === Z && b === Z) throw new Error('MCD(0, 0) non è definito: almeno uno dei due numeri deve essere diverso da 0.');
    var E = egcd(a, b), h = '';
    if (a < Z || b < Z) h += '<p class="nota">Con i numeri negativi lavoro sui valori assoluti: MCD(a, b) = MCD(|a|, |b|). Alla fine cambio il segno al coefficiente giusto.</p>';
    if (E.B === Z) {
      h += '<p>Uno dei due numeri è 0, quindi MCD = ' + fmt(E.A) + '.</p>';
    } else {
      h += '<h4>1 · Divisioni successive</h4><p>Divido il più grande per il più piccolo, poi il divisore per il resto, finché il resto è 0. L’ultimo resto diverso da 0 è il MCD.</p>' + tabellaDivisioni(E);
      h += '<p class="esito">MCD(' + fmt(a) + ', ' + fmt(b) + ') = <b>' + fmt(E.d) + '</b></p>';
      h += '<h4>2 · Risalita (identità di Bézout)</h4>';
      if (E.risalita.length) h += '<p>Riparto dall’ultima riga con resto ' + fmt(E.d) + ' e sostituisco i resti, dal basso verso l’alto.</p>' + righeRisalita(E);
      else h += '<p>La prima divisione ha già resto 0: il MCD è ' + fmt(E.d) + ' = 0·' + fmt(E.A) + ' + 1·' + fmt(E.B) + '.</p>';
    }
    h += '<p class="esito">' + fmt(E.d) + ' = <b>' + par(E.x) + '·' + par(a) + ' + ' + par(E.y) + '·' + par(b) + '</b></p>';
    h += controllo(E.x * a + E.y * b, E.d, par(E.x) + '·' + par(a) + ' + ' + par(E.y) + '·' + par(b));
    return { html: h, d: E.d, x: E.x, y: E.y };
  });
  /* a·x = q·N + r ≡ r (mod N): il controllo come si scrive all'esame */
  function controlloMod(a, x, n, atteso) {
    var p = a * x, q = p / n, r = mod(p, n), ok = r === mod(atteso, n);
    return '<p class="check' + (ok ? '' : ' ko') + '">Controllo: ' + fmt(a) + '·' + fmt(x) + ' = ' + fmt(p) +
      (q > Z ? ' = ' + fmt(q) + '·' + fmt(n) + ' + ' + fmt(r) : '') + ' ≡ ' + fmt(r) + ' (mod ' + fmt(n) + ')' + (ok ? ' ✓' : ' ✗') + '</p>';
  }
  function controllo(val, atteso, espr) {
    var ok = val === atteso;
    return '<p class="check' + (ok ? '' : ' ko') + '">Controllo: ' + espr + ' = ' + fmt(val) + (ok ? ' ✓' : ' ✗') + '</p>';
  }

  /* ---------- 2. Equazione diofantea ax + by = c ---------- */
  var diofantea = prova(function (sa, sb, sc) {
    var a = intero(sa, 'a'), b = intero(sb, 'b'), c = intero(sc, 'c');
    if (a === Z && b === Z) throw new Error('a e b non possono essere entrambi 0.');
    var E = egcd(a, b), d = E.d, h = '';
    h += '<h4>1 · Calcolo d = MCD(a, b)</h4>';
    if (E.B !== Z) h += tabellaDivisioni(E);
    h += '<p class="esito">d = MCD(' + fmt(a) + ', ' + fmt(b) + ') = <b>' + fmt(d) + '</b></p>';
    h += '<h4>2 · Ci sono soluzioni?</h4><p>L’equazione ha soluzioni intere se e solo se d divide c.</p>';
    if (c % d !== Z) {
      h += '<p class="esito no">' + fmt(d) + ' non divide ' + fmt(c) + ' (' + fmt(c) + ' = ' + fmt(c / d) + '·' + fmt(d) + ' + ' + fmt(mod(c, d)) + '): <b>nessuna soluzione intera</b>.</p>';
      return { html: h, risolubile: false };
    }
    var k = c / d, x0 = E.x * k, y0 = E.y * k;
    h += '<p class="esito">' + fmt(d) + ' divide ' + fmt(c) + ' (c = ' + fmt(k) + '·' + fmt(d) + '): <b>ci sono soluzioni</b>.</p>';
    h += '<h4>3 · Bézout e soluzione particolare</h4>';
    if (E.risalita.length) h += righeRisalita(E);
    h += '<p><span class="m">' + fmt(d) + ' = ' + par(E.x) + '·' + par(a) + ' + ' + par(E.y) + '·' + par(b) + '</span>. Moltiplico tutto per c/d = ' + fmt(k) + ':</p>';
    h += '<p class="esito">x₀ = ' + par(E.x) + '·' + par(k) + ' = <b>' + fmt(x0) + '</b>, &nbsp; y₀ = ' + par(E.y) + '·' + par(k) + ' = <b>' + fmt(y0) + '</b></p>';
    h += controllo(a * x0 + b * y0, c, par(a) + '·' + par(x0) + ' + ' + par(b) + '·' + par(y0));
    var bd = b / d, ad = a / d;
    h += '<h4>4 · Soluzione generale</h4><p>Si aggiunge b/d = ' + fmt(bd) + ' a x e si toglie a/d = ' + fmt(ad) + ' a y:</p>';
    h += '<p class="esito"><b>x = ' + fmt(x0) + ' + ' + par(bd) + 't, &nbsp; y = ' + fmt(y0) + ' − ' + par(ad) + 't</b>, &nbsp; t ∈ ℤ</p>';
    return { html: h, risolubile: true, x0: x0, y0: y0, d: d };
  });

  /* ---------- 3. Inverso modulo N ---------- */
  function inverso(a, n) {
    a = BigInt(a); n = BigInt(n);
    var E = egcd(mod(a, n), n);
    if (E.d !== U) return null;
    return mod(E.x, n);
  }
  var inversoMod = prova(function (sa, sn) {
    var a = intero(sa, 'a'), n = intero(sn, 'il modulo N', { min: 2 });
    var ar = mod(a, n), h = '';
    if (ar !== a) h += '<p>Riduco: ' + fmt(a) + ' ≡ ' + fmt(ar) + ' (mod ' + fmt(n) + ').</p>';
    var E = egcd(ar, n);
    h += '<h4>1 · MCD(' + fmt(ar) + ', ' + fmt(n) + ')</h4>';
    if (E.B !== Z) h += tabellaDivisioni(E);
    h += '<p class="esito">MCD = <b>' + fmt(E.d) + '</b></p>';
    if (E.d !== U) {
      h += '<p class="esito no">L’inverso esiste solo se MCD(a, N) = 1. Qui MCD = ' + fmt(E.d) + ', quindi <b>[' + fmt(ar) + '] non è invertibile in ℤ<sub>' + fmt(n) + '</sub></b>.</p>';
      return { html: h, inverso: null };
    }
    h += '<h4>2 · Bézout</h4>' + righeRisalita(E);
    h += '<p><span class="m">1 = ' + par(E.x) + '·' + fmt(ar) + ' + ' + par(E.y) + '·' + fmt(n) + '</span>. Leggo l’identità modulo ' + fmt(n) + ': il termine con ' + fmt(n) + ' sparisce, quindi ' + par(E.x) + '·' + fmt(ar) + ' ≡ 1.</p>';
    var inv = mod(E.x, n);
    if (inv !== E.x) h += '<p>Porto il coefficiente tra 0 e N − 1: ' + fmt(E.x) + ' + ' + fmt(n) + (E.x + n === inv ? '' : '·k') + ' = ' + fmt(inv) + '.</p>';
    h += '<p class="esito">[' + fmt(ar) + ']<sup>−1</sup> = <b>[' + fmt(inv) + ']</b> in ℤ<sub>' + fmt(n) + '</sub></p>';
    h += controlloMod(ar, inv, n, U);
    return { html: h, inverso: inv };
  });

  /* ---------- 4. Congruenza lineare ax ≡ b (mod N) ---------- */
  function congruenza(a, b, n) {
    a = mod(BigInt(a), BigInt(n)); b = mod(BigInt(b), BigInt(n)); n = BigInt(n);
    var d = gcd(a, n);
    if (b % d !== Z) return { d: d, soluzioni: [] , modulo: null };
    if (a === Z) return { d: n, x0: Z, modulo: U, tutte: true, soluzioni: null };
    var a1 = a / d, b1 = b / d, n1 = n / d;
    var i = n1 === U ? Z : inverso(a1, n1);
    var x0 = n1 === U ? Z : mod(b1 * i, n1);
    var sol = [];
    if (d <= BigInt(5000)) for (var k = Z; k < d; k++) sol.push(x0 + k * n1);
    return { d: d, a1: a1, b1: b1, n1: n1, inv: i, x0: x0, modulo: n1, soluzioni: sol };
  }
  var congruenzaLineare = prova(function (sa, sb, sn) {
    var a = intero(sa, 'a'), b = intero(sb, 'b'), n = intero(sn, 'il modulo N', { min: 2 });
    var ar = mod(a, n), br = mod(b, n), h = '';
    if (ar !== a || br !== b) h += '<p>Riduco i coefficienti modulo ' + fmt(n) + ': <span class="m">' + fmt(ar) + 'x ≡ ' + fmt(br) + ' (mod ' + fmt(n) + ')</span>.</p>';
    if (ar === Z) {
      h += br === Z ? '<p class="esito">0·x ≡ 0: <b>ogni x è soluzione</b> (tutte le ' + fmt(n) + ' classi).</p>'
        : '<p class="esito no">0·x ≡ ' + fmt(br) + ' con ' + fmt(br) + ' ≢ 0: <b>nessuna soluzione</b>.</p>';
      return { html: h, soluzioni: br === Z ? 'tutte' : [] };
    }
    var R = congruenza(ar, br, n);
    h += '<h4>1 · d = MCD(a, N)</h4><p class="esito">d = MCD(' + fmt(ar) + ', ' + fmt(n) + ') = <b>' + fmt(R.d) + '</b></p>';
    h += '<p>Ci sono soluzioni se e solo se d divide b.</p>';
    if (!R.modulo) {
      h += '<p class="esito no">' + fmt(R.d) + ' non divide ' + fmt(br) + ': <b>nessuna soluzione</b>.</p>';
      return { html: h, soluzioni: [] };
    }
    h += '<p>' + fmt(R.d) + ' divide ' + fmt(br) + ': ci sono esattamente d = ' + fmt(R.d) + (R.d === U ? ' classe soluzione' : ' classi soluzione') + ' modulo ' + fmt(n) + '.</p>';
    if (R.d !== U) {
      h += '<h4>2 · Divido tutto per d = ' + fmt(R.d) + '</h4><p class="m">' + fmt(R.a1) + 'x ≡ ' + fmt(R.b1) + ' (mod ' + fmt(R.n1) + ')</p>';
    }
    var passo = R.d !== U ? 3 : 2;
    if (R.n1 === U) {
      h += '<p>Modulo 1 ogni numero va bene.</p>';
    } else {
      var Ei = egcd(R.a1, R.n1);
      h += '<h4>' + passo + ' · Inverso di ' + fmt(R.a1) + ' modulo ' + fmt(R.n1) + '</h4>';
      if (Ei.B !== Z) h += tabellaDivisioni(Ei);
      h += righeRisalita(Ei);
      h += '<p class="esito">' + fmt(R.a1) + '<sup>−1</sup> ≡ <b>' + fmt(R.inv) + '</b> (mod ' + fmt(R.n1) + ')</p>';
      h += '<h4>' + (passo + 1) + ' · Moltiplico per l’inverso</h4><p class="m">x ≡ ' + fmt(R.inv) + '·' + fmt(R.b1) + ' = ' + fmt(R.inv * R.b1) + ' ≡ ' + fmt(R.x0) + ' (mod ' + fmt(R.n1) + ')</p>';
    }
    if (R.d !== U) {
      h += '<h4>' + (passo + 2) + ' · Torno modulo ' + fmt(n) + '</h4><p>Aggiungo ' + fmt(R.n1) + ' per d − 1 = ' + fmt(R.d - U) + ' volte: x = ' + fmt(R.x0) + ' + ' + fmt(R.n1) + 'k, con k = 0, …, ' + fmt(R.d - U) + '.</p>';
    }
    var lista = R.soluzioni.length ? R.soluzioni.map(function (s) { return '[' + fmt(s) + ']'; }).join(', ') : '[' + fmt(R.x0) + ' + ' + fmt(R.n1) + 'k], k = 0, …, ' + fmt(R.d - U);
    h += '<p class="esito">Soluzioni in ℤ<sub>' + fmt(n) + '</sub>: <b>' + lista + '</b></p>';
    h += controlloMod(ar, R.x0, n, br);
    return { html: h, soluzioni: R.soluzioni };
  });

  /* ---------- 5. Sistema di congruenze (teorema cinese) ---------- */
  function leggiSistema(testo) {
    var righe = String(testo || '').split(/\n|;/).map(function (r) { return r.trim(); }).filter(Boolean);
    if (righe.length < 2) throw new Error('Scrivi almeno due congruenze, una per riga (per esempio «x ≡ 2 (mod 3)»).');
    if (righe.length > 8) throw new Error('Al massimo 8 congruenze.');
    return righe.map(function (r, i) {
      var t = r.replace(/[\s ]/g, '').replace(/[−–]/g, '-').replace(/≡|==|=/g, '≡').toLowerCase();
      var m = t.match(/^([+-]?\d*)[*·]?x≡([+-]?\d+),?\(?mod\.?(\d+)\)?$/);
      var c, a, n;
      if (m) { c = m[1] === '' || m[1] === '+' ? '1' : (m[1] === '-' ? '-1' : m[1]); a = m[2]; n = m[3]; }
      else {
        var m2 = t.match(/^([+-]?\d+)[,;/](\d+)$/);
        if (!m2) throw new Error('Non capisco la riga ' + (i + 1) + ' («' + r + '»). Scrivila come «x ≡ 2 (mod 3)» oppure «2, 3».');
        c = '1'; a = m2[1]; n = m2[2];
      }
      var N = intero(n, 'il modulo della riga ' + (i + 1), { min: 2 });
      return { c: BigInt(c), a: BigInt(a), n: N, testo: r };
    });
  }
  var sistema = prova(function (testo) {
    var eq = leggiSistema(testo), h = '';
    /* 0 · porto ogni congruenza nella forma x ≡ a (mod n) */
    var semplici = [];
    for (var i = 0; i < eq.length; i++) {
      var e = eq[i];
      if (mod(e.c, e.n) === U) { semplici.push({ a: mod(e.a, e.n), n: e.n }); continue; }
      var R = congruenza(e.c, e.a, e.n);
      if (R.tutte) { h += '<p>La riga ' + (i + 1) + ' è vera per ogni x: la tolgo.</p>'; continue; }
      if (!R.modulo) {
        h += '<p class="esito no">La riga ' + (i + 1) + ' (' + fmt(mod(e.c, e.n)) + 'x ≡ ' + fmt(mod(e.a, e.n)) + ' mod ' + fmt(e.n) + ') non ha soluzioni, perché MCD(' + fmt(mod(e.c, e.n)) + ', ' + fmt(e.n) + ') = ' + fmt(R.d) + ' non divide ' + fmt(mod(e.a, e.n)) + ': <b>il sistema non ha soluzioni</b>.</p>';
        return { html: h, soluzione: null };
      }
      h += '<p>Riga ' + (i + 1) + ': risolvo ' + fmt(mod(e.c, e.n)) + 'x ≡ ' + fmt(mod(e.a, e.n)) + ' (mod ' + fmt(e.n) + ')' + (R.d !== U ? ', divido per d = ' + fmt(R.d) : '') +
        ' e moltiplico per l’inverso ' + fmt(R.inv) + ': <span class="m">x ≡ ' + fmt(R.x0) + ' (mod ' + fmt(R.n1) + ')</span>.</p>';
      if (R.n1 === U) continue;
      semplici.push({ a: R.x0, n: R.n1 });
    }
    if (!semplici.length) return { html: h + '<p class="esito">Ogni intero è soluzione.</p>', soluzione: Z, modulo: U };
    if (semplici.length === 1) {
      return { html: h + '<p class="esito">Resta una sola congruenza: <b>x ≡ ' + fmt(semplici[0].a) + ' (mod ' + fmt(semplici[0].n) + ')</b></p>', soluzione: semplici[0].a, modulo: semplici[0].n };
    }
    h += '<h4>1 · Il sistema</h4><ul class="sis">' + semplici.map(function (s) { return '<li class="m">x ≡ ' + fmt(s.a) + ' (mod ' + fmt(s.n) + ')</li>'; }).join('') + '</ul>';
    var coppie = [];
    for (i = 0; i < semplici.length; i++) for (var j = i + 1; j < semplici.length; j++) {
      var g = gcd(semplici[i].n, semplici[j].n);
      if (g !== U) coppie.push('MCD(' + fmt(semplici[i].n) + ', ' + fmt(semplici[j].n) + ') = ' + fmt(g));
    }
    if (!coppie.length) {
      var N = semplici.reduce(function (p, s) { return p * s.n; }, U), x = Z;
      h += '<h4>2 · I moduli sono coprimi a due a due</h4><p>Vale il teorema cinese del resto: c’è una sola soluzione modulo N = ' + semplici.map(function (s) { return fmt(s.n); }).join('·') + ' = ' + fmt(N) + '.</p>';
      h += '<h4>3 · Formula x = Σ aᵢ·Nᵢ·yᵢ, con Nᵢ = N/nᵢ e yᵢ = Nᵢ<sup>−1</sup> mod nᵢ</h4>';
      h += '<div class="tsc"><table><thead><tr><th>i</th><th>aᵢ</th><th>nᵢ</th><th>Nᵢ = N/nᵢ</th><th>Nᵢ mod nᵢ</th><th>yᵢ = inverso</th><th>aᵢ·Nᵢ·yᵢ</th></tr></thead><tbody>';
      semplici.forEach(function (s, k) {
        var Ni = N / s.n, y = inverso(Ni, s.n), t = s.a * Ni * y;
        x += t;
        h += '<tr><td>' + (k + 1) + '</td><td>' + fmt(s.a) + '</td><td>' + fmt(s.n) + '</td><td>' + fmt(Ni) + '</td><td>' + fmt(mod(Ni, s.n)) + '</td><td>' + fmt(y) + '</td><td>' + fmt(t) + '</td></tr>';
      });
      h += '</tbody></table></div>';
      var xr = mod(x, N);
      h += '<p>Somma: ' + fmt(x) + ' ≡ ' + fmt(xr) + ' (mod ' + fmt(N) + ').</p>';
      h += '<p class="esito"><b>x ≡ ' + fmt(xr) + ' (mod ' + fmt(N) + ')</b></p>';
      h += '<p class="check">Controllo: ' + semplici.map(function (s) { return fmt(xr) + ' mod ' + fmt(s.n) + ' = ' + fmt(mod(xr, s.n)) + (mod(xr, s.n) === s.a ? ' ✓' : ' ✗'); }).join(' · ') + '</p>';
      return { html: h, soluzione: xr, modulo: N };
    }
    /* moduli non coprimi: metodo per sostituzione, che dice se il sistema è compatibile */
    h += '<div class="avviso"><b>Attenzione: i moduli non sono coprimi</b> (' + coppie.join(', ') + '). Il teorema cinese nella forma del corso non si applica. Risolvo per sostituzione: può non esserci soluzione.</div>';
    var X = semplici[0].a, M = semplici[0].n;
    h += '<ol class="risalita">';
    for (i = 1; i < semplici.length; i++) {
      var s = semplici[i], g2 = gcd(M, s.n), diff = mod(s.a - X, s.n);
      h += '<li>Da x ≡ ' + fmt(X) + ' (mod ' + fmt(M) + ') scrivo x = ' + fmt(X) + ' + ' + fmt(M) + 't. Sostituisco in x ≡ ' + fmt(s.a) + ' (mod ' + fmt(s.n) + '): <span class="m">' + fmt(mod(M, s.n)) + 't ≡ ' + fmt(diff) + ' (mod ' + fmt(s.n) + ')</span>. ';
      if (diff % g2 !== Z) {
        h += 'MCD(' + fmt(mod(M, s.n)) + ', ' + fmt(s.n) + ') = ' + fmt(g2) + ' non divide ' + fmt(diff) + '.</li></ol><p class="esito no"><b>Il sistema non ha soluzioni.</b></p>';
        return { html: h, soluzione: null };
      }
      var R2 = congruenza(M, diff, s.n);
      var nuovoM = lcm(M, s.n), nuovoX = mod(X + M * R2.x0, nuovoM);
      h += 't ≡ ' + fmt(R2.x0) + ' (mod ' + fmt(R2.n1) + '), quindi <span class="m">x ≡ ' + fmt(nuovoX) + ' (mod ' + fmt(nuovoM) + ')</span>.</li>';
      X = nuovoX; M = nuovoM;
    }
    h += '</ol><p class="esito"><b>x ≡ ' + fmt(X) + ' (mod ' + fmt(M) + ')</b> &nbsp;(modulo mcm dei moduli)</p>';
    h += '<p class="check">Controllo: ' + semplici.map(function (s) { return fmt(X) + ' mod ' + fmt(s.n) + ' = ' + fmt(mod(X, s.n)) + (mod(X, s.n) === s.a ? ' ✓' : ' ✗'); }).join(' · ') + '</p>';
    return { html: h, soluzione: X, modulo: M };
  });

  /* ---------- 6. φ di Eulero ---------- */
  function fattorizza(n) {
    n = BigInt(n);
    var f = [], p = DUE;
    while (p * p <= n) {
      if (n % p === Z) { var k = 0; while (n % p === Z) { n /= p; k++; } f.push({ p: p, k: k }); }
      p += p === DUE ? U : DUE;
    }
    if (n > U) f.push({ p: n, k: 1 });
    return f;
  }
  function phi(n) {
    return fattorizza(n).reduce(function (r, x) { return r * x.p ** BigInt(x.k - 1) * (x.p - U); }, U);
  }
  function potStr(p, k) { return fmt(p) + (k > 1 ? '<sup>' + k + '</sup>' : ''); }
  var phiStrumento = prova(function (sn) {
    var n = intero(sn, 'N', { min: 1, max: '1000000000000' }), h = '';
    if (n === U) return { html: '<p class="esito">φ(1) = <b>1</b> (per convenzione).</p>', phi: U };
    var f = fattorizza(n), val = phi(n);
    h += '<h4>1 · Fattorizzo</h4><p class="esito">' + fmt(n) + ' = <b>' + f.map(function (x) { return potStr(x.p, x.k); }).join(' · ') + '</b></p>';
    if (f.length === 1 && f[0].k === 1) h += '<p>' + fmt(n) + ' è primo: φ(p) = p − 1.</p>';
    h += '<h4>2 · Formula del prodotto</h4>';
    h += '<p class="m">φ(N) = N · ∏ (1 − 1/p) = ' + fmt(n) + ' · ' + f.map(function (x) { return '(1 − 1/' + fmt(x.p) + ')'; }).join(' · ') + '</p>';
    h += '<p>oppure, fattore per fattore, φ(p<sup>k</sup>) = p<sup>k−1</sup>(p − 1):</p>';
    h += '<p class="m">φ(' + fmt(n) + ') = ' + f.map(function (x) {
      return x.k > 1 ? fmt(x.p) + (x.k > 2 ? '<sup>' + (x.k - 1) + '</sup>' : '') + '·' + fmt(x.p - U) : fmt(x.p - U);
    }).join(' · ') + ' = <b>' + fmt(val) + '</b></p>';
    h += '<p class="esito">φ(' + fmt(n) + ') = <b>' + fmt(val) + '</b></p>';
    if (n <= BigInt(200)) {
      var el = [];
      for (var i = U; i < n; i++) if (gcd(i, n) === U) el.push(fmt(i));
      h += '<h4>3 · Gli elementi di ℤ<sub>' + fmt(n) + '</sub><sup>×</sup></h4><p>Sono le classi [a] con MCD(a, ' + fmt(n) + ') = 1 (' + el.length + ' elementi):</p><p class="lista m">' + el.join(', ') + '</p>';
    }
    return { html: h, phi: val };
  });

  /* ---------- 7. Potenza modulare ---------- */
  function quadrati(a, e, n) {
    var bits = e.toString(2), righe = [], cur = mod(a, n), ris = U % n, scelte = [];
    for (var i = 0; i < bits.length; i++) {
      var usa = bits[bits.length - 1 - i] === '1';
      righe.push({ i: i, val: cur, usa: usa });
      if (usa) { ris = ris * cur % n; scelte.push(cur); }
      cur = cur * cur % n;
    }
    return { righe: righe, ris: ris, scelte: scelte, bits: bits };
  }
  function htmlQuadrati(a, e, n, Q) {
    var pot = [];
    Q.righe.forEach(function (r) { if (r.usa) pot.push(BigInt(2) ** BigInt(r.i)); });
    var h = '<p>Scrivo l’esponente in base 2: ' + fmt(e) + ' = ' + pot.reverse().map(fmt).join(' + ') + ' (' + Q.bits + '<sub>2</sub>).</p>';
    h += '<p>Calcolo i quadrati ripetuti: ogni riga è il quadrato della precedente, modulo ' + fmt(n) + '.</p>';
    h += '<div class="tsc"><table class="tpot"><thead><tr><th>potenza</th><th>valore mod ' + fmt(n) + '</th><th>serve?</th></tr></thead><tbody>';
    Q.righe.forEach(function (r) {
      h += '<tr' + (r.usa ? ' class="si"' : '') + '><td>' + fmt(a) + '<sup>' + fmt(BigInt(2) ** BigInt(r.i)) + '</sup></td><td>' + fmt(r.val) + '</td><td>' + (r.usa ? 'sì' : '—') + '</td></tr>';
    });
    h += '</tbody></table></div>';
    h += '<p>Moltiplico le righe che servono: <span class="m">' + (Q.scelte.length ? Q.scelte.map(fmt).join(' · ') : '1') + ' ≡ ' + fmt(Q.ris) + ' (mod ' + fmt(n) + ')</span></p>';
    return h;
  }
  function potenzaMod(a, k, n) { return powmod(BigInt(a), BigInt(k), BigInt(n)); }
  var potenza = prova(function (sa, sk, sn) {
    var a = intero(sa, 'la base a'), k = intero(sk, 'l’esponente k', { min: 0 }), n = intero(sn, 'il modulo N', { min: 2, max: '1000000000000' });
    var ar = mod(a, n), h = '', e = k;
    if (ar !== a) h += '<p>Riduco la base: ' + fmt(a) + ' ≡ ' + fmt(ar) + ' (mod ' + fmt(n) + ').</p>';
    var g = gcd(ar, n);
    if (k === Z) return { html: h + '<p class="esito">Ogni numero alla 0 fa 1: <b>' + fmt(U % n) + '</b>.</p>', valore: U % n };
    if (g === U) {
      var ph = phi(n);
      h += '<h4>1 · Riduco l’esponente con Eulero</h4><p>MCD(' + fmt(ar) + ', ' + fmt(n) + ') = 1, quindi vale il teorema di Eulero: ' + fmt(ar) + '<sup>φ(' + fmt(n) + ')</sup> ≡ 1 con φ(' + fmt(n) + ') = ' + fmt(ph) + '.</p>';
      e = k % ph;
      h += '<p class="m">' + fmt(k) + ' = ' + fmt(k / ph) + '·' + fmt(ph) + ' + ' + fmt(e) + ' &nbsp;⇒&nbsp; ' + fmt(ar) + '<sup>' + fmt(k) + '</sup> = (' + fmt(ar) + '<sup>' + fmt(ph) + '</sup>)<sup>' + fmt(k / ph) + '</sup>·' + fmt(ar) + '<sup>' + fmt(e) + '</sup> ≡ ' + fmt(ar) + '<sup>' + fmt(e) + '</sup> (mod ' + fmt(n) + ')</p>';
      if (e === Z) {
        h += '<p class="esito">' + fmt(a) + '<sup>' + fmt(k) + '</sup> ≡ <b>1</b> (mod ' + fmt(n) + ')</p>';
        return { html: h, valore: U % n };
      }
      h += '<h4>2 · Quadrati ripetuti</h4>';
    } else {
      h += '<div class="avviso"><b>Attenzione:</b> MCD(' + fmt(ar) + ', ' + fmt(n) + ') = ' + fmt(g) + ' ≠ 1, quindi <b>Eulero non si può usare</b>. Calcolo direttamente con i quadrati ripetuti.</div><h4>Quadrati ripetuti</h4>';
    }
    var Q = quadrati(ar, e, n);
    h += htmlQuadrati(ar, e, n, Q);
    h += '<p class="esito">' + fmt(a) + '<sup>' + fmt(k) + '</sup> mod ' + fmt(n) + ' = <b>' + fmt(Q.ris) + '</b></p>';
    var ver = powmod(ar, k, n);
    h += '<p class="check' + (ver === Q.ris ? '' : ' ko') + '">Controllo diretto: ' + fmt(ver) + (ver === Q.ris ? ' ✓' : ' ✗') + '</p>';
    return { html: h, valore: Q.ris };
  });

  /* ---------- 8. Periodo di [a] in ℤ_N^× ---------- */
  function divisori(n) {
    var piccoli = [], grandi = [];
    for (var d = U; d * d <= n; d++) if (n % d === Z) { piccoli.push(d); if (d * d !== n) grandi.unshift(n / d); }
    return piccoli.concat(grandi);
  }
  function periodo(a, n) {
    a = mod(BigInt(a), BigInt(n)); n = BigInt(n);
    if (gcd(a, n) !== U) return null;
    var ds = divisori(phi(n));
    for (var i = 0; i < ds.length; i++) if (powmod(a, ds[i], n) === U % n) return ds[i];
    return null;
  }
  var periodoStrumento = prova(function (sa, sn) {
    var a = intero(sa, 'a'), n = intero(sn, 'il modulo N', { min: 2, max: '10000000000' }), ar = mod(a, n), h = '';
    if (ar !== a) h += '<p>Riduco: ' + fmt(a) + ' ≡ ' + fmt(ar) + ' (mod ' + fmt(n) + ').</p>';
    var g = gcd(ar, n);
    if (g !== U) {
      h += '<p class="esito no">MCD(' + fmt(ar) + ', ' + fmt(n) + ') = ' + fmt(g) + ' ≠ 1: [' + fmt(ar) + '] <b>non sta in ℤ<sub>' + fmt(n) + '</sub><sup>×</sup></b>, quindi non ha periodo nel gruppo moltiplicativo.</p>';
      return { html: h, periodo: null };
    }
    var ph = phi(n), ds = divisori(ph), o = periodo(ar, n);
    h += '<h4>1 · Il periodo divide φ(N)</h4><p>φ(' + fmt(n) + ') = ' + fmt(ph) + '. Per Lagrange il periodo è un divisore di ' + fmt(ph) + ': ' + (ds.length <= 40 ? ds.map(fmt).join(', ') : ds.length + ' divisori') + '.</p>';
    h += '<h4>2 · Provo i divisori in ordine</h4><div class="tsc"><table class="tpot"><thead><tr><th>d</th><th>' + fmt(ar) + '<sup>d</sup> mod ' + fmt(n) + '</th></tr></thead><tbody>';
    for (var i = 0; i < ds.length; i++) {
      var v = powmod(ar, ds[i], n);
      h += '<tr' + (ds[i] === o ? ' class="si"' : '') + '><td>' + fmt(ds[i]) + '</td><td>' + fmt(v) + (ds[i] === o ? ' ← primo 1' : '') + '</td></tr>';
      if (ds[i] === o) break;
    }
    h += '</tbody></table></div>';
    h += '<p class="esito">Il periodo di [' + fmt(ar) + '] in ℤ<sub>' + fmt(n) + '</sub><sup>×</sup> è <b>' + fmt(o) + '</b>' + (o === ph ? ' = φ(N): [' + fmt(ar) + '] genera tutto il gruppo.' : '.') + '</p>';
    if (o <= BigInt(60)) {
      h += '<h4>Tutte le potenze</h4><div class="tsc"><table class="tpot riga"><tbody><tr><th>k</th>';
      var vals = [], c = U;
      for (var j = U; j <= o; j++) { c = c * ar % n; vals.push(c); h += '<td>' + j + '</td>'; }
      h += '</tr><tr><th>' + fmt(ar) + '<sup>k</sup></th>' + vals.map(function (x) { return '<td>' + fmt(x) + '</td>'; }).join('') + '</tr></tbody></table></div>';
      h += '<p>Il sottogruppo generato ha ' + fmt(o) + ' elementi: ⟨[' + fmt(ar) + ']⟩ = {' + vals.slice().sort(function (x, y) { return x < y ? -1 : 1; }).map(fmt).join(', ') + '}.</p>';
    }
    return { html: h, periodo: o };
  });

  /* ---------- 9. Permutazioni ---------- */
  /* Una permutazione è un array p con p[i] = immagine di i (indici da 1 a n; p[0] non usato). */
  function leggiPermutazione(testo, nTesto) {
    var t = String(testo || '').trim();
    if (!t) throw new Error('Scrivi la permutazione: un prodotto di cicli come «(1 3 5)(2 4)» oppure la riga delle immagini come «3 4 5 2 1».');
    var n = null;
    if (String(nTesto || '').trim()) n = Number(intero(nTesto, 'n', { min: 1, max: 60 }));
    if (/\(/.test(t)) {
      if (!/^[\s\d,()]+$/.test(t)) throw new Error('Nei cicli usa solo numeri, spazi, virgole e parentesi, per esempio «(1 3 5)(2 4)».');
      var gruppi = t.match(/\(([^()]*)\)/g), resto = t.replace(/\(([^()]*)\)/g, '').trim();
      if (!gruppi || resto) throw new Error('Controlla le parentesi: ogni ciclo va chiuso, per esempio «(1 3 5)(2 4)».');
      var cicli = gruppi.map(function (g) {
        var nums = g.slice(1, -1).split(/[\s,]+/).filter(Boolean).map(Number);
        if (!nums.length) throw new Error('C’è un ciclo vuoto «()».');
        var visti = {};
        nums.forEach(function (x) {
          if (x < 1) throw new Error('Gli elementi partono da 1.');
          if (visti[x]) throw new Error('Nel ciclo ' + g + ' il numero ' + x + ' compare due volte.');
          visti[x] = 1;
        });
        return nums;
      });
      var mx = Math.max.apply(null, cicli.map(function (c) { return Math.max.apply(null, c); }));
      if (n == null) n = mx;
      if (mx > n) throw new Error('Il numero ' + mx + ' non sta in S' + pedice(n) + ': aumenta n oppure controlla i cicli.');
      if (n > 60) throw new Error('Al massimo n = 60.');
      var p = identita(n);
      for (var i = cicli.length - 1; i >= 0; i--) p = componi(cicloInPerm(cicli[i], n), p); // da destra a sinistra
      return { p: p, n: n, cicli: cicli };
    }
    var im = t.split(/[\s,;]+/).filter(Boolean);
    if (!im.every(function (x) { return /^\d+$/.test(x); })) throw new Error('La riga delle immagini contiene solo numeri, per esempio «3 4 5 2 1».');
    im = im.map(Number);
    if (n != null && n !== im.length) throw new Error('Hai indicato n = ' + n + ' ma la riga ha ' + im.length + ' numeri.');
    n = im.length;
    if (n > 60) throw new Error('Al massimo n = 60.');
    var seen = {};
    im.forEach(function (x) {
      if (x < 1 || x > n) throw new Error('Nella riga delle immagini ci vanno i numeri da 1 a ' + n + ', ognuno una volta sola (trovato ' + x + ').');
      if (seen[x]) throw new Error('Il numero ' + x + ' compare due volte: non è una permutazione.');
      seen[x] = 1;
    });
    return { p: [0].concat(im), n: n, cicli: null };
  }
  function identita(n) { var p = [0]; for (var i = 1; i <= n; i++) p.push(i); return p; }
  function cicloInPerm(c, n) { var p = identita(n); for (var i = 0; i < c.length; i++) p[c[i]] = c[(i + 1) % c.length]; return p; }
  function componi(s, t) { var r = [0]; for (var i = 1; i < s.length; i++) r.push(s[t[i]]); return r; } // (s∘t)(i) = s(t(i))
  function cicliDisgiunti(p) {
    var n = p.length - 1, vis = {}, out = [];
    for (var i = 1; i <= n; i++) {
      if (vis[i]) continue;
      var c = [], j = i;
      while (!vis[j]) { vis[j] = 1; c.push(j); j = p[j]; }
      out.push(c);
    }
    return out; // con i punti fissi (cicli di lunghezza 1)
  }
  function scriviCicli(cs) {
    var veri = cs.filter(function (c) { return c.length > 1; });
    return veri.length ? veri.map(function (c) { return '(' + c.join(' ') + ')'; }).join('') : 'id';
  }
  function gcdN(a, b) { while (b) { var t = a % b; a = b; b = t; } return a; }
  function infoPermutazione(p) {
    var n = p.length - 1, cs = cicliDisgiunti(p);
    var lungh = cs.filter(function (c) { return c.length > 1; }).map(function (c) { return c.length; }).sort(function (a, b) { return b - a; });
    var per = lungh.reduce(function (m, l) { return m / gcdN(m, l) * l; }, 1);
    var scambi = lungh.reduce(function (s, l) { return s + l - 1; }, 0);
    return { n: n, cicli: cs, testo: scriviCicli(cs), tipo: lungh, periodo: per, scambi: scambi, pari: scambi % 2 === 0, inversa: inversa(p) };
  }
  function inversa(p) { var r = [0]; for (var i = 1; i < p.length; i++) r[p[i]] = i; return r; }
  function potenzaPerm(p, k) {
    var n = p.length - 1, per = infoPermutazione(p).periodo;
    k = ((k % per) + per) % per;
    var r = identita(n);
    for (var i = 0; i < k; i++) r = componi(p, r);
    return r;
  }
  function contaTipo(n, tipo) {
    n = Number(n);
    var somma = tipo.reduce(function (s, l) { return s + l; }, 0);
    if (somma > n) return null;
    var m = {};
    tipo.forEach(function (l) { m[l] = (m[l] || 0) + 1; });
    m[1] = (m[1] || 0) + (n - somma);
    var den = U;
    Object.keys(m).forEach(function (j) { den *= BigInt(j) ** BigInt(m[j]) * fatt(BigInt(m[j])); });
    return { valore: fatt(BigInt(n)) / den, m: m, den: den };
  }
  function pedice(n) { return String(n).replace(/\d/g, function (c) { return '₀₁₂₃₄₅₆₇₈₉'[c]; }); }
  function htmlConta(n, tipo) {
    var C = contaTipo(n, tipo);
    if (!C) return '';
    var parti = Object.keys(C.m).sort(function (a, b) { return b - a; }).filter(function (j) { return C.m[j] > 0; });
    var den = parti.map(function (j) { return j + (C.m[j] > 1 ? '<sup>' + C.m[j] + '</sup>' : '') + '·' + C.m[j] + '!'; }).join(' · ');
    return '<p class="m">' + n + '! / (' + den + ') = ' + fmt(fatt(BigInt(n))) + ' / ' + fmt(C.den) + ' = <b>' + fmt(C.valore) + '</b></p>' +
      '<p class="nota">Nel denominatore, per ogni lunghezza j: j<sup>m<sub>j</sub></sup>·m<sub>j</sub>!, dove m<sub>j</sub> è il numero di cicli lunghi j (contando anche i punti fissi, j = 1).</p>';
  }
  var permutazione = prova(function (testo, sn, sk) {
    var L = leggiPermutazione(testo, sn), p = L.p, n = L.n, I = infoPermutazione(p), h = '';
    h += '<p class="nota">Composizione <b>da destra a sinistra</b>, come nel Quaderno: in (1 2)(2 3) si applica prima (2 3).</p>';
    if (L.cicli && L.cicli.length > 1) {
      h += '<h4>1 · Seguo ogni numero da destra a sinistra</h4><ul class="segui">';
      for (var i = 1; i <= n; i++) {
        var cam = [i], x = i;
        for (var c = L.cicli.length - 1; c >= 0; c--) { x = cicloInPerm(L.cicli[c], n)[x]; cam.push(x); }
        var semplificato = cam.filter(function (v, k) { return k === 0 || v !== cam[k - 1]; });
        h += '<li><span class="m">' + i + ' ↦ ' + (semplificato.length > 1 ? semplificato.slice(1).join(' ↦ ') : i) + '</span></li>';
      }
      h += '</ul>';
    }
    h += '<h4>' + (L.cicli && L.cicli.length > 1 ? '2' : '1') + ' · Tabella a due righe</h4><div class="tsc"><table class="due"><tbody><tr>';
    for (i = 1; i <= n; i++) h += '<td>' + i + '</td>';
    h += '</tr><tr>';
    for (i = 1; i <= n; i++) h += '<td' + (p[i] === i ? ' class="fisso"' : '') + '>' + p[i] + '</td>';
    h += '</tr></tbody></table></div>';
    h += '<dl class="ris">';
    h += '<dt>Cicli disgiunti</dt><dd class="m"><b>σ = ' + I.testo + '</b></dd>';
    h += '<dt>Tipo</dt><dd>' + (I.tipo.length ? '(' + I.tipo.join(', ') + ')' : 'identità (nessun ciclo)') + ' <span class="nota">senza i punti fissi</span></dd>';
    h += '<dt>Periodo</dt><dd>' + (I.tipo.length > 1 ? 'mcm(' + I.tipo.join(', ') + ') = ' : I.tipo.length ? 'lunghezza del ciclo = ' : '') + '<b>' + I.periodo + '</b></dd>';
    h += '<dt>Parità</dt><dd>' + (I.tipo.length ? I.tipo.map(function (l) { return '(' + l + ' − 1)'; }).join(' + ') + ' = ' : '') + I.scambi + (I.scambi === 1 ? ' scambio' : ' scambi') + ' → <b>' + (I.pari ? 'pari' : 'dispari') + '</b> (segno ' + (I.pari ? '+1' : '−1') + ')</dd>';
    h += '<dt>Inversa</dt><dd class="m">σ<sup>−1</sup> = ' + scriviCicli(cicliDisgiunti(I.inversa)) + ' <span class="nota">(si leggono i cicli al contrario)</span></dd>';
    if (String(sk || '').trim()) {
      var k = Number(intero(sk, 'l’esponente k', { min: -1000000, max: 1000000 }));
      var r = ((k % I.periodo) + I.periodo) % I.periodo;
      var pk = potenzaPerm(p, k);
      h += '<dt>Potenza σ<sup>' + k + '</sup></dt><dd>' + (r !== k ? k + ' ≡ ' + r + ' (mod ' + I.periodo + '), quindi σ<sup>' + k + '</sup> = σ<sup>' + r + '</sup> = ' : '') + '<b class="m">' + scriviCicli(cicliDisgiunti(pk)) + '</b></dd>';
    }
    h += '</dl>';
    h += '<h4>Quante permutazioni di S' + pedice(n) + ' hanno questo tipo?</h4>' + htmlConta(n, I.tipo);
    return { html: h, cicli: I.testo, tipo: I.tipo, periodo: I.periodo, pari: I.pari, scambi: I.scambi };
  });
  var contaPerTipo = prova(function (sn, stipo) {
    var n = Number(intero(sn, 'n', { min: 1, max: 60 }));
    var t = String(stipo || '').replace(/[()\s]/g, ' ').trim();
    if (!t) throw new Error('Scrivi il tipo, cioè le lunghezze dei cicli, per esempio «3, 2, 2».');
    var tipo = t.split(/[\s,;]+/).filter(Boolean).map(function (x) {
      if (!/^\d+$/.test(x)) throw new Error('Il tipo contiene solo numeri, per esempio «3, 2, 2».');
      var v = Number(x); if (v < 2) throw new Error('Il tipo elenca cicli lunghi almeno 2 (i punti fissi non si scrivono).'); return v;
    }).sort(function (a, b) { return b - a; });
    var somma = tipo.reduce(function (s, l) { return s + l; }, 0);
    if (somma > n) throw new Error('I cicli di tipo (' + tipo.join(', ') + ') usano ' + somma + ' numeri, più di n = ' + n + '.');
    var C = contaTipo(n, tipo);
    var h = '<p>In S' + pedice(n) + ' il tipo (' + tipo.join(', ') + ') lascia ' + (n - somma) + (n - somma === 1 ? ' punto fisso.' : ' punti fissi.') + '</p>' + htmlConta(n, tipo);
    return { html: h, valore: C.valore };
  });

  /* ---------- 10. Combinatoria ---------- */
  var combinatoria = prova(function (cosa, sn, sk) {
    var h = '', v;
    if (cosa === 'anagrammi') {
      var parola = String(sn || '').trim().toUpperCase().replace(/\s+/g, '');
      if (!parola) throw new Error('Scrivi una parola.');
      if (parola.length > 60) throw new Error('Parola troppo lunga (massimo 60 lettere).');
      var conta = {}, ordine = [];
      Array.from(parola).forEach(function (c) { if (!conta[c]) { conta[c] = 0; ordine.push(c); } conta[c]++; });
      var rip = ordine.filter(function (c) { return conta[c] > 1; });
      var L = Array.from(parola).length, den = U;
      rip.forEach(function (c) { den *= fatt(BigInt(conta[c])); });
      v = fatt(BigInt(L)) / den;
      h += '<p>Lettere: ' + L + '. ' + (rip.length ? 'Ripetute: ' + rip.map(function (c) { return esc(c) + ' ×' + conta[c]; }).join(', ') + '.' : 'Nessuna lettera ripetuta.') + '</p>';
      h += '<p class="m">' + L + '! / ' + (rip.length ? '(' + rip.map(function (c) { return conta[c] + '!'; }).join('·') + ')' : '1') + ' = ' + fmt(fatt(BigInt(L))) + ' / ' + fmt(den) + '</p>';
      h += '<p class="esito">Anagrammi di ' + esc(parola) + ' = <b>' + fmt(v) + '</b></p>';
      return { html: h, valore: v };
    }
    var n = intero(sn, 'n', { min: 0, max: 5000 });
    if (cosa === 'fattoriale') {
      v = fatt(n);
      h += '<p class="m">' + fmt(n) + '! = ' + (n <= BigInt(12) && n > U ? Array.from({ length: Number(n) }, function (_, i) { return Number(n) - i; }).join('·') + ' = ' : '') + '<b>' + fmt(v) + '</b></p>';
      if (n === Z) h += '<p class="nota">Per convenzione 0! = 1.</p>';
      return { html: h, valore: v };
    }
    var k = intero(sk, 'k', { min: 0, max: 5000 });
    if (cosa === 'disposizioni') {
      if (k > n) return { html: '<p class="esito">k > n: non si possono scegliere ' + fmt(k) + ' oggetti diversi da ' + fmt(n) + '. <b>D = 0</b>.</p>', valore: Z };
      v = fatt(n) / fatt(n - k);
      var fattori = [];
      for (var i = Z; i < k && i < BigInt(10); i++) fattori.push(fmt(n - i));
      h += '<p class="m">D<sub>' + fmt(n) + ',' + fmt(k) + '</sub> = ' + fmt(n) + '! / (' + fmt(n) + ' − ' + fmt(k) + ')! = ' + (k <= BigInt(10) && k > Z ? fattori.join('·') + ' = ' : '') + '<b>' + fmt(v) + '</b></p>';
      h += '<p class="nota">Ordine conta, senza ripetizioni: k posti, ' + fmt(n) + ' scelte per il primo, ' + fmt(n - U) + ' per il secondo, …</p>';
    } else if (cosa === 'disposizioni-r') {
      v = n ** k;
      h += '<p class="m">D<sup>r</sup><sub>' + fmt(n) + ',' + fmt(k) + '</sub> = ' + fmt(n) + '<sup>' + fmt(k) + '</sup> = <b>' + fmt(v) + '</b></p>';
      h += '<p class="nota">Ordine conta, con ripetizioni: per ognuno dei ' + fmt(k) + ' posti ci sono ' + fmt(n) + ' scelte.</p>';
    } else if (cosa === 'combinazioni') {
      v = binom(n, k);
      h += '<p class="m">C<sub>' + fmt(n) + ',' + fmt(k) + '</sub> = (' + fmt(n) + ' su ' + fmt(k) + ') = ' + fmt(n) + '! / (' + fmt(k) + '!·' + fmt(n - k < Z ? Z : n - k) + '!) = <b>' + fmt(v) + '</b></p>';
      h += '<p class="nota">Ordine non conta, senza ripetizioni: sottoinsiemi di ' + fmt(k) + ' elementi.</p>';
    } else if (cosa === 'combinazioni-r') {
      if (n === Z) { v = k === Z ? U : Z; }
      else v = binom(n + k - U, k);
      h += '<p class="m">C<sup>r</sup><sub>' + fmt(n) + ',' + fmt(k) + '</sub> = (n + k − 1 su k) = (' + fmt(n + k - U) + ' su ' + fmt(k) + ') = (' + fmt(n + k - U) + ' su ' + fmt(n - U) + ') = <b>' + fmt(v) + '</b></p>';
      h += '<p class="nota">Ordine non conta, con ripetizioni: ' + fmt(k) + ' oggetti presi da ' + fmt(n) + ' tipi (stelle e barre: ' + fmt(k) + ' stelle e ' + fmt(n - U) + ' barre).</p>';
    } else throw new Error('Scegli che cosa calcolare.');
    return { html: h, valore: v };
  });

  /* ---------- 11. Basi numeriche ---------- */
  var CIFRE = '0123456789ABCDEF';
  var basi = prova(function (snum, sda, sa) {
    var da = Number(intero(sda, 'la base di partenza', { min: 2, max: 16 })), a = Number(intero(sa, 'la base di arrivo', { min: 2, max: 16 }));
    var t = String(snum || '').trim().toUpperCase().replace(/[\s ]/g, '');
    if (!t) throw new Error('Scrivi il numero da convertire.');
    if (t.length > 120) throw new Error('Numero troppo lungo.');
    var cifre = Array.from(t), h = '', val = Z;
    cifre.forEach(function (c) {
      var d = CIFRE.indexOf(c);
      if (d < 0 || d >= da) throw new Error('La cifra «' + c + '» non esiste in base ' + da + (da <= 10 ? ' (si usano le cifre da 0 a ' + (da - 1) + ').' : ' (si usano 0-9 e A-' + CIFRE[da - 1] + ').'));
      val = val * BigInt(da) + BigInt(d);
    });
    if (da !== 10) {
      h += '<h4>1 · Da base ' + da + ' a base 10</h4><p>Ogni cifra per la potenza della base, partendo da destra con esponente 0:</p><p class="m">' +
        cifre.map(function (c, i) { return CIFRE.indexOf(c) + '·' + da + '<sup>' + (cifre.length - 1 - i) + '</sup>'; }).join(' + ') + ' = <b>' + fmt(val) + '</b></p>';
    }
    if (a === 10) {
      h += '<p class="esito">' + esc(t) + '<sub>' + da + '</sub> = <b>' + val.toString() + '</b><sub>10</sub></p>';
      return { html: h, risultato: val.toString() };
    }
    h += '<h4>' + (da !== 10 ? '2' : '1') + ' · Divisioni successive per ' + a + '</h4><p>Divido per ' + a + ' finché il quoziente è 0. I resti, letti dal basso verso l’alto, sono le cifre.</p>';
    var righe = [], x = val, B = BigInt(a);
    if (x === Z) righe.push({ x: Z, q: Z, r: Z });
    while (x > Z) { righe.push({ x: x, q: x / B, r: x % B }); x = x / B; }
    h += '<div class="tsc"><table class="tdiv"><thead><tr><th>numero</th><th></th><th>quoziente</th><th>resto</th></tr></thead><tbody>' +
      righe.map(function (r) { return '<tr><td>' + fmt(r.x) + '</td><td>: ' + a + ' =</td><td>' + fmt(r.q) + '</td><td class="resto">' + CIFRE[Number(r.r)] + '</td></tr>'; }).join('') + '</tbody></table></div>';
    var ris = righe.map(function (r) { return CIFRE[Number(r.r)]; }).reverse().join('');
    h += '<p class="esito">' + esc(t) + '<sub>' + da + '</sub> = <b>' + ris + '</b><sub>' + a + '</sub></p>';
    return { html: h, risultato: ris };
  });

  var API = {
    gcd: gcd, lcm: lcm, egcd: egcd, inverso: inverso, congruenza: congruenza, phi: phi, fattorizza: fattorizza,
    potenzaMod: potenzaMod, periodo: periodo, binom: binom, fatt: fatt,
    leggiPermutazione: leggiPermutazione, infoPermutazione: infoPermutazione, potenzaPerm: potenzaPerm, contaTipo: contaTipo, scriviCicli: scriviCicli, cicliDisgiunti: cicliDisgiunti,
    strumenti: {
      mcd: mcd, diofantea: diofantea, inverso: inversoMod, congruenza: congruenzaLineare, sistema: sistema, phi: phiStrumento,
      potenza: potenza, periodo: periodoStrumento, permutazione: permutazione, contaTipo: contaPerTipo, combinatoria: combinatoria, basi: basi
    }
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = API;
  else radice.Strumenti = API;
})(this);
