"""Mock Salesforce connector for a demo. Not affiliated with Salesforce; makes no real calls."""
from .http import Client

client = Client("salesforce")


def login_with_password():
    return client.post("/services/Soap/u/59.0")


def test_legacy_connection():
    return client.post("/services/Soap/u/59.0")


def search_records():
    return client.get("/services/data/v62.0/query")
