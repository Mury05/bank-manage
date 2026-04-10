from typing import Optional
from models.models import Client, TypeRole


class Auth:
    def __init__(self):
        # mapping identifiant -> Client
        self.utilisateurs: dict[str, Client] = {}
        self.utilisateur_connecte: Optional[Client] = None

    def connecter(self, identifiant: str, mot_de_passe: str) -> bool:
        utilisateur = self.utilisateurs.get(identifiant)
        if utilisateur and utilisateur.mot_de_passe == mot_de_passe:
            self.utilisateur_connecte = utilisateur
            return True
        return False

    def connexion(self, identifiant: str, mot_de_passe: str) -> Optional[Client]:
        """Compatibilité avec le menu: retourne le Client connecté ou None."""
        if self.connecter(identifiant, mot_de_passe):
            return self.utilisateur_connecte
        return None

    def deconnecter(self):
        self.utilisateur_connecte = None

    def est_connecte(self) -> bool:
        return self.utilisateur_connecte is not None

    def est_admin(self) -> bool:
        return bool(self.utilisateur_connecte and self.utilisateur_connecte.role == TypeRole.ADMIN)

    def est_client(self) -> bool:
        return bool(self.utilisateur_connecte and self.utilisateur_connecte.role == TypeRole.CLIENT)

    def obtenir_utilisateur_connecte(self) -> Optional[Client]:
        return self.utilisateur_connecte

    def obtenir_client_id_connecte(self) -> Optional[str]:
        if self.utilisateur_connecte and self.utilisateur_connecte.role == TypeRole.CLIENT:
            return self.utilisateur_connecte.client_id
        return None
