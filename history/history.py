from models.models import Compte, TypeTransaction


def afficher_historique(compte: Compte):
    if not compte.transactions:
        print("Aucune transaction pour ce compte.")
        return

    print(f"\n--- Historique du compte {compte.numero_compte} ---")
    for t in compte.transactions:
        date = t.date_transaction.strftime("%d/%m/%Y %H:%M")
        type_str = t.type_transaction.value.upper()
        montant = f"{t.montant:.2f} FCFA"

        if t.type_transaction == TypeTransaction.VIREMENT and t.compte_origine:
            print(f"[{date}] {type_str} | {montant} | Depuis : {t.compte_origine}")
        else:
            print(f"[{date}] {type_str} | {montant}")

        if t.description:
            print(f"         → {t.description}")

    print(f"--- Solde actuel : {compte.solde:.2f} FCFA ---\n")


def afficher_historique_filtre(compte: Compte, type_transaction: TypeTransaction):
    transactions_filtrees = [
        t for t in compte.transactions
        if t.type_transaction == type_transaction
    ]

    if not transactions_filtrees:
        print(f"Aucune transaction de type '{type_transaction.value}' pour ce compte.")
        return

    print(f"\n--- Historique ({type_transaction.value}) — compte {compte.numero_compte} ---")
    for t in transactions_filtrees:
        date = t.date_transaction.strftime("%d/%m/%Y %H:%M")
        montant = f"{t.montant:.2f} FCFA"
        print(f"[{date}] {montant}")
        if t.description:
            print(f"         → {t.description}")
    print()