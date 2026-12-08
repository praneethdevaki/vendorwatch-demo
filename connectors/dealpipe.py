"""Demo dealpipe connector (made-up vendor)."""
from .http import Client

client = Client("dealpipe")


def search_deals():
    return client.get("/v1/deals")


def get_deal(record_id):
    return client.get("/v1/deals/{id}")


def create_person():
    return client.post("/v1/persons")


def update_person(record_id):
    return client.put("/v1/persons/{id}")


def list_pipelines():
    return client.get("/v2/pipelines")
