from datetime import datetime
from enum import Enum
from typing import List, Optional
import uuid

# Constantes pour les frais et intérêts
FRAIS_RETRAIT = 0.50  # 50 centimes par retrait
FRAIS_VIREMENT = 1.00  # 1 euro par virement
TAUX_INTERET_EPARGNE = 0.015  # 1.5% d'intérêt annuel sur comptes épargne
SEUIL_FRAIS_GESTION = 1000.00  # Frais de gestion si solde < 1000 euros
FRAIS_GESTION_MENSUELS = 5.00  # 5 euros de frais de gestion mensuels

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
    
    def to_dict(self):
        return {
            "client_id": self.client_id,
            "nom": self.nom,
            "prenom": self.prenom,
            "email": self.email,
            "telephone": self.telephone,
            "identifiant": self.identifiant,
            "mot_de_passe": self.mot_de_passe,
            "role": self.role.value,
            "date_creation": self.date_creation.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data):
        client = cls(data["nom"], data["prenom"], data["email"], data["telephone"], data["client_id"], data["identifiant"], data["mot_de_passe"], TypeRole(data["role"]))
        client.date_creation = datetime.fromisoformat(data["date_creation"])
        return client


class Compte:
    def __init__(self, client_id: str, type_compte: TypeCompte):
        self.numero_compte = self._generer_numero_compte()

        self.client_id = client_id
        self.type_compte = type_compte
        self.solde = 0.0
        self.date_creation = datetime.now()
        self.transactions: List['Transaction'] = []

        
    def to_dict(self):
        return {
            "numero_compte": self.numero_compte,
            "client_id": self.client_id,
            "type_compte": self.type_compte.value,
            "solde": self.solde,
            "date_creation": self.date_creation.isoformat(),
            "transactions": [t.to_dict() for t in self.transactions]
        }
    
    @classmethod
    def from_dict(cls, data):
        compte = cls(data["client_id"], TypeCompte(data["type_compte"]))
        compte.numero_compte = data["numero_compte"]
        compte.solde = data["solde"]
        compte.date_creation = datetime.fromisoformat(data["date_creation"])
        compte.transactions = [Transaction.from_dict(t) for t in data["transactions"]]
        return compte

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
    
    def to_dict(self):
        return {
            "transaction_id": self.transaction_id,
            "numero_compte": self.numero_compte,
            "type_transaction": self.type_transaction.value,
            "montant": self.montant,
            "compte_origine": self.compte_origine,
            "description": self.description,
            "date_transaction": self.date_transaction.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data):
        transaction = cls(data["numero_compte"], TypeTransaction(data["type_transaction"]), 
                         data["montant"], data.get("compte_origine"), data.get("description"))
        transaction.transaction_id = data["transaction_id"]
        transaction.date_transaction = datetime.fromisoformat(data["date_transaction"])
        return transaction