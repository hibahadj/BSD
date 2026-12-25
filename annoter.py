"""Bonus : annote l'empreinte du coupable (ou la trace a ete prise).

Usage : python3 annoter.py [empreinte.png] [sortie.png]
Par defaut : suspect/CUMIN.png -> empreinte_annotee.png

On refait le calcul de score.py, mais on garde aussi la position et l'angle
du meilleur resultat de matchTemplate, puis on dessine un cadre sur
l'empreinte en pleine taille.
"""

import sys
from pathlib import Path

import cv2


def meilleure_position(trace, empreinte):
    """Renvoie (score, angle, x, y, largeur, hauteur), en pixels de l'empreinte d'origine."""
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    meilleur = (-1, 0, 0, 0, 0, 0)
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h // 4:3 * h // 4, w // 4:3 * w // 4]
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        _, maxi, _, (x, y) = cv2.minMaxLoc(res)
        if maxi > meilleur[0]:
            ch, cw = centre.shape
            # x2 : on revient a la taille d'origine (on avait reduit de moitie)
            meilleur = (maxi, angle, 2 * x, 2 * y, 2 * cw, 2 * ch)
    return meilleur


def main():
    ici = Path(__file__).resolve().parent
    fichier = Path(sys.argv[1]) if len(sys.argv) > 1 else ici / "suspect" / "CUMIN.png"
    sortie = Path(sys.argv[2]) if len(sys.argv) > 2 else ici / "empreinte_annotee.png"
    trace = cv2.imread(str(ici / "trace.png"), 0)
    empreinte = cv2.imread(str(fichier), 0)
    if trace is None or empreinte is None:
        raise SystemExit("Image introuvable ou illisible.")

    s, angle, x, y, w, h = meilleure_position(trace, empreinte)
    image = cv2.cvtColor(empreinte, cv2.COLOR_GRAY2BGR)
    cv2.rectangle(image, (x, y), (x + w, y + h), (0, 0, 255), 3)
    texte = f"trace (rotation {angle} deg) - score {s:.3f}"
    cv2.putText(image, texte, (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
    cv2.imwrite(str(sortie), image)
    print(f"Score {s:.3f}, angle {angle} deg, cadre x={x} y={y} largeur={w} hauteur={h}")
    print("Image ecrite :", sortie)


if __name__ == "__main__":
    main()
