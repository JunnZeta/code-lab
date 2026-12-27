

NSI · TERMINALE · 2026-2027


Devoir maison des vacances de Noël

Préparation au bac blanc · Bases de données, diviser pour régner, programmation objet, piles, récursivité
• Calendrier : Devoir individuel, à faire pendant les vacances de Noël. À rendre sur copie au début de la séance du lundi 4 janvier 2027. Noté sur 20 avec un coefficient faible.
• Barème : exercice 1 = 7 points, exercice 2 = 6 points, exercice 3 = 7 points.

1. Exercice 1 — Les tortues marines (7 points)

Thème : bases de données relationnelles et langage SQL.
Chaque année, des tortues marines viennent pondre sur les plages de Guyane. Une association de protection les suit : chaque tortue porte une bague qui l'identifie, et chaque ponte observée est enregistrée. Les données sont fictives.
La base de données a le schéma relationnel suivant :
• plage(id_plage : Entier, nom : Texte, commune : Texte) (id_plage est clé primaire)
• tortue(id_tortue : Entier, espece : Texte, bague : Texte) (id_tortue est clé primaire)
• ponte(id_ponte : Entier, id_tortue : Entier, id_plage : Entier, date_ponte : Texte, nb_oeufs : Entier) (id_ponte est clé primaire)
Les dates sont écrites sous la forme 'AAAA-MM-JJ'. Voici le contenu des trois tables.

Table plage

• 1 | Montjoly | Rémire-Montjoly
• 2 | Salines | Rémire-Montjoly
• 3 | Yalimapo | Awala-Yalimapo
• 4 | Cocoteraie | Kourou

Table tortue

• 1 | luth | GF-0412
• 2 | verte | GF-0533
• 3 | olivâtre | GF-0611
• 4 | luth | GF-0702
• 5 | olivâtre | GF-0815

Table ponte

• 1 | 1 | 3 | 2026-04-12 | 85
• 2 | 3 | 1 | 2026-06-03 | 110
• 3 | 1 | 3 | 2026-04-22 | 92
• 4 | 2 | 2 | 2026-05-17 | 120
• 5 | 4 | 3 | 2026-05-02 | 78
• 6 | 5 | 1 | 2026-07-08 | 104
• 7 | 3 | 2 | 2026-06-20 | 97
• 8 | 4 | 4 | 2026-05-28 | 81

Questions

1. (1 pt) La relation ponte possède deux clés étrangères. Les citer, et dire quelle clé primaire chacune référence. Recopier le schéma de ponte en marquant les clés étrangères d'un #.
2. (1 pt) Le système de gestion de bases de données (SGBD) vérifie les contraintes d'intégrité. Chacune des deux requêtes suivantes est refusée. Pour chacune, nommer la contrainte qui n'est pas respectée et expliquer pourquoi.
	• INSERT INTO ponte VALUES (9, 6, 2, '2026-08-01', 90);
	• INSERT INTO plage VALUES (3, 'Pointe des Roches', 'Kourou');
3. (0,5 pt) Donner le résultat de la requête suivante :
SELECT date_ponte, nb_oeufs FROM ponte WHERE id_plage = 3 ORDER BY date_ponte;
4. (0,5 pt) Écrire une requête qui renvoie le nombre de pontes de plus de 100 œufs (strictement).
5. (1 pt) On considère la requête suivante :
SELECT DISTINCT plage.nom FROM ponte JOIN tortue ON ponte.id_tortue = tortue.id_tortue JOIN plage ON ponte.id_plage = plage.id_plage WHERE tortue.espece = 'luth';
Expliquer en une phrase ce que renvoie cette requête, puis donner son résultat. Que changerait la suppression du mot-clé DISTINCT ?
6. (1 pt) Écrire une requête qui renvoie la date et le nombre d'œufs des pontes observées sur les plages de la commune de Rémire-Montjoly, de la plus récente à la plus ancienne.
7. (0,5 pt) Écrire une requête qui renvoie le nombre moyen d'œufs par ponte de la tortue de bague 'GF-0412'.
8. (0,5 pt) La ponte n° 7 a été mal saisie : elle compte en réalité 79 œufs. Écrire la requête qui corrige la base.
9. (1 pt) La bague 'GF-0815' a été posée par erreur : on veut supprimer cette tortue de la base, ainsi que toutes ses pontes. La requête DELETE FROM tortue WHERE bague = 'GF-0815'; est refusée par le SGBD. Expliquer pourquoi, puis écrire, dans le bon ordre, les requêtes qui réalisent la suppression voulue. On pourra utiliser le fait que cette tortue a pour identifiant 5.

2. Exercice 2 — Calculer une puissance (6 points)

Thèmes : récursivité, méthode « diviser pour régner », coût d'un algorithme.
Pour calculer x^n, où x est un nombre et n un entier positif ou nul, on utilise les propriétés x^0 = 1 et x^n = x * x^(n-1).

2.1 Partie A — Une première version

def puissance(x, n):
"""Renvoie x à la puissance n. Précondition : n entier, n >= 0."""
if n == 0:
return 1
return x * puissance(x, n - 1)
1. (0,5 pt) Identifier le cas de base et le cas récursif de cette fonction. Justifier que la fonction se termine.
2. (1 pt) Combien de multiplications sont effectuées lors de l'appel puissance(2, 10) ? Et lors de l'appel puissance(x, n) ? En déduire le coût de cette fonction en notation O(...).

