import yaml, os
from jinja2 import Environment, FileSystemLoader

data = yaml.safe_load(open("data/routeurs.yml"))
env = Environment(loader=FileSystemLoader("templates"), trim_blocks=True, lstrip_blocks=True)
gabarit = env.get_template("frr.j2")

os.makedirs("configs-generes", exist_ok=True)
for r in data["routeurs"]:
    conf = gabarit.render(routeur=r)
    with open(f"configs-generes/{r['nom']}.conf", "w") as f:
        f.write(conf)
    print(f"Genere : {r['nom']}.conf")
