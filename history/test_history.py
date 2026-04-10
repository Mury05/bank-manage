from models.models import Compte, Transaction, TypeCompte, TypeTransaction
from history.history import afficher_historique

# Simuler un compte avec des transactions
compte = Compte(client_id="123", type_compte=TypeCompte.COURANT)
compte.transactions.append(Transaction(compte.numero_compte, TypeTransaction.DEPOT, 50000))
compte.transactions.append(Transaction(compte.numero_compte, TypeTransaction.RETRAIT, 15000))
compte.solde = 35000.0

afficher_historique(compte)