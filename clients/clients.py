from typing import Dict, List, Optional

from models.models import Client, TypeRole


class ClientManager:
    """Gestion des clients (CRUD)."""

    def __init__(self):
        self._clients: Dict[str, Client] = {}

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
        return client

    def obtenir_client(self, client_id):
        if client_id not in self._clients:
            raise ValueError("Client inexistant")
        return self._clients[client_id]

    def modifier_client(
        self,
        client_id,
        nom,
        prenom,
        email,
        telephone,
        identifiant,
        mot_de_passe,
        role,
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

        return client

    def supprimer_client(self, client_id) :
        if client_id not in self._clients:
            raise ValueError("Client inexistant")
        del self._clients[client_id]

    def lister_clients(self) :
        return list(self._clients.values())
