/* ---------- Simulazione dell'esame vero (solo negli spazi che la configurano in spazio.json, campo "esame") ----------
   Inserita da pubblica_quaderno.py dentro lo script della homepage dello spazio, al posto di ESAME_CONF c'è la configurazione:
   { nome, materie[], minuti, minutiExtra, punti, soglia, massimo, gruppi: [{ nome, da: ["slug:capN"], per }], escludi: [id] }
   Le risposte si possono cambiare fino alla consegna; la prova in corso resta nel dispositivo e il tempo continua a scorrere. */
const ESAME = /*ESAME_CONF*/null;
const ES_KEY = LS_KEY + '-esame-incorso', ES_VISTI = LS_KEY + '-esame-visti'; // LS_KEY è diversa per ogni utente
let E = null, esTimer = null;
const esLeggi = (k, d) => { try { return JSON.parse(localStorage.getItem(k) || 'null') || d; } catch (e) { return d; } };
const esScrivi = (k, v) => { try { v === null ? localStorage.removeItem(k) : localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
const esTempo = s => { s = Math.max(0, s); return pad(Math.floor(s / 60)) + ':' + pad(s % 60); };
const esResta = e => Math.ceil((e.fine - Date.now()) / 1000);
const esTot = () => ESAME.gruppi.reduce((t, g) => t + g.da.length * g.per, 0);
function esPesca() { // «per» domande da ogni capitolo del gruppo: prima quelle uscite meno volte nelle simulazioni precedenti
  const visti = esLeggi(ES_VISTI, {}), no = new Set(ESAME.escludi || []), out = [];
  ESAME.gruppi.forEach((g, gi) => g.da.forEach(cap => {
    const pool = shuffle(DATA.quiz.filter(q => (q.args || [])[0] === cap && !no.has(q.id)));
    pool.sort((a, b) => (visti[a.id] || 0) - (visti[b.id] || 0));
    pool.slice(0, g.per).forEach(q => out.push(Object.assign(prepare(q), { g: gi })));
  }));
  out.forEach(q => { visti[q.id] = (visti[q.id] || 0) + 1; });
  esScrivi(ES_VISTI, visti);
  return shuffle(out);
}
function esCarta() {
  let c = $('#es-card');
  if (!c) { c = document.createElement('div'); c.id = 'es-card'; c.className = 'card es-card'; $('#mat-pick').after(c); }
  const si = ESAME.materie.includes(QM); c.hidden = !si;
  $('#pr-exam .pr-t').textContent = si ? 'Prova breve' : "Come all'esame";
  if (!si) return;
  const s = esLeggi(ES_KEY, null), n = esTot();
  const quote = `<details class="es-quote"><summary>Che cosa c'è dentro</summary><ul>${ESAME.gruppi.map(g => `<li><b>${g.da.length * g.per}</b><span>${esc(g.nome)}</span></li>`).join('')}</ul></details>`;
  if (s) {
    const r = esResta(s), fatte = s.r.filter(x => x).length;
    c.innerHTML = `<h2>Hai una simulazione in corso</h2><p>${fatte === 1 ? '1 risposta' : fatte + ' risposte'} su ${s.list.length}. ${r > 0 ? `Restano <b>${Math.ceil(r / 60)} minuti</b>: il tempo continua anche se chiudi la pagina.` : 'Il tempo è finito.'}</p>
      <div class="row"><button class="btn" id="es-go">${r > 0 ? 'Riprendi' : 'Vedi il risultato'}</button><button class="btn ghost" id="es-via">Annulla la prova</button></div>`;
    $('#es-go').addEventListener('click', () => esApri(s));
    $('#es-via').addEventListener('click', () => { esScrivi(ES_KEY, null); esCarta(); });
    return;
  }
  c.innerHTML = `<h2>Simulazione dell'esame</h2><p><b>${n} domande</b> dal libro e dal corso, con le regole dello scritto vero. Si passa con <b>${ESAME.soglia} giuste</b>. Gli errori non tolgono punti.</p>${quote}
    <div class="row"><button class="btn" id="es-a">Inizia: ${ESAME.minuti} minuti</button>${ESAME.minutiExtra ? `<button class="btn soft" id="es-b">Con tempo in più: ${ESAME.minutiExtra} minuti</button>` : ''}</div>`;
  const via = m => { const list = esPesca(); esApri({ list, r: list.map(() => 0), f: list.map(() => 0), i: 0, t0: Date.now(), fine: Date.now() + m * 60000 }); };
  $('#es-a').addEventListener('click', () => via(ESAME.minuti));
  if ($('#es-b')) $('#es-b').addEventListener('click', () => via(ESAME.minutiExtra));
}
function esApri(s) {
  E = s; esScrivi(ES_KEY, E); clearInterval(timer);
  if (esResta(E) <= 0) { $('#quiz-setup').hidden = true; $('#quiz-run').hidden = false; esConsegna(); return; }
  $('#quiz-setup').hidden = true; $('#quiz-run').hidden = false;
  $('#quiz-run').innerHTML = `<div class="card qcard es"><div class="es-top"><span class="q-count" id="es-count"></span><span class="es-time" id="es-time" role="timer" aria-label="Tempo rimasto"></span></div>
    <div class="q-in"><div id="es-body"></div>
    <div class="es-nav"><button class="btn soft" id="es-prev">Indietro</button><button class="btn" id="es-next">Avanti</button></div>
    <div class="es-nav2"><button class="btn ghost" id="es-flag" aria-pressed="false">Segna per dopo</button><button class="btn ghost" id="es-esci">Esci</button></div>
    <details class="es-mappa" id="es-mappa"><summary>Tutte le domande <span id="es-fatte"></span></summary><div class="es-grid" id="es-grid"></div>
    <p class="hint">Piena: hai risposto. Bordo arancione: segnata per dopo.</p></details>
    <div id="es-fine"></div></div></div>`;
  $('#es-prev').addEventListener('click', () => esVai(E.i - 1));
  $('#es-next').addEventListener('click', () => E.i + 1 < E.list.length ? esVai(E.i + 1) : esChiedi());
  $('#es-flag').addEventListener('click', () => { E.f[E.i] = E.f[E.i] ? 0 : 1; esScrivi(ES_KEY, E); esStato(); });
  $('#es-esci').addEventListener('click', () => { clearInterval(esTimer); E = null; $('#quiz-run').hidden = true; $('#quiz-run').innerHTML = ''; $('#quiz-setup').hidden = false; setupQuiz(); });
  $('#es-grid').innerHTML = E.list.map((q, k) => `<button type="button" data-k="${k}">${k + 1}</button>`).join('');
  $$('#es-grid button').forEach(b => b.addEventListener('click', () => esVai(+b.dataset.k)));
  const hd = document.querySelector('header'); if (hd && /sticky|fixed/.test(getComputedStyle(hd).position)) $('.es-top').style.setProperty('--es-top', hd.offsetHeight + 'px');
  clearInterval(esTimer); esTimer = setInterval(esTick, 1000);
  esVai(E.i);
}
function esTick() {
  const el = $('#es-time'); if (!E || !el) { clearInterval(esTimer); E = null; return; }
  const r = esResta(E); if (r <= 0) { esConsegna(); toast('Tempo finito: prova consegnata'); return; }
  el.textContent = esTempo(r); el.classList.toggle('low', r < 300);
}
function esVai(i) {
  if (!E || i < 0 || i >= E.list.length) return;
  E.i = i; esScrivi(ES_KEY, E); const q = E.list[i];
  $('#es-fine').innerHTML = '';
  $('#es-body').innerHTML = `<div class="q-slide"><div class="q-text">${fmt(q.q)}</div>${figs(q.img)}<div class="opts" role="radiogroup" aria-label="Risposte">${q.o.map((o, k) => `<button class="opt" role="radio" data-k="${k + 1}"><span class="n">${k + 1}</span><span>${tx(o)}</span></button>`).join('')}</div></div>`;
  $$('#es-body .opt').forEach(b => b.addEventListener('click', () => esRisp(+b.dataset.k)));
  esStato(); esTick();
  const r = $('#quiz-run').getBoundingClientRect(); if (r.top < 0) window.scrollTo({ top: window.scrollY + r.top - 80, behavior: 'auto' });
}
function esRisp(k) { E.r[E.i] = E.r[E.i] === k ? 0 : k; esScrivi(ES_KEY, E); esStato(); } // ritoccare la stessa risposta la toglie
function esStato() {
  const n = E.list.length, fatte = E.r.filter(x => x).length;
  $('#es-count').textContent = `Domanda ${E.i + 1} di ${n}`; $('#es-fatte').textContent = `(${fatte} su ${n} con risposta)`;
  $$('#es-body .opt').forEach(b => { const s = +b.dataset.k === E.r[E.i]; b.classList.toggle('sel', s); b.setAttribute('aria-checked', String(s)); });
  $('#es-prev').disabled = E.i === 0; $('#es-next').textContent = E.i + 1 < n ? 'Avanti' : 'Consegna';
  const fl = $('#es-flag'); fl.setAttribute('aria-pressed', String(!!E.f[E.i])); fl.textContent = E.f[E.i] ? 'Togli il segno' : 'Segna per dopo';
  $$('#es-grid button').forEach((b, k) => { b.className = (E.r[k] ? 'si' : '') + (E.f[k] ? ' fl' : '') + (k === E.i ? ' ora' : ''); b.setAttribute('aria-label', `Domanda ${k + 1}${E.r[k] ? ', con risposta' : ', senza risposta'}${E.f[k] ? ', segnata per dopo' : ''}`); });
}
function esChiedi() {
  const v = E.r.map((x, k) => x ? -1 : k).filter(k => k >= 0), s = E.f.filter(x => x).length;
  $('#es-fine').innerHTML = `<div class="note ${v.length ? 'warn' : ''}"><p><strong>${v.length ? `${v.length === 1 ? 'Una domanda è' : v.length + ' domande sono'} senza risposta.` : 'Hai risposto a tutto.'}</strong> ${v.length ? 'Gli errori non tolgono punti: conviene rispondere sempre.' : ''} ${s ? `${s === 1 ? 'Una è segnata' : s + ' sono segnate'} per dopo.` : ''} Dopo la consegna non si cambia più niente.</p>
    <div class="row">${v.length ? '<button class="btn" id="es-vuota">Vai alla prima vuota</button>' : ''}<button class="btn ${v.length ? 'ghost' : ''}" id="es-ok">Consegna la prova</button></div></div>`;
  if (v.length) $('#es-vuota').addEventListener('click', () => esVai(v[0]));
  $('#es-ok').addEventListener('click', esConsegna);
  $('#es-fine').scrollIntoView({ block: 'nearest' });
}
function esConsegna() {
  if (!E) return; clearInterval(esTimer); const e = E; E = null; esScrivi(ES_KEY, null);
  const n = e.list.length, sec = Math.max(0, Math.round((Math.min(Date.now(), e.fine) - e.t0) / 1000)), errate = [], gr = ESAME.gruppi.map(g => ({ nome: g.nome, ok: 0, n: 0 }));
  let ok = 0;
  e.list.forEach((q, k) => {
    const giusta = e.r[k] === q.a; gr[q.g].n++; if (giusta) { ok++; gr[q.g].ok++; } else errate.push([q, e.r[k]]);
    bumpTheme(q.theme, giusta);
    const s = S.qs[q.id] || { box: 0, wrong: 0 };
    if (giusta) { s.box = Math.min(s.box + 1, 4); s.due = addDays(todayStr(), capInterval([1, 3, 7, 14, 30][s.box], q.m)); } else { s.box = 0; s.wrong = (s.wrong || 0) + 1; s.due = todayStr(); }
    S.qs[q.id] = s;
  });
  S.hist.push({ date: todayStr(), score: ok, n, topic: "Simulazione dell'esame" }); S.hist = S.hist.slice(-30); mark(); save();
  const voto = Math.ceil(ok * ESAME.punti), passa = ok >= ESAME.soglia, vuote = e.r.filter(x => !x).length;
  const msg = passa ? (ok >= ESAME.soglia + 8 ? 'Superato con margine.' : 'Superato, ma con poco margine: punta a qualche risposta in più.') : `Non superato: ${ESAME.soglia - ok === 1 ? 'manca 1 risposta giusta' : 'mancano ' + (ESAME.soglia - ok) + ' risposte giuste'}.`;
  $('#quiz-run').innerHTML = `<div class="card result" aria-live="polite">
    ${ring(ok / n, 176, 14, { cls: passa ? 'ok' : 'low', label: `${ok} giuste su ${n}, voto ${voto} su 30`, center: `<b>${voto}</b><span>su 30</span>` })}
    <p class="res-msg">${msg}</p><p class="res-sub">${ok} giuste su ${n} · massimo dello scritto ${ESAME.massimo} · ${Math.floor(sec / 60)} minuti${vuote ? ` · ${vuote} senza risposta` : ''}</p>
    <div class="es-aree"><h3>Dove sei forte e dove no</h3>${gr.map(g => `<div class="es-area"><span>${esc(g.nome)}</span><b>${g.ok}/${g.n}</b><i style="--w:${g.n ? Math.round(100 * g.ok / g.n) : 0}%" class="${g.ok / g.n >= .65 ? 'ok' : 'ko'}"></i></div>`).join('')}</div>
    <div class="res-actions">${errate.length ? '<button class="btn soft" id="es-redo">Rifai solo gli errori</button>' : ''}<button class="btn" id="es-chiudi">Torna ai quiz</button></div>
    ${errate.length ? '<div class="review"><h3>Da rivedere</h3>' + errate.map(([q, r]) => `<details class="rev"><summary><span>${tx(String(q.q).split('\n')[0].replace(/\*\*/g, ''))}</span></summary><div class="rev-in"><div class="q-text" style="font-size:1rem">${fmt(q.q)}</div>${figs(q.img)}<div class="note bad"><strong>${r ? 'Hai risposto:' : 'Senza risposta.'}</strong> ${r ? tx(q.o[r - 1]) : ''}</div><div class="note ok"><strong>Risposta giusta:</strong> ${tx(q.o[q.a - 1])}</div><p>${tx(q.s)}</p>${chapterHint(q.theme, q.m)}</div></details>`).join('') + '</div>' : ''}</div>`;
  animateRings($('#quiz-run'));
  $('#es-chiudi').addEventListener('click', () => { $('#quiz-run').hidden = true; $('#quiz-setup').hidden = false; setupQuiz(); });
  if ($('#es-redo')) $('#es-redo').addEventListener('click', () => startQuiz(false, { list: errate.map(x => x[0]), label: 'errori della simulazione', fb: true }));
  $('#es-chiudi').focus({ preventScroll: true }); window.scrollTo({ top: 0, behavior: 'auto' });
}
if (ESAME) {
  const setupBase = setupQuiz; setupQuiz = function () { setupBase(); esCarta(); };
  document.addEventListener('keydown', ev => {
    if (!E || !$('#es-body') || $('#quiz-run').hidden || $('#tab-quiz').hidden || ev.ctrlKey || ev.metaKey || ev.altKey) return;
    if (/^[1-9]$/.test(ev.key) && +ev.key <= E.list[E.i].o.length) { esRisp(+ev.key); ev.preventDefault(); }
    else if (ev.key === 'ArrowRight') esVai(E.i + 1); else if (ev.key === 'ArrowLeft') esVai(E.i - 1);
  });
  const st = document.createElement('style'); st.textContent = `
.es-card{display:grid;gap:12px;border-left:5px solid var(--accent)}.es-card[hidden]{display:none}.es-card h2{margin:0;font-size:1.3rem}.es-card p{margin:0}.es-card .row,#es-fine .row{display:flex;flex-wrap:wrap;gap:10px}
.es-quote summary,.es-mappa summary{cursor:pointer;min-height:44px;display:flex;align-items:center;gap:6px;color:var(--accent);font-weight:600}.es-quote ul{margin:0;padding:0;list-style:none;display:grid;gap:4px}.es-quote li{display:grid;grid-template-columns:3ch 1fr}.es-quote b{font-family:var(--font-mono)}
.es-top{position:sticky;top:var(--es-top,0px);z-index:3;display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px 20px;background:var(--surface);border-bottom:1px solid var(--line)}.qcard.es{overflow:visible}.es-time{font:700 1.25rem var(--font-mono)}.es-time.low{color:var(--red)}
.es-nav{display:grid;grid-template-columns:1fr 2fr;gap:10px}.es-nav2{display:flex;justify-content:space-between;gap:10px}
.es-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(44px,1fr));gap:6px}.es-grid button{appearance:none;min-height:44px;border:1.5px solid var(--line);border-radius:10px;background:var(--surface);color:var(--ink);font:600 .95rem var(--font-mono);cursor:pointer}.es-grid .si{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}.es-grid .fl{border:3px solid var(--orange)}.es-grid .ora{outline:3px solid var(--ink);outline-offset:1px}
.es-aree{width:100%;display:grid;gap:10px;text-align:left}.es-aree h3{font-size:1.15rem;margin:0}.es-area{display:grid;grid-template-columns:1fr auto;gap:4px 12px}.es-area b{font-family:var(--font-mono)}.es-area i{grid-column:1/-1;height:8px;border-radius:4px;background:linear-gradient(var(--c),var(--c)) 0/var(--w) 100% no-repeat var(--surface-2)}.es-area .ok{--c:var(--green)}.es-area .ko{--c:var(--orange)}`;
  document.head.appendChild(st);
}
