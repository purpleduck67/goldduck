"""Sugerează dosarul pe baza câmpurilor din formularul GitHub."""

import json
from pathlib import Path, PurePosixPath
import re
import sys
import unicodedata


DOMENII = {"CTI": "CTI", "Informatică": "Informatica", "Matematică": "Matematica"}
TIPURI = {
    "Curs": "cursuri",
    "Seminar": "seminarii",
    "Laborator": "laboratoare",
    "Examen": "examene",
    "Model de examen": "modele-de-examen",
    "Colocviu": "colocvii",
    "Model de colocviu": "modele-de-colocviu",
    "Test": "teste",
    "Temă": "teme",
    "Proiect": "proiecte",
}
ABREVIERI = {
    "af": "algoritmi-fundamentali",
    "asc": "arhitectura-sistemelor-de-calcul",
    "bd": "baze-de-date",
    "cdi": "calcul-diferential-si-integral",
    "gal": "geometrie-si-algebra-liniara",
    "lfa": "limbaje-formale-si-automate",
    "pa": "programarea-algoritmilor",
    "pf": "programare-functionala",
    "poo": "programare-orientata-pe-obiecte",
    "ps": "probabilitati-si-statistica",
    "sd": "structuri-de-date",
    "sgbd": "sisteme-de-gestiune-a-bazelor-de-date",
    "so": "sisteme-de-operare",
    "tw": "tehnici-web",
}


def cale_propusa(body: str) -> str:
    campuri = {}
    sectiuni = re.split(r"^### ([^\r\n]+)[ \t]*\r?$", body, flags=re.MULTILINE)
    for titlu, continut in zip(sectiuni[1::2], sectiuni[2::2]):
        campuri.setdefault(titlu.strip(), continut.strip())

    domeniu = DOMENII.get(campuri.get("Domeniu"))
    an = campuri.get("An de studiu")
    semestru = campuri.get("Semestru")
    tip = TIPURI.get(campuri.get("Tipul materialului"))
    incadrare = campuri.get("Încadrare în plan")
    if not domeniu or not tip or an not in {"1", "2", "3", "4"} or semestru not in {"1", "2"}:
        raise ValueError("Verifică domeniul, anul, semestrul și tipul din formular.")
    if an == "4" and domeniu != "CTI":
        raise ValueError("Anul IV este disponibil pentru CTI.")
    if incadrare not in {"Plan curent", "Arhivă curriculară"}:
        raise ValueError("Confirmă planul și semestrul aplicabile înainte de încadrare.")

    disciplina = campuri.get("Disciplina", "")
    ascii_name = unicodedata.normalize("NFKD", disciplina).encode("ascii", "ignore").decode()
    dosar_disciplina = re.sub(r"[^a-z0-9]+", "-", ascii_name.lower()).strip("-")
    if not 2 <= len(dosar_disciplina) <= 80 or re.fullmatch(
        r"con|aux|nul|prn|com[0-9]|lpt[0-9]", dosar_disciplina
    ):
        raise ValueError("Scrie numele complet al disciplinei.")
    if domeniu == "Informatica" or dosar_disciplina == "poo":
        dosar_disciplina = ABREVIERI.get(dosar_disciplina, dosar_disciplina)

    dosar = PurePosixPath("Licenta", domeniu, f"Anul-{an}", f"Semestrul-{semestru}")
    if incadrare == "Arhivă curriculară":
        perioada = re.sub(r"\s*[–—-]\s*", "-", campuri.get("An universitar sau promoție", ""))
        if not re.fullmatch(r"20[0-9]{2}(?:-20[0-9]{2})?", perioada):
            raise ValueError("Pentru arhivă, completează anul sau perioada în formatul 2025-2026.")
        ani = [int(valoare) for valoare in perioada.split("-")]
        if len(ani) == 2 and ani[0] >= ani[1]:
            raise ValueError("Scrie perioada cu anul de început urmat de anul de final.")
        dosar = dosar / "arhiva-curriculara" / perioada
    return (dosar / dosar_disciplina / tip).as_posix()


if __name__ == "__main__":
    eveniment = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    try:
        cale = cale_propusa(eveniment["issue"]["body"] or "")
    except ValueError as eroare:
        print(f"**Încadrarea are nevoie de o verificare.** {eroare}")
    else:
        print(f"**Dosar propus** `{cale}/`\n\n"
              "Verifică planul și indexul semestrului înainte să adaugi materialul.")
