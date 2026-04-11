from services.manage_data import ManageData
from clients.clients import ClientManager
from operations.operations import BanqueService
from services.auth import Auth
from services.frais_interets import GestionFraisInterets
from menus.menus import ecran_connexion, menu_admin, menu_client, menu_principal_public
from models.models import TypeRole


def main():
    md = ManageData()

    client_manager = ClientManager(manage_data=md)
    client_manager.charger_clients()

    banque = BanqueService(client_manager=client_manager, manage_data=md)
    banque.charger_comptes_transactions()

    frais = GestionFraisInterets()

    auth = Auth()

    def rafraichir_auth() -> None:
        auth.utilisateurs = {
            client.identifiant: client
            for client in client_manager.lister_clients()
            if client.identifiant
        }

    rafraichir_auth()

    has_admin = any(c.role == TypeRole.ADMIN for c in client_manager.lister_clients())
    if not has_admin:
        client_manager.creer_client(
            nom="Admin",
            prenom="Root",
            email="root@bank.local",
            telephone="0000000000",
            identifiant="root",
            mot_de_passe="root",
            role=TypeRole.ADMIN,
        )
        rafraichir_auth()
        print("Compte administrateur par defaut cree : identifiant=root mot_de_passe=root")

    try:
        while True:
            menu_principal_public(banque, frais)
            rafraichir_auth()
            client = ecran_connexion(auth)
            if client is None:
                continue

            if client.role == TypeRole.ADMIN:
                menu_admin(client, client_manager, banque)
            else:
                menu_client(client, client_manager, banque, frais)

    except KeyboardInterrupt:
        print("\nArret demande. Sauvegarde des donnees...")
    finally:
        ok = md.sauvegarder_donnees(client_manager._clients, banque._comptes)
        if ok:
            print("Donnees sauvegardees.")
        else:
            print("Echec de la sauvegarde des donnees.")


if __name__ == "__main__":
    main()
