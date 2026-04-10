from datetime import datetime
from enum import Enum
from typing import List, Optional
import uuid


class TypeCompte(Enum):
    COURANT = "courant"
    EPARGNE = "epargne"


class TypeTransaction(Enum):
    DEPOT = "depot"
    RETRAIT = "retrait"
    VIREMENT = "virement"

class TypeRole(Enum):
    ADMIN = "admin"
    CLIENT = "client"


class Client:
    def __init__(self, nom: str, prenom: str, email: str, telephone: str, client_id: str = None, identifiant: str = None, mot_de_passe: str = None, role: TypeRole = TypeRole.CLIENT):
        self.client_id = client_id or str(uuid.uuid4())
        self.nom = nom
        self.prenom = prenom
        self.email = email
        self.telephone = telephone
        self.role = role  # "admin" ou "client"
        self.identifiant = identifiant
        self.mot_de_passe = mot_de_passe  # En pratique, utiliser un hash
        self.date_creation = datetime.now()


class Compte:
    def __init__(self, client_id: str, type_compte: TypeCompte):
        self.numero_compte = self._generer_numero_compte()

        self.client_id = client_id
        self.type_compte = type_compte
        self.solde = 0.0
        self.date_creation = datetime.now()
        self.transactions: List['Transaction'] = []


    def _generer_numero_compte(self) -> str:
        """Génère un numéro de compte aléatoire de 10 chiffres"""
        return str(uuid.uuid4().int)[:10]


class Transaction:
    def __init__(self, numero_compte: str, type_transaction: TypeTransaction, montant: float, 
                 compte_origine: str = None, description: str = None):
        self.transaction_id = str(uuid.uuid4())
        self.numero_compte = numero_compte #Compte Cible
        self.type_transaction = type_transaction
        self.montant = montant
        self.compte_origine = compte_origine 
        self.description = description
        self.date_transaction = datetime.now()