from models.models import TypeTransaction
from history.history import afficher_historique, afficher_historique_filtre
from services.frais_interets import GestionFraisInterets


# ─────────────────────────────────────────
#  Utilitaires d'affichage
# ─────────────────────────────────────────

def afficher_separateur(titre: str = ""):
    if titre:
        print(f"\n{'─' * 10} {titre} {'─' * 10}")
    else:
        print("─" * 32)


def afficher_erreur(message: str):
    print(f"\n[ERREUR] {message}")


def afficher_succes(message: str):
    print(f"\n[OK] {message}")


def saisir_montant(invite: str) -> float:
    """Demande un montant à l'utilisateur et vérifie qu'il est positif."""
    while True:
        try:
            montant = float(input(invite))
            if montant <= 0:
                afficher_erreur("Le montant doit être supérieur à 0.")
            else:
                return montant
        except ValueError:
            afficher_erreur("Veuillez entrer un nombre valide.")


def saisir_choix(invite: str, choix_valides: list) -> str:
    """Demande un choix parmi une liste de valeurs valides."""
    while True:
        choix = input(invite).strip()
        if choix in choix_valides:
            return choix
        afficher_erreur(f"Choix invalide. Options : {', '.join(choix_valides)}")


# ─────────────────────────────────────────
#  Écran de connexion
# ─────────────────────────────────────────

def ecran_connexion(auth) -> object:
    """
    Affiche l'écran de connexion.
    `auth` est le module auth.py d'authentification.
    Retourne l'objet Client connecté ou None.
    """
    afficher_separateur("BIENVENUE — BANQUE CONSOLE")
    print("  Système de gestion bancaire\n")

    identifiant = input("Identifiant : ").strip()
    mot_de_passe = input("Mot de passe : ").strip()

    client = auth.connexion(identifiant, mot_de_passe)

    if client is None:
        afficher_erreur("Identifiant ou mot de passe incorrect.")
        return None

    afficher_succes(f"Connecté en tant que {client.prenom} {client.nom} ({client.role.value})")
    return client


# ─────────────────────────────────────────
#  Menu Admin
# ─────────────────────────────────────────

def menu_admin(client_connecte, clients_manager, operations_manager):
    """
    Menu principal pour un administrateur.
    - clients_manager : module clients.py d'administration des clients
    - operations_manager : module operations.py d'administration des opérations
    """
    while True:
        afficher_separateur("MENU ADMIN")
        print("  1. Gérer les clients")
        print("  2. Gérer les comptes")
        print("  3. Effectuer une opération")
        print("  4. Voir l'historique d'un compte")
        print("  0. Se déconnecter")
        afficher_separateur()

        choix = saisir_choix("Votre choix : ", ["0", "1", "2", "3", "4"])

        if choix == "1":
            menu_gestion_clients(clients_manager)
        elif choix == "2":
            menu_gestion_comptes(clients_manager, operations_manager)
        elif choix == "3":
            menu_operations(operations_manager, clients_manager)
        elif choix == "4":
            menu_historique_admin(operations_manager)
        elif choix == "0":
            afficher_succes("Déconnexion.")
            break


def menu_gestion_clients(clients_manager):
    while True:
        afficher_separateur("GESTION DES CLIENTS")
        print("  1. Créer un client")
        print("  2. Modifier un client")
        print("  3. Supprimer un client")
        print("  4. Lister tous les clients")
        print("  0. Retour")
        afficher_separateur()

        choix = saisir_choix("Votre choix : ", ["0", "1", "2", "3", "4"])

        if choix == "1":
            nom = input("Nom : ").strip()
            prenom = input("Prénom : ").strip()
            email = input("Email : ").strip()
            telephone = input("Téléphone : ").strip()
            identifiant = input("Identifiant : ").strip()
            mot_de_passe = input("Mot de passe : ").strip()
            client = clients_manager.creer_client(nom, prenom, email, telephone, identifiant, mot_de_passe)
            afficher_succes(f"Client {client.prenom} {client.nom} créé (ID : {client.client_id})")

        elif choix == "2":
            client_id = input("ID du client à modifier : ").strip()
            print("Laisser vide pour ne pas modifier.")
            nom = input("Nouveau nom : ").strip() or None
            prenom = input("Nouveau prénom : ").strip() or None
            email = input("Nouvel email : ").strip() or None
            telephone = input("Nouveau téléphone : ").strip() or None
            try:
                client = clients_manager.modifier_client(client_id, nom=nom, prenom=prenom, email=email, telephone=telephone)
                afficher_succes("Client modifié.")
            except Exception:
                afficher_erreur("Client introuvable.")

        elif choix == "3":
            client_id = input("ID du client à supprimer : ").strip()
            confirmation = input(f"Confirmer la suppression ? (oui/non) : ").strip().lower()
            if confirmation == "oui":
                ok = clients_manager.supprimer_client(client_id)
                if ok:
                    afficher_succes("Client supprimé.")
                else:
                    afficher_erreur("Client introuvable.")

        elif choix == "4":
            clients = clients_manager.lister_clients()
            if not clients:
                print("Aucun client enregistré.")
            else:
                afficher_separateur("LISTE DES CLIENTS")
                for c in clients:
                    print(f"  {c.client_id[:8]}...  {c.prenom} {c.nom}  |  {c.email}  |  {c.telephone}")
                afficher_separateur()

        elif choix == "0":
            break


