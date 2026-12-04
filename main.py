print("=== GESTION DES TÂCHES ===")
print("Bienvenue dans Gestion des tâches")
list1=['1.Ajouter', '2.Afficher', '3.Rechercher', '4.Modifier', '5.Supprimer', '6.Marquer comme terminee', '0.Quitter']
print(list1)
taches=[]
etats=[]
ch=-1
while ch!=0:
    ch=int(input("Saisir votre choix ="))
    while ch not in [0,1,2,3,4,5,6]:
        ch=int(input("Saisir votre choix ="))
    if ch==1:
        tit=input("saisir un titre =")
        while tit=="":
            print("Le titre ne doit pas etre vide !")
            tit=input("saisir un titre =")
        taches.append(tit)
        etats.append('A faire')
        print("Tache ajoutee avec succes.")
    elif ch==2:
        if taches==[]:
            print("Aucune tache disponible.")
        else:
            print(taches)
            print("Etats des taches:", etats)
    elif ch==3:
        mot=input("Saisir un mot-cle pour la recherche: ")
        trouve= False
        for i in range(len(taches)):
            if mot.lower() in taches[i].lower():
                print(taches[i])
                trouve=True
        if trouve==False:
            print("Aucune tache trouvee.")
    elif ch==4:
        if taches==[]:
            print("Aucune tache disponible.")
        else:
            print(taches)
            num=int(input("Donner le numero de la tache a modifier: "))
            if num>=1 and num<=len(taches):
                nouveau=input("Donner le nouveau titre: ")
                while nouveau=="":
                    print("Le titre ne doit pas etre vide !")
                    nouveau=input("Donner le nouveau titre: ")
                taches[num-1]=nouveau
                print("Tache modifiee avec succes.")
            else:
                print("Numero invalide.")
    elif ch==5:
        if taches==[]:
            print("Aucune tache disponible.")
        else:
            print(taches)
            num=int(input("Donner le numero de la tache a supprimer: "))
            if num>=1 and num<=len(taches):
                rep=input("Confirmer la suppression (oui/non) ? ")
                if rep.lower()=="oui":
                    del taches[num-1]
                    del etats[num-1]
                    print("Tache supprimee avec succes.")
                else:
                    print("Suppression annulee.")
            else:
                print("Numero invalide.")
    elif ch==6:
        if taches==[]:
            print("Aucune tache disponible.")
        else:
            print(taches)
            num=int(input("Donner le numero de la tache terminee: "))
            if num>=1 and num<=len(taches):
                etats[num-1]="Terminee"
                print("Tache marquee comme terminee.")
            else:
                print("Numero invalide.")
if ch==0:
    print("Programme fermer")
