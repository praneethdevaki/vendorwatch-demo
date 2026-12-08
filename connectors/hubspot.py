"""Mock HubSpot connector for a demo. Not affiliated with HubSpot; makes no real calls."""
from .http import Client

client = Client("hubspot")


def connect_account():
    return client.post("/oauth/v1/token")


def refresh_access_token():
    return client.post("/oauth/v1/token")


def test_connection():
    return client.get("/oauth/v1/access-tokens/{token}")


def search_contacts():
    return client.post("/crm/v3/objects/contacts/search")
