# Quarterly averages of daily closes in 2026: TTF=F (EUR/MWh, front month) and BZ=F (USD/bbl, front month), Yahoo chart API
import json, urllib.request, datetime as dt
for s in ("TTF=F", "BZ=F"):
    url = "https://query1.finance.yahoo.com/v8/finance/chart/" + urllib.request.quote(s) + "?period1=1767225600&period2=1764374400&interval=1d"
    url = "https://query1.finance.yahoo.com/v8/finance/chart/" + urllib.request.quote(s) + "?range=1y&interval=1d"
    d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60))
    r = d["chart"]["result"][0]
    rows = [(dt.datetime.fromtimestamp(t, dt.timezone.utc).date(), c) for t, c in zip(r["timestamp"], r["indicators"]["quote"][0]["close"]) if c is not None]
    q = {}
    for day, c in rows:
        if day.year == 2026: q.setdefault((day.month-1)//3+1, []).append(c)
    print(s, {k: (round(sum(v)/len(v), 2), len(v)) for k, v in sorted(q.items())}, "first", rows[0], "last", rows[-1])
    m = {}
    for day, c in rows:
        if day.year == 2026: m.setdefault(day.month, []).append(c)
    print("  months:", {k: round(sum(v)/len(v), 1) for k, v in sorted(m.items())})
