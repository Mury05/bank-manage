from __future__ import annotations

from clients.clients import ClientManager
from history.history import afficher_historique, afficher_historique_filtre
from models.models import TypeCompte, TypeRole, TypeTransaction
from operations.operations import BanqueService


def smoke_test() -> None:
    clients = ClientManager()
    banque = BanqueService(client_manager=clients)

    admin = clients.creer_client(
        nom="Admin",
        prenom="Root",
        email="root@bank.local",
        telephone="0000000000",
        identifiant="root",
        mot_de_passe="root",
        role=TypeRole.ADMIN,
    )
    alice = clients.creer_client(
        nom="Doe",
        prenom="Alice",
        email="alice@bank.local",
        telephone="0102030405",
        identifiant="alice",
        mot_de_passe="alice",
        role=TypeRole.CLIENT,
    )
    bob = clients.creer_client(
        nom="Doe",
        prenom="Bob",
        email="bob@bank.local",
        telephone="0607080910",
        identifiant="bob",
        mot_de_passe="bob",
        role=TypeRole.CLIENT,
    )

    print("\n=== CLIENTS ===")
    for c in clients.lister_clients():
        print(f"- {c.prenom} {c.nom} | id={c.client_id[:8]}... | role={c.role.value}")

    compte_alice = banque.creer_compte(alice.client_id, TypeCompte.COURANT)
    compte_bob = banque.creer_compte(bob.client_id, "epargne")  # test conversion str -> Enum

    print("\n=== COMPTES ===")
    print(
        f"- Alice: {compte_alice.numero_compte} | {compte_alice.type_compte.value} | solde={compte_alice.solde:.2f}"
    )
    print(
        f"- Bob:   {compte_bob.numero_compte} | {compte_bob.type_compte.value} | solde={compte_bob.solde:.2f}"
    )

    print("\n=== OPERATIONS ===")
    banque.depot(compte_alice.numero_compte, 50_000, description="Salaire")
    banque.retrait(compte_alice.numero_compte, 7_500, description="Courses")
    banque.depot(compte_bob.numero_compte, 10_000, description="Epargne initiale")
    banque.virement(
        compte_source=compte_alice.numero_compte,
        compte_cible=compte_bob.numero_compte,
        montant=12_000,
        description="Partage dépenses",
    )

    print("\n=== SOLDES ===")
    print(f"- Solde Alice: {banque.consulter_solde(compte_alice.numero_compte):.2f} FCFA")
    print(f"- Solde Bob:   {banque.consulter_solde(compte_bob.numero_compte):.2f} FCFA")

    print("\n=== HISTORIQUES (complet) ===")
    afficher_historique(banque.obtenir_compte(compte_alice.numero_compte))
    afficher_historique(banque.obtenir_compte(compte_bob.numero_compte))

    print("\n=== HISTORIQUE FILTRE (DEPOT) — Alice ===")
    afficher_historique_filtre(
        banque.obtenir_compte(compte_alice.numero_compte),
        TypeTransaction.DEPOT,
    )

    _ = admin  # évite "variable inutilisée" si tu ajoutes du lint plus tard


if __name__ == "__main__":
    smoke_test()