def menu_gestion_comptes(clients_manager, operations_manager):
    while True:
        afficher_separateur("GESTION DES COMPTES")
        print("  1. Créer un compte")
        print("  2. Consulter le solde")
        print("  3. Lister les comptes d'un client")
        print("  0. Retour")
        afficher_separateur()

        choix = saisir_choix("Votre choix : ", ["0", "1", "2", "3"])

        if choix == "1":
            client_id = input("ID du client : ").strip()
            type_str = saisir_choix("Type (courant/epargne) : ", ["courant", "epargne"])
            try:
                compte = operations_manager.creer_compte(client_id, type_str)
                afficher_succes(f"Compte {compte.numero_compte} créé ({compte.type_compte.value})")
            except Exception as e:
                afficher_erreur(str(e))

        elif choix == "2":
            numero = input("Numéro de compte : ").strip()
            try:
                compte = operations_manager.obtenir_compte(numero)
                print(f"\n  Solde : {compte.solde:.2f} FCFA")
            except Exception:
                afficher_erreur("Compte introuvable.")

        elif choix == "3":
            client_id = input("ID du client : ").strip()
            comptes = operations_manager.lister_comptes(client_id)
            if not comptes:
                print("Aucun compte trouvé.")
            else:
                afficher_separateur("COMPTES")
                for cp in comptes:
                    print(f"  {cp.numero_compte}  |  {cp.type_compte.value}  |  {cp.solde:.2f} FCFA")
                afficher_separateur()

        elif choix == "0":
            break


def menu_operations(operations_manager, clients_manager, frais_manager):
    while True:
        afficher_separateur("OPÉRATIONS")
        print("  1. Dépôt")
        print("  2. Retrait")
        print("  3. Virement (vers n'importe quel compte)")
        print("  4. Appliquer intérêts/frais mensuels")
        print("  0. Retour")
        afficher_separateur()

        choix = saisir_choix("Votre choix : ", ["0", "1", "2", "3", "4"])

        if choix == "1":
            numero = input("Numéro de compte : ").strip()
            montant = saisir_montant("Montant à déposer : ")
            try:
                transaction = operations_manager.depot(numero, montant)
                frais_manager.appliquer_frais_sur_transaction(transaction, operations_manager.obtenir_compte(numero))
                afficher_succes(f"Dépôt effectué : {transaction.montant:.2f} FCFA")
            except Exception as e:
                afficher_erreur(str(e))

        elif choix == "2":
            numero = input("Numéro de compte : ").strip()
            montant = saisir_montant("Montant à retrait : ")
            try:
                transaction = operations_manager.retrait(numero, montant)
                frais_manager.appliquer_frais_sur_transaction(transaction, operations_manager.obtenir_compte(numero))
                afficher_succes(f"Retrait effectué : {transaction.montant:.2f} FCFA")
            except Exception as e:
                afficher_erreur(str(e))

        elif choix == "3":
            numero_origine = input("Compte source : ").strip()
            numero_cible = input("Compte destinataire : ").strip()
            montant = saisir_montant("Montant à virer : ")
            try:
                txs = operations_manager.virement(numero_origine, numero_cible, montant)
                frais_manager.appliquer_frais_sur_transaction(txs[0], operations_manager.obtenir_compte(numero_origine))
                frais_manager.appliquer_frais_sur_transaction(txs[1], operations_manager.obtenir_compte(numero_cible))
                afficher_succes(f"Virement effectué : {txs[0].montant:.2f} FCFA")
            except Exception as e:
                afficher_erreur(str(e))

        elif choix == "4":
            comptes = {c.numero_compte: c for c in operations_manager.lister_comptes()}
            result = frais_manager.calculer_tous_frais_interets(comptes)
            afficher_succes(f"Frais appliqués : {len(result['frais_gestion'])}, Intérêts appliqués : {len(result['interets'])}")

        elif choix == "0":
            break


