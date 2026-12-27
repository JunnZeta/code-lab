import os
from pypdf import PdfWriter

dossier_source = "site_nsi - Copie"
dossier_sortie = "Pret_Pour_NotebookLM"
os.makedirs(dossier_sortie, exist_ok=True)

groupes = {
    "01_POO_Modularite_Recursivite": "cours_01-",
    "02_Structures_Lineaires": "cours_02-",
    "03_Programme_Comme_Donnee": "cours_03-",
    "04_Bases_De_Donnees_SQL": "cours_04-",
    "05_Diviser_Pour_Regner": "cours_05-",
    "06_Projet_1_Application_BDD": "cours_06-",
}

for nom_cible, prefixe in groupes.items():
    writer = PdfWriter()
    nb_pdf = 0
    for f in sorted(os.listdir(dossier_source)):
        if prefixe in f and f.endswith(".pdf"):
            writer.append(os.path.join(dossier_source, f))
            nb_pdf += 1
    if nb_pdf > 0:
        chemin_pdf = os.path.join(dossier_sortie, f"{nom_cible}_COMPLET.pdf")
        writer.write(chemin_pdf)
        writer.close()
        print(f"OK : {chemin_pdf} ({nb_pdf} fichiers fusionnés)")

# Fusion des évaluations globales et de la progression
writer_global = PdfWriter()
for f in ["documents_progression-v-eleves.pdf", "documents_evaluations_ds-commun-1.pdf", "documents_evaluations_ds-commun-1-corrige.pdf"]:
    chemin = os.path.join(dossier_source, f)
    if os.path.exists(chemin):
        writer_global.append(chemin)
writer_global.write(os.path.join(dossier_sortie, "00_Progression_et_DS_Commun.pdf"))
writer_global.close()
