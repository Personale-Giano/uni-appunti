import sys, os, urllib.request, concurrent.futures as cf, time

LISTA, DEST = sys.argv[1], sys.argv[2]
UA = {"User-Agent": "Mozilla/5.0"}
NCONN = 16
CHUNK = 4 * 1024 * 1024


def get(url, rng=None, timeout=60):
    h = dict(UA)
    if rng:
        h["Range"] = rng
    return urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=timeout)


def dimensione(url):
    with get(url, "bytes=0-0") as r:
        cr = r.headers.get("Content-Range")
        if r.status == 206 and cr:
            return int(cr.split("/")[-1])
    return None


def pezzo(url, a, b, path):
    for tent in range(8):
        try:
            with get(url, f"bytes={a}-{b}", timeout=120) as r:
                data = r.read()
            if len(data) != b - a + 1:
                raise IOError("corto")
            with open(path, "r+b") as f:
                f.seek(a)
                f.write(data)
            return len(data)
        except Exception as e:
            time.sleep(2 + tent * 2)
    raise RuntimeError(f"pezzo {a}-{b} fallito")


for riga in open(LISTA, encoding="utf8"):
    riga = riga.strip()
    if not riga:
        continue
    nome, url = riga.split("\t", 1)
    out = os.path.join(DEST, nome)
    if os.path.exists(out) and os.path.getsize(out) > 1_000_000:
        print("già presente", nome, flush=True)
        continue
    t0 = time.time()
    tot = dimensione(url)
    tmp = out + ".part"
    if tot is None:
        with get(url, timeout=600) as r, open(tmp, "wb") as f:
            while True:
                b = r.read(1 << 20)
                if not b:
                    break
                f.write(b)
    else:
        with open(tmp, "wb") as f:
            f.truncate(tot)
        rng = [(a, min(a + CHUNK, tot) - 1) for a in range(0, tot, CHUNK)]
        with cf.ThreadPoolExecutor(NCONN) as ex:
            list(ex.map(lambda ab: pezzo(url, ab[0], ab[1], tmp), rng))
    os.replace(tmp, out)
    mb = os.path.getsize(out) / 1e6
    print(f"{nome}: {mb:.0f} MB in {time.time()-t0:.0f}s", flush=True)
print("FINE", flush=True)
