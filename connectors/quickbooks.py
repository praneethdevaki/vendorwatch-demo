"""Mock QuickBooks Online connector for a demo. Not affiliated with QuickBooks Online; makes no real calls."""
from .http import Client

client = Client("quickbooks")


def create_invoice():
    return client.post("/v3/company/{realmId}/invoice")


def query_invoices():
    return client.get("/v3/company/{realmId}/query")


def get_account():
    return client.get("/v3/company/{realmId}/account/{id}")
