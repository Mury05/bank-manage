from models.models import Compte, Transaction, TypeCompte, TypeTransaction
from services.manage_data import ManageData


class BanqueService:
    """Gestion des comptes et des operations bancaires."""

    def __init__(self, client_manager, manage_data: ManageData = None):
        self._client_manager = client_manager
        self._comptes = {}
        self._manage_data = manage_data

    def charger_comptes_transactions(self):
        if self._manage_data:
            _, comptes, _ = self._manage_data.charger_donnees()
            self._comptes = comptes
            # Les transactions sont déjà dans les comptes (attribut .transactions)

    def sauvegarder_comptes_transactions(self):
        if self._manage_data:
            self._manage_data.sauvegarder_partiel(comptes=self._comptes)

    def creer_compte(self, client_id, type_compte):
        # Verifie l'existence du client
        self._client_manager.obtenir_client(client_id)

        if isinstance(type_compte, str):
            try:
                type_compte = TypeCompte(type_compte)
            except ValueError as exc:
                raise ValueError("Type de compte invalide") from exc

        compte = Compte(client_id=client_id, type_compte=type_compte)
        self._comptes[compte.numero_compte] = compte
        self.sauvegarder_comptes_transactions()
        return compte

    def obtenir_compte(self, numero_compte):
        if numero_compte not in self._comptes:
            raise ValueError("Compte inexistant")
        return self._comptes[numero_compte]

    def lister_comptes(self, client_id=None):
        if client_id is None:
            return list(self._comptes.values())
        return [c for c in self._comptes.values() if c.client_id == client_id]

    def consulter_solde(self, numero_compte):
        compte = self.obtenir_compte(numero_compte)
        return compte.solde

    def depot(self, numero_compte, montant, description=None):
        self._verifier_montant(montant)
        compte = self.obtenir_compte(numero_compte)

        compte.solde += montant
        transaction = Transaction(
            numero_compte=numero_compte,
            type_transaction=TypeTransaction.DEPOT,
            montant=montant,
            description=description,
        )
        compte.transactions.append(transaction)
        self.sauvegarder_comptes_transactions()
        return transaction

    def retrait(self, numero_compte, montant, description=None):
        self._verifier_montant(montant)
        compte = self.obtenir_compte(numero_compte)

        if compte.solde < montant:
            raise ValueError("Solde insuffisant")

        compte.solde -= montant
        transaction = Transaction(
            numero_compte=numero_compte,
            type_transaction=TypeTransaction.RETRAIT,
            montant=montant,
            description=description,
        )
        compte.transactions.append(transaction)
        self.sauvegarder_comptes_transactions()
        return transaction

    def virement(self, compte_source, compte_cible, montant, description=None):
        self._verifier_montant(montant)

        if compte_source == compte_cible:
            raise ValueError("Compte source et cible identiques")

        source = self.obtenir_compte(compte_source)
        cible = self.obtenir_compte(compte_cible)

        if source.solde < montant:
            raise ValueError("Solde insuffisant")

        try:
            source.solde -= montant
            cible.solde += montant

            transaction_source = Transaction(
                numero_compte=compte_source,
                type_transaction=TypeTransaction.VIREMENT,
                montant=montant,
                compte_origine=compte_cible,
                description=description,
            )
            transaction_cible = Transaction(
                numero_compte=compte_cible,
                type_transaction=TypeTransaction.VIREMENT,
                montant=montant,
                compte_origine=compte_source,
                description=description,
            )

            source.transactions.append(transaction_source)
            cible.transactions.append(transaction_cible)
        except Exception:
            source.solde += montant
            cible.solde -= montant
            raise

        self.sauvegarder_comptes_transactions()
        return [transaction_source, transaction_cible]

    @staticmethod
    def _verifier_montant(montant):
        if not isinstance(montant, (int, float)):
            raise TypeError("Montant doit etre un nombre")
        if montant <= 0:
            raise ValueError("Montant negatif ou nul interdit")
