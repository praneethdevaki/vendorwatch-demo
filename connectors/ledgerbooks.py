"""Demo ledgerbooks connector (made-up vendor)."""
from .http import Client

client = Client("ledgerbooks")


def create_invoice():
    return client.post("/v3/invoices")


def list_invoices():
    return client.get("/v3/invoices")


def get_account(record_id):
    return client.get("/v3/accounts/{id}")
