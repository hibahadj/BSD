import re
import sys
from pathlib import Path

import cv2

from score import score
from Vigenere import dechiffrer  # (texte, cle) -> texte clair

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
        cle = f.stem  # le fichier porte le nom de la cle : CUMIN.png
        resultats.append((score(trace, empreinte), cle, empreinte))
    if not resultats:
        raise SystemExit(f"Aucune empreinte dans {dossier}")
    resultats.sort(key=lambda r: r[0], reverse=True)

    lignes = [f"Seuil utilisé : {SEUIL:.2f}", "",
              "| Rang | Clé (suspect) | Score |", "|---|---|---|"]
    for rang, (s, cle, _) in enumerate(resultats, 1):
        lignes.append(f"| {rang} | {cle} | {s:.3f} |")

    s, cle, empreinte = resultats[0]
    if s > SEUIL:
        message = (ici / "message_vole.txt").read_text(encoding="utf-8")
        lignes += ["", f"Coupable : clé {cle} (score {s:.3f})", "",
                   "Message déchiffré :", "", dechiffrer(message, cle)]
    else:
        lignes += ["", f"Meilleur score : {s:.3f}, sous le seuil. Réponse : INCONNU"]

    rapport = "\n".join(lignes) + "\n"
    print(rapport)
    # Dans le fichier (publié sur GitHub), on masque le code : pas de flag en clair.
    masque = re.sub(r"(LE CODE EST\s+)\w+", r"\1[code masqué]", rapport)
    (ici / "resultats.md").write_text(masque, encoding="utf-8")


if __name__ == "__main__":
    main()
