import requests, json, os, re, datetime
os.makedirs("probe/out", exist_ok=True)
H = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36",
     "Accept-Language": "tr-TR,tr;q=0.9"}
def save(name, r=None, err=None, n=200000):
    with open(f"probe/out/{name}.txt", "w", encoding="utf-8") as f:
        if err: f.write("ERR " + repr(err)); return
        f.write(f"STATUS {r.status_code}\nURL {r.url}\nCT {r.headers.get('content-type')}\n\n")
        f.write(r.text[:n])
def get(name, url, **kw):
    try: save(name, requests.get(url, headers=H, timeout=30, **kw))
    except Exception as e: save(name, err=e)
get("kk_home", "https://kariyerkapisi.cbiko.gov.tr/")
get("kk_isealim", "https://isealimkariyerkapisi.cbiko.gov.tr/")
get("ilan_home", "https://www.ilan.gov.tr/")
try:
    r = requests.post("https://www.ilan.gov.tr/api/api/services/app/Ad/AdsByFilter",
        headers={**H, "Content-Type": "application/json", "Origin": "https://www.ilan.gov.tr", "Referer": "https://www.ilan.gov.tr/ilan/tum-ilanlar"},
        json={"keys": {"ats": [5]}, "skipCount": 0, "maxResultCount": 50}, timeout=30)
    save("ilan_personel", r)
    ads = r.json()["result"]["ads"]
    if ads:
        d = requests.get("https://www.ilan.gov.tr/api/api/services/app/AdDetail/GetAdDetail", params={"id": ads[0]["id"]}, headers=H, timeout=30)
        save("ilan_detail", d)
except Exception as e: save("ilan_personel", err=e)
t = datetime.date.today()
get("rg_home", "https://www.resmigazete.gov.tr/")
get("rg_ilan", f"https://www.resmigazete.gov.tr/ilanlar/eskiilanlar/{t:%Y}/{t:%m}/{t:%Y%m%d}-4.htm")
get("osym_home", "https://www.osym.gov.tr/")
get("iskur_home", "https://esube.iskur.gov.tr/Istihdam/AcikIsIlanAra.aspx")
get("iskur_www", "https://www.iskur.gov.tr/")
