"""Demo shopstream connector (made-up vendor)."""
from .http import Client

client = Client("shopstream")


def new_order_trigger():
    return client.get("/2025-01/orders")


def update_inventory(record_id):
    return client.put("/2025-01/inventory/{id}")


def list_products():
    return client.get("/2025-01/products")
