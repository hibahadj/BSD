import sys
from pathlib import Path

import cv2

from score import score
from Vigenère import dechiffrer  # (texte, cle) -> texte clair

SEUIL = 0.60


def main():
    ici = Path(__file__).resolve().parent
    trace = cv2.imread(str(ici / "trace.png"), 0)
    if trace is None:
        raise SystemExit("trace.png introuvable ou illisible")

    dossier = Path(sys.argv[1]) if len(sys.argv) > 1 else ici / "suspect"
    resultats = []
    for f in sorted(dossier.glob("*.*")):
        empreinte = cv2.imread(str(f), 0)
        if empreinte is None:
            print("Ignoré (illisible) :", f.name)
            continue
        nom, _, cle = f.stem.rpartition("_")
        resultats.append((score(trace, empreinte), nom, cle, empreinte))
    if not resultats:
        raise SystemExit(f"Aucune empreinte dans {dossier}")
    resultats.sort(key=lambda r: r[0], reverse=True)

    lignes = [f"Seuil utilisé : {SEUIL:.2f}", "",
              "| Rang | Suspect | Clé | Score |", "|---|---|---|---|"]
    for rang, (s, nom, cle, _) in enumerate(resultats, 1):
        lignes.append(f"| {rang} | {nom} | {cle} | {s:.3f} |")

    s, nom, cle, empreinte = resultats[0]
    if s > SEUIL:
        message = (ici / "message_volé.txt").read_text(encoding="utf-8")
        lignes += ["", f"Coupable : {nom} (clé {cle}, score {s:.3f})", "",
                   "Message déchiffré :", "", dechiffrer(message, cle)]
    else:
        lignes += ["", f"Meilleur score : {s:.3f}, sous le seuil. Réponse : INCONNU"]

    rapport = "\n".join(lignes) + "\n"
    (ici / "resultats.md").write_text(rapport, encoding="utf-8")
    print(rapport)


if __name__ == "__main__":
    main()