## 1. Identification
ps
PID est l'identifiant du processus, PPID son processus parent
## 2. Observation
885
junn donc moi
un paquet d'inbformations dont j'ignore la signification mais je retiens que certaines infos ont été retrouvés
qui avait été intitialemet apparu avec ps, montrant qu'une nouvelle fenetre de terminal n'est psa obligatoirement
une frontère intangible : on peut retrouver des processus initialement ouvert sur une autre fenetre
## 3. Gestion
kill? Il met fin au processus
SIGTERM laisse le processus gérer sa fermeture, permettant nettoyage ou autre, tandis que SIGKILL force l'arret
## 4. Conclusion
notions comprises? processus parent, processus 
id des processus
ps pr avoir des infos sur un processus
la fermeture d'un terminal n'efface pas les processus exécutés dans celui ci, on peut les retrouver dans un autre avec proc notamnent
difficulté? C'est clair mais vague car les listes d'infos pr les commanbdes sont longues c'est intimidant en qq part car onsait pas ou aller et j'ai la frustation de ne pas comprendre
retenir les commandes va etre dur
et je commence a reperer un schéma sur linux, [truc] - [truc] le tiret est très récurrent et parfois apaprait plusuerus fois comme sur cette ligne de commande : "ps -p PID -o pid,ppid,user,stat,etime,cmd"
question restante ? en tete pas spécialement
points positifs jadore l'interaction miles ganke c'est tellement envoutant 
# 5. Le défi facultatif
Jai eu l'arbre mais je ne saurais en déduire une réponse à la question
jaurais dis car un processus peut en engendrer un autre?
