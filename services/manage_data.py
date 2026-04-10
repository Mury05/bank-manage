import json
import os
from typing import Dict
from models.models import Client, Compte, Transaction


class ManageData:
    def __init__(self, fichier_donnees: str = "data/bank_data.json"):
        self.fichier_donnees = fichier_donnees
    
    def sauvegarder_donnees(self, clients: Dict[str, Client], comptes: Dict[str, Compte], transactions: Dict[str, Transaction]) -> bool:
        try:
            donnees = {
                "clients": {client_id: client.to_dict() for client_id, client in clients.items()},
                "comptes": {compte_id: compte.to_dict() for compte_id, compte in comptes.items()},
                "transactions": {transaction_id: transaction.to_dict() for transaction_id, transaction in transactions.items()}
            }
            
            with open(self.fichier_donnees, 'w', encoding='utf-8') as f:
                json.dump(donnees, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"Erreur lors de la sauvegarde: {e}")
            return False
    
    def charger_donnees(self) -> tuple[Dict[str, Client], Dict[str, Compte], Dict[str, Transaction]]:
        clients = {}
        comptes = {}
        transactions = {}
        
        if not os.path.exists(self.fichier_donnees):
            return clients, comptes, transactions
        
        try:
            with open(self.fichier_donnees, 'r', encoding='utf-8') as f:
                donnees = json.load(f)
            
            # Charger les clients
            for client_id, client_data in donnees.get("clients", {}).items():
                clients[client_id] = Client.from_dict(client_data)
            
            # Charger les comptes
            for compte_id, compte_data in donnees.get("comptes", {}).items():
                comptes[compte_id] = Compte.from_dict(compte_data)
            
            # Charger les transactions
            for transaction_id, transaction_data in donnees.get("transactions", {}).items():
                transactions[transaction_id] = Transaction.from_dict(transaction_data)
                
        except Exception as e:
            print(f"Erreur lors du chargement: {e}")
        
        return clients, comptes, transactions
