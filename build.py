"""Собирает index.html для SKY EXPORT Mini App из cars.json + template.html.
Запуск: python3 -I build.py"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
RATES = {
    "date": "25.11.2026",
    "eur": 89.8818,
    "cny": 12.2767,
    "krw1": 0.0610177,
    "jpy1": 0.517095,
    "korea": 63.3,
    "japan": 54.2,
}

d = json.load(open(os.path.join(HERE, "cars.json"), encoding="utf-8"))
photos_dir = os.path.join(HERE, "photos")

def collect_photos(model):
    candidates = [f"{model}.jpg"] + [f"{model}_{k}.jpg" for k in range(1, 10)]
    found = []
    for name in candidates:
        fp = os.path.join(photos_dir, name)
        if os.path.exists(fp):
            found.append((name, os.path.getsize(fp)))
    # Если первая картинка — мелкая превьюшка (<25 КБ), а есть полноразмерные фото, ставим крупную первой
    large = [name for name, sz in found if sz >= 25000]
    if large and found and found[0][1] < 25000:
        ordered = large + [name for name, sz in found if sz < 25000]
    else:
        ordered = [name for name, _ in found]
    return ["photos/" + n for n in ordered]

cars = []
for c in d["cars"]:
    ph = collect_photos(c["model"])
    if not ph:
        print("ВНИМАНИЕ: нет фото для", c["model"])
        continue
    name = c["name"]
    brand = "Mercedes-Benz" if name.startswith("Mercedes") else name.split()[0]
    eng = c["engine"].lower()
    fuel = "ev" if "электро" in eng else "hybrid" if "гибрид" in eng else "diesel" if "дизель" in eng else "petrol"
    cars.append({**c, "brand": brand, "fuel": fuel, "photos": ph})

data = {
    "checked": d["checked"],
    "rates": RATES,
    "cars": cars,
    "cases": d["cases"],
    "sold": d.get("sold", []),
}

tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
out = tpl.replace("/*DATA*/null", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(out)
print(f"Собрано: {len(cars)} машин, {sum(len(c['photos']) for c in cars)} фото, {len(d['cases'])} кейсов -> index.html")
