import requests, json, os, re
os.makedirs("probe/out2", exist_ok=True)
H = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
     "Accept-Language": "tr-TR,tr;q=0.9"}
def save(name, r=None, err=None, n=300000):
    with open(f"probe/out2/{name}.txt", "w", encoding="utf-8") as f:
        if err is not None: f.write("ERR " + repr(err)); return
        f.write(f"STATUS {r.status_code}\nURL {r.url}\nCT {r.headers.get('content-type')}\n\n")
        f.write(r.text[:n])
def get(name, url, **kw):
    try:
        r = requests.get(url, headers=H, timeout=30, **kw); save(name, r); return r
    except Exception as e: save(name, err=e)
for i, body in enumerate([{"keys": {"ats": [5]}, "skipCount": 0, "maxResultCount": 20},
                          {"keys": {"ats": ["5"]}, "skipCount": 0, "maxResultCount": 20}]):
    try:
        r = requests.post("https://www.ilan.gov.tr/api/api/services/app/Ad/AdsByFilter",
            headers={**H, "Accept": "text/plain", "Content-Type": "application/json-patch+json",
                     "Origin": "https://www.ilan.gov.tr", "Referer": "https://www.ilan.gov.tr/ilan/tum-ilanlar"},
            data=json.dumps(body), timeout=30)
        save(f"ilan_api{i}", r)
    except Exception as e: save(f"ilan_api{i}", err=e)
js = get("ilan_mainjs", "https://www.ilan.gov.tr/main-es2015.cbf38031e623f595be7a.js", )
if js is not None:
    with open("probe/out2/ilan_endpoints.txt","w") as f:
        f.write("\n".join(sorted(set(re.findall(r'["\'`][^"\'`]*services/app/[^"\'`]*["\'`]', js.text)))))
    os.remove("probe/out2/ilan_mainjs.txt")
for name, u in [("kk_gov", "https://kariyerkapisi.gov.tr/"), ("kk_isealim_gov", "https://isealim.kariyerkapisi.gov.tr/"),
                ("kk_www", "https://www.kariyerkapisi.gov.tr/"), ("sbb_kamuilan", "https://kamuilan.sbb.gov.tr/"),
                ("osym_duyuru", "https://www.osym.gov.tr/TR,8789/duyurular.html")]:
    get(name, u)
# r3