def menu_historique_admin(operations_manager):
    afficher_separateur("HISTORIQUE D'UN COMPTE")
    numero = input("Numéro de compte : ").strip()
    try:
        compte = operations_manager.obtenir_compte(numero)
    except Exception:
        afficher_erreur("Compte introuvable.")
        return

    print("  1. Tout l'historique")
    print("  2. Dépôts uniquement")
    print("  3. Retraits uniquement")
    print("  4. Virements uniquement")
    choix = saisir_choix("Votre choix : ", ["1", "2", "3", "4"])

    if choix == "1":
        afficher_historique(compte)
    elif choix == "2":
        afficher_historique_filtre(compte, TypeTransaction.DEPOT)
    elif choix == "3":
        afficher_historique_filtre(compte, TypeTransaction.RETRAIT)
    elif choix == "4":
        afficher_historique_filtre(compte, TypeTransaction.VIREMENT)


# ─────────────────────────────────────────
#  Menu Client
# ─────────────────────────────────────────

def menu_client(client_connecte, clients_manager, operations_manager, frais_manager=None):
    """
    Menu pour un client standard.
    Il ne voit que ses propres comptes.
    """
    while True:
        afficher_separateur(f"MON ESPACE — {client_connecte.prenom} {client_connecte.nom}")
        print("  1. Mes comptes et soldes")
        print("  2. Effectuer une opération")
        print("  3. Voir mon historique")
        print("  0. Se déconnecter")
        afficher_separateur()

        choix = saisir_choix("Votre choix : ", ["0", "1", "2", "3"])

        if choix == "1":
            comptes = operations_manager.lister_comptes(client_connecte.client_id)
            if not comptes:
                print("Vous n'avez aucun compte.")
            else:
                afficher_separateur("MES COMPTES")
                for cp in comptes:
                    print(f"  {cp.numero_compte}  |  {cp.type_compte.value}  |  {cp.solde:.2f} FCFA")
                afficher_separateur()

        elif choix == "2":
            menu_operations_client(client_connecte, clients_manager, operations_manager, frais_manager)

        elif choix == "3":
            menu_historique_client(client_connecte, operations_manager)

        elif choix == "0":
            afficher_succes("Déconnexion.")
            break


def menu_principal_public(operations_manager, frais_manager):
    while True:
        afficher_separateur("ACCUEIL BANQUE")
        print("  1. Déposer de l'argent sur un compte (sans connexion)")
        print("  0. Connexion")
        afficher_separateur()
        choix = saisir_choix("Votre choix : ", ["0", "1"])
        if choix == "1":
            numero = input("Numéro de compte destinataire : ").strip()
            montant = saisir_montant("Montant à déposer : ")
            try:
                transaction = operations_manager.depot(numero, montant, description="Dépôt externe")
                frais_manager.appliquer_frais_sur_transaction(transaction, operations_manager.obtenir_compte(numero))
                afficher_succes(f"Dépôt effectué : {transaction.montant:.2f} FCFA")
            except Exception as e:
                afficher_erreur(str(e))
        elif choix == "0":
            break


