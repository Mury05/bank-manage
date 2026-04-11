from datetime import datetime, timedelta
from typing import Dict, List
from models.models import Compte, Transaction, TypeTransaction, TypeCompte
from models.models import FRAIS_RETRAIT, FRAIS_VIREMENT, TAUX_INTERET_EPARGNE, SEUIL_FRAIS_GESTION, FRAIS_GESTION_MENSUELS


class GestionFraisInterets:
    def __init__(self):
        self.date_dernier_calcul = datetime.now()
    
    def calculer_frais_operation(self, type_transaction: TypeTransaction, montant: float) -> float:
        """Calcule les frais pour une opération donnée, proportionnels au montant."""
        if type_transaction == TypeTransaction.RETRAIT:
            # Exemple : 0.5% du montant, minimum FRAIS_RETRAIT
            frais = montant * 0.005
            return frais
        elif type_transaction == TypeTransaction.VIREMENT:
            # Exemple : 1% du montant, minimum FRAIS_VIREMENT
            frais = montant * 0.01
            return frais
        else:
            return 0.0
    
    def calculer_frais_gestion_mensuels(self, comptes: Dict[str, Compte]) -> List[Transaction]:
        """Calcule les frais de gestion mensuels pour tous les comptes"""
        transactions_frais = []
        
        for compte_id, compte in comptes.items():
            if compte.type_compte == TypeCompte.COURANT and compte.solde < SEUIL_FRAIS_GESTION:
                transaction = Transaction(
                    numero_compte=compte.numero_compte,
                    type_transaction=TypeTransaction.RETRAIT,
                    montant=FRAIS_GESTION_MENSUELS,
                    description=f"Frais de gestion mensuels (solde < {SEUIL_FRAIS_GESTION}EUR)"
                )
                transactions_frais.append(transaction)
                compte.solde -= FRAIS_GESTION_MENSUELS
                compte.transactions.append(transaction)
        
        return transactions_frais
    
    def calculer_interets_mensuels(self, comptes: Dict[str, Compte]) -> List[Transaction]:
        """Calcule les intérêts mensuels pour les comptes épargne"""
        transactions_interets = []
        
        for compte_id, compte in comptes.items():
            if compte.type_compte == TypeCompte.EPARGNE and compte.solde > 0:
                # Calcul des intérêts mensuels (taux annuel / 12)
                interets_mensuels = compte.solde * (TAUX_INTERET_EPARGNE / 12)
                
                transaction = Transaction(
                    numero_compte=compte.numero_compte,
                    type_transaction=TypeTransaction.DEPOT,
                    montant=interets_mensuels,
                    description=f"Intérêts mensuels ({TAUX_INTERET_EPARGNE*100:.1f}% annuel)"
                )
                transactions_interets.append(transaction)
                compte.solde += interets_mensuels
                compte.transactions.append(transaction)
        
        return transactions_interets
    
    def appliquer_frais_sur_transaction(self, transaction: Transaction, compte: Compte) -> Transaction:
        """Applique les frais sur une transaction et retourne la transaction de frais"""
        frais = self.calculer_frais_operation(transaction.type_transaction, transaction.montant)
        
        if frais > 0:
            transaction_frais = Transaction(
                numero_compte=compte.numero_compte,
                type_transaction=TypeTransaction.RETRAIT,
                montant=frais,
                description=f"Frais pour {transaction.type_transaction.value}"
            )
            compte.solde -= frais
            compte.transactions.append(transaction_frais)
            return transaction_frais
        
        return None
    
    def calculer_tous_frais_interets(self, comptes: Dict[str, Compte]) -> Dict[str, List[Transaction]]:
        """Calcule tous les frais et intérêts mensuels"""
        resultats = {
            "frais_gestion": self.calculer_frais_gestion_mensuels(comptes),
            "interets": self.calculer_interets_mensuels(comptes)
        }
        
        self.date_dernier_calcul = datetime.now()
        return resultats
    
    def est_mois_ecoule(self) -> bool:
        """Vérifie si un mois s'est écoulé depuis le dernier calcul"""
        return datetime.now() > self.date_dernier_calcul + timedelta(days=30)
