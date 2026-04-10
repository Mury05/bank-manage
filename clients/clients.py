from typing import Dict, Optional
from models.models import Client, TypeRole
from services.manage_data import ManageData


class ClientManager:
    """Gestion des clients (CRUD)."""

    def __init__(self, manage_data: Optional[ManageData] = None):
        self._clients: Dict[str, Client] = {}
        self._manage_data = manage_data

    def charger_clients(self):
        if self._manage_data:
            clients, _, _ = self._manage_data.charger_donnees()
            self._clients = clients

    def sauvegarder_clients(self):
        if self._manage_data:
            self._manage_data.sauvegarder_partiel(clients=self._clients)

    def creer_client(
        self,
        nom,
        prenom,
        email,
        telephone,
        identifiant,
        mot_de_passe,
        role: TypeRole = TypeRole.CLIENT,
    ):
        client = Client(
            nom=nom,
            prenom=prenom,
            email=email,
            telephone=telephone,
            identifiant=identifiant,
            mot_de_passe=mot_de_passe,
            role=role,
        )
        self._clients[client.client_id] = client
        self.sauvegarder_clients()
        return client

    def obtenir_client(self, client_id):
        if client_id not in self._clients:
            raise ValueError("Client inexistant")
        return self._clients[client_id]

    def modifier_client(
        self,
        client_id,
        nom: Optional[str] = None,
        prenom: Optional[str] = None,
        email: Optional[str] = None,
        telephone: Optional[str] = None,
        identifiant: Optional[str] = None,
        mot_de_passe: Optional[str] = None,
        role: Optional[TypeRole] = None,
    ):
        client = self.obtenir_client(client_id)

        if nom is not None:
            client.nom = nom
        if prenom is not None:
            client.prenom = prenom
        if email is not None:
            client.email = email
        if telephone is not None:
            client.telephone = telephone
        if identifiant is not None:
            client.identifiant = identifiant
        if mot_de_passe is not None:
            client.mot_de_passe = mot_de_passe
        if role is not None:
            client.role = role

        self.sauvegarder_clients()
        return client

    def supprimer_client(self, client_id) :
        if client_id not in self._clients:
            return False
        del self._clients[client_id]
        self.sauvegarder_clients()
        return True

    def lister_clients(self) :
        return list(self._clients.values())
