import subprocess, json

attendus = {"r1": 2, "r2": 3, "r3": 3, "r4": 2}
for r, min_voisins in attendus.items():
    cmd = ["docker", "exec", f"clab-tp5-{r}", "vtysh", "-c", "show ip ospf neighbor json"]
    sortie = subprocess.run(cmd, capture_output=True, text=True).stdout
    try:
        data = json.loads(sortie)
        voisins = data.get("neighbors", {})
        print(f"{r} : {len(voisins)} voisin(s) OSPF")
        if len(voisins) < min_voisins:
            print(f"  [ALERTE ANOMALIE] {r} a moins de {min_voisins} voisins prevus !")
        for ip, infos in voisins.items():
            for v in infos:
                print(f"  {ip} etat={v.get('nbrState')} interface={v.get('ifaceName')}")
    except json.JSONDecodeError:
        print(f"{r} : reponse non analysable")