2.2 Partie B — L'exponentiation rapide

On remarque que 2^10 = 2^5 * 2^5 et que 2^5 = 2 * 2^2 * 2^2. Plus généralement, en notant q le quotient de la division entière de n par 2 (en Python, q = n // 2) :
• si n est pair, x^n = x^q * x^q ;
• si n est impair, x^n = x * x^q * x^q.def puissance_rapide(x, n):
"""Renvoie x à la puissance n. Précondition : n entier, n >= 0."""
if n == 0:
return 1
moitie = ...                # trou 1
if n % 2 == 0:
return ...              # trou 2
else:
return ...              # trou 3
3. (1 pt) Recopier et compléter les trois trous.
4. (1 pt) On appelle puissance_rapide(2, 10). Recopier et compléter le tableau suivant, une ligne par appel, de l'appel initial au dernier appel. Combien d'appels sont effectués ?
	• Valeur de n : 10 | Valeur de moitie : ... | Valeur renvoyée : ...
5. (1 pt) Montrer que puissance_rapide applique la méthode « diviser pour régner » : décrire les étapes « diviser », « régner » et « combiner », et donner le cas de base.
6. (0,5 pt) Combien d'appels sont effectués par puissance_rapide(x, n) pour n = 2^20, c'est-à-dire n = 1 048 576 ? Justifier. Comparer avec la fonction puissance de la partie A.
7. (1 pt) Un élève supprime la variable moitie et écrit :
def puissance_eleve(x, n):
if n == 0:
return 1
if n % 2 == 0:
return puissance_eleve(x, n // 2) * puissance_eleve(x, n // 2)
else:
return x * puissance_eleve(x, n // 2) * puissance_eleve(x, n // 2)Le résultat reste juste. Expliquer pourquoi ce programme est pourtant beaucoup plus lent : combien d'appels récursifs chaque appel déclenche-t-il maintenant ? Le gain de la méthode est-il conservé ?

3. Exercice 3 — Annuler et refaire (7 points)

Thèmes : programmation orientée objet, piles, interface et implémentation, récursivité, mise au point.
Dans un éditeur de texte, la commande « annuler » revient à l'état précédent du texte, et la commande « refaire » rétablit ce qu'on vient d'annuler. On utilise la classe Pile suivante.
class Pile:
def init(self):
self._elements = []
def est_vide(self):
"""Renvoie True si la pile est vide, False sinon."""
return self._elements == []
def empiler(self, x):
"""Ajoute x au sommet de la pile."""
self._elements.append(x)
def depiler(self):
"""Retire et renvoie l'élément au sommet.
Précondition : la pile n'est pas vide."""
assert not self.est_vide(), "pile vide"
return self._elements.pop()
Un objet de la classe Editeur a trois attributs :
• texte : le texte affiché, une chaîne de caractères, vide au départ ;
• historique : une pile des textes précédents, vide au départ ;
• a_refaire : une pile des textes annulés, vide au départ.class Editeur:
def init(self):
self.texte = ""
self.historique = Pile()
self.a_refaire = Pile()def ecrire(self, mot):
"""Ajoute mot à la fin du texte."""
...def annuler(self):
"""Revient au texte précédent.
Précondition : l'historique n'est pas vide."""
...def refaire(self):
"""Rétablit le dernier texte annulé.
Précondition : la pile a_refaire n'est pas vide."""
self.texte = self.a_refaire.depiler()

Questions

1. (0,5 pt) Expliquer pourquoi une pile convient pour mémoriser l'historique des textes.
2. (1 pt) La méthode ecrire doit, dans cet ordre :
	• empiler le texte actuel dans l'historique ;
	• ajouter mot à la fin du texte ;
	• vider la pile a_refaire (après une nouvelle écriture, on ne peut plus refaire ce qui avait été annulé).
Écrire le code de la méthode ecrire.
3. (1 pt) La méthode annuler doit vérifier sa précondition par une assertion, empiler le texte actuel dans la pile a_refaire, puis remplacer le texte par le dernier texte de l'historique. Écrire le code de la méthode annuler.
4. (1 pt) On exécute les instructions suivantes :
e = Editeur()
e.ecrire("Bonne ")
e.ecrire("année ")
e.ecrire("2026")
e.annuler()
e.annuler()
e.ecrire("fête")
Donner la valeur de e.texte après chaque instruction, puis le contenu des deux piles à la fin, en précisant où se trouve le sommet.
5. (1,5 pt) La méthode refaire donnée plus haut contient une erreur : après « refaire », on ne peut plus annuler correctement.
	• Écrire une suite d'instructions terminée par une assertion qui échoue (ou qui provoque une erreur) à cause de cette erreur. On suppose que ecrire et annuler sont correctes.
	• Expliquer l'erreur, puis écrire une version corrigée de refaire, qui vérifie aussi sa précondition par une assertion.
6. (1,5 pt) Écrire une fonction récursive compter(p) qui renvoie le nombre d'éléments de la pile p. Elle n'utilise que les méthodes est_vide, empiler et depiler, sans boucle. Après l'appel, la pile p doit avoir retrouvé son contenu de départ, dans le même ordre.
7. (0,5 pt) On remplace l'implémentation de la classe Pile par une liste chaînée, en gardant les mêmes méthodes. Faut-il modifier la classe Editeur ? Justifier à l'aide des mots interface et implémentation.