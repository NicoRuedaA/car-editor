#!/usr/bin/env python3
"""Escribe docs/vehiculos.md, la lista de todos los vehículos, con lo que dice la ficha de cada uno.

    python3 tools/lista.py

Solo entran los que están en git: los que cada uno añade a `listos/` no salen.
"""
import subprocess, tomllib, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/vehiculos.md"

# Cada vehículo va al primer apartado que encaja: por sus etiquetas o por cómo se conduce.
SECTIONS = [
    ("Policía", {"policia"}, set()),
    ("Ambulancias, bomberos y emergencias", {"ambulancia", "bomberos", "emergencias", "ume"}, set()),
    ("Militares", {"militar"}, set()),
    ("Aeropuerto", {"aeropuerto"}, set()),
    ("Campo y monte", {"agricola", "forestal"}, set()),
    ("Obra y mina", {"obra", "mina"}, set()),
    ("Autobuses", {"autobus"}, set()),
    ("Taxis", {"taxi"}, set()),
    ("Campers y autocaravanas", {"camper"}, set()),
    ("Motos, bicicletas y patinetes", set(), {"patinete"}),
    ("Con remolque", {"remolque", "trailer"}, set()),
    ("Camiones, furgonetas y servicios", {"trabajo"}, {"camion"}),
    ("Deportivos", set(), {"deportivo"}),
    ("Clásicos", {"historico", "viejo"}, set()),
    ("Todoterrenos, camionetas y furgonetas", set(), {"todoterreno"}),
    ("Turismos", set(), {"berlina", "utilitario"}),
]
AUTHORS = {"@NecesitaTu": "[@NecesitaTu](https://x.com/NecesitaTu)", "Cdevida": "[Cdevida](https://github.com/Cdevida/vehiculos-3D-espa-a)"}
SOURCES = ("Vehículos 3D de España, https://github.com/Cdevida/vehiculos-3D-espa-a, ", "Colección «Coches 3D», ")


def order(name):
    return unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()


def cell(text):
    return text.replace("|", "\\|")


def section(car):
    tags = set(car["etiquetas"])
    return next(name for name, any_tag, drives in SECTIONS if tags & any_tag or car["conduce_como"] in drives)


def main():
    tracked = subprocess.run(["git", "ls-files", "-z", "--", "listos/*/ficha.toml"], cwd=ROOT, check=True, capture_output=True, text=True).stdout
    groups = {name: [] for name, *_ in SECTIONS}
    count = dict.fromkeys(AUTHORS, 0)
    for path in filter(None, tracked.split("\0")):
        car = tomllib.loads((ROOT / path).read_text())
        author = next(a for a in AUTHORS if car["autor"].startswith(a))
        count[author] += 1
        model = car["procedencia"]
        for source in SOURCES:
            model = model.removeprefix(source)
        groups[section(car)].append((car["nombre"], Path(path).parent.name, model, author))
    groups = {name: sorted(cars, key=lambda c: order(c[0])) for name, cars in groups.items() if cars}

    total = sum(count.values())
    out = ["# Lista de vehículos", "",
           f"Los {total} que trae car-editor. Pulsa en un nombre para ver su foto. La carpeta es la de `listos/`.", "",
           f"- **{count['@NecesitaTu']} son de {AUTHORS['@NecesitaTu']}**, publicados aquí con su permiso. No llevan licencia libre: para usarlos en otro sitio hay que pedírselo.",
           f"- **{count['Cdevida']} son de {AUTHORS['Cdevida']}**, con licencia CC BY 4.0.", "",
           "Esta lista la escribe `python3 tools/lista.py` con las fichas: no se cambia a mano.", "",
           "| Apartado | Cuántos |", "| :--- | ---: |"]
    for name, cars in groups.items():
        anchor = name.lower().replace(",", "").replace(" ", "-")
        out.append(f"| [{name}](#{anchor}) | {len(cars)} |")
    for name, cars in groups.items():
        out += ["", f"## {name}", "", "| Vehículo | Modelo | Carpeta | Autor |", "| :--- | :--- | :--- | :--- |"]
        out += [f"| [{cell(n)}](../miniaturas/{folder}.png) | {cell(model)} | `{folder}` | {author} |" for n, folder, model, author in cars]
    OUT.write_text("\n".join(out) + "\n")
    print(f"{OUT.relative_to(ROOT)}: {total} vehículos")


if __name__ == "__main__":
    main()