def menu_operations_client(client_connecte, clients_manager, operations_manager, frais_manager):
    comptes = operations_manager.lister_comptes(client_connecte.client_id)
    if not comptes:
        afficher_erreur("Vous n'avez aucun compte.")
        return

    while True:
        afficher_separateur("OPÉRATIONS")
        print("  1. Dépôt")
        print("  2. Retrait")
        print("  3. Virement entre mes comptes")
        print("  4. Virement vers un autre client")
        print("  0. Retour")
        afficher_separateur()

        choix = saisir_choix("Votre choix : ", ["0", "1", "2", "3", "4"])

        if choix in ["1", "2", "3", "4"]:
            afficher_separateur("MES COMPTES")
            numeros_valides = [cp.numero_compte for cp in comptes]
            for cp in comptes:
                print(f"  {cp.numero_compte}  |  {cp.type_compte.value}  |  {cp.solde:.2f} FCFA")
            afficher_separateur()

        if choix == "1":
            numero = saisir_choix("Numéro de compte : ", numeros_valides)
            montant = saisir_montant("Montant à déposer : ")
            try:
                transaction = operations_manager.depot(numero, montant)
                frais_manager.appliquer_frais_sur_transaction(transaction, operations_manager.obtenir_compte(numero))
                afficher_succes(f"Dépôt effectué : {transaction.montant:.2f} FCFA")
            except Exception as e:
                afficher_erreur(str(e))

        elif choix == "2":
            numero = saisir_choix("Numéro de compte : ", numeros_valides)
            montant = saisir_montant("Montant à retrait : ")
            try:
                transaction = operations_manager.retrait(numero, montant)
                frais_manager.appliquer_frais_sur_transaction(transaction, operations_manager.obtenir_compte(numero))
                afficher_succes(f"Retrait effectué : {transaction.montant:.2f} FCFA")
            except Exception as e:
                afficher_erreur(str(e))

        elif choix == "3":
            if len(comptes) < 2:
                afficher_erreur("Vous devez avoir au moins 2 comptes pour effectuer un virement.")
            else:
                numero_origine = saisir_choix("Compte source : ", numeros_valides)
                cibles = [n for n in numeros_valides if n != numero_origine]
                numero_cible = saisir_choix("Compte destinataire : ", cibles)
                montant = saisir_montant("Montant à virer : ")
                try:
                    txs = operations_manager.virement(numero_origine, numero_cible, montant)
                    frais_manager.appliquer_frais_sur_transaction(txs[0], operations_manager.obtenir_compte(numero_origine))
                    frais_manager.appliquer_frais_sur_transaction(txs[1], operations_manager.obtenir_compte(numero_cible))
                    afficher_succes(f"Virement effectué : {txs[0].montant:.2f} FCFA")
                except Exception as e:
                    afficher_erreur(str(e))

        elif choix == "4":
            numero_origine = saisir_choix("Compte source : ", numeros_valides)
            numero_cible = input("Numéro de compte destinataire (autre client) : ").strip()
            if numero_cible in numeros_valides:
                afficher_erreur("Veuillez choisir un compte qui n'est pas le vôtre.")
                continue
            montant = saisir_montant("Montant à virer : ")
            try:
                txs = operations_manager.virement(numero_origine, numero_cible, montant)
                frais_manager.appliquer_frais_sur_transaction(txs[0], operations_manager.obtenir_compte(numero_origine))
                frais_manager.appliquer_frais_sur_transaction(txs[1], operations_manager.obtenir_compte(numero_cible))
                afficher_succes(f"Virement effectué : {txs[0].montant:.2f} FCFA")
            except Exception as e:
                afficher_erreur(str(e))

        elif choix == "0":
            break


def menu_historique_client(client_connecte, operations_manager):
    comptes = operations_manager.lister_comptes(client_connecte.client_id)
    if not comptes:
        afficher_erreur("Vous n'avez aucun compte.")
        return

    afficher_separateur("MON HISTORIQUE")
    numeros_valides = [cp.numero_compte for cp in comptes]
    for cp in comptes:
        print(f"  {cp.numero_compte}  |  {cp.type_compte.value}  |  {cp.solde:.2f} FCFA")
    afficher_separateur()

    numero = saisir_choix("Numéro de compte : ", numeros_valides)
    try:
        compte = operations_manager.obtenir_compte(numero)
    except Exception:
        afficher_erreur("Compte introuvable.")
        return

    print("  1. Tout l'historique")
    print("  2. Dépôts uniquement")
    print("  3. Retraits uniquement")
    print("  4. Virements uniquement")
    choix = saisir_choix("Votre choix : ", ["1", "2", "3", "4"])

    if choix == "1":
        afficher_historique(compte)
    elif choix == "2":
        afficher_historique_filtre(compte, TypeTransaction.DEPOT)
    elif choix == "3":
        afficher_historique_filtre(compte, TypeTransaction.RETRAIT)
    elif choix == "4":
        afficher_historique_filtre(compte, TypeTransaction.VIREMENT)