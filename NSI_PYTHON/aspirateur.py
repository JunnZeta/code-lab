import urllib.request
import urllib.parse
import ssl
import re
import os

# Ignore la vérification du certificat SSL
contexte_ssl = ssl._create_unverified_context()
opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=contexte_ssl))
urllib.request.install_opener(opener)

domaine = "externat-nsi.forge." + "apps.education.fr"
url_base = "https://" + domaine + "/terminale2627/"

dossier = "site_nsi"
os.makedirs(dossier, exist_ok=True)

visites = set()
a_visiter = [url_base + "index.html"]

while a_visiter:
    url = a_visiter.pop(0)
    if url in visites or not url.startswith(url_base):
        continue
    visites.add(url)
    
    nom_fichier = url.replace(url_base, "").replace("/", "_") or "index.html"
    chemin = os.path.join(dossier, nom_fichier)
    
    try:
        print("Téléchargement :", nom_fichier)
        urllib.request.urlretrieve(url, chemin)
        
        if url.endswith(".html") or url.endswith("/"):
            with open(chemin, "r", encoding="utf-8", errors="ignore") as f:
                contenu = f.read()
            liens = re.findall(r'href="([^"#]+)"', contenu)
            for lien in liens:
                url_complete = urllib.parse.urljoin(url, lien)
                if url_complete not in visites:
                    a_visiter.append(url_complete)
    except Exception as e:
        print("Erreur sur", url, ":", e)

print(f"\nTerminé ! {len(visites)} fichiers enregistrés dans le dossier '{dossier}'.")
