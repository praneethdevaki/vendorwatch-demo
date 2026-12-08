"""Fake HTTP client. Nothing here calls a real service."""


class Client:
    def __init__(self, vendor):
        self.vendor = vendor

    def get(self, path, **kw):
        return {"vendor": self.vendor, "method": "GET", "path": path}

    def post(self, path, **kw):
        return {"vendor": self.vendor, "method": "POST", "path": path}

    def put(self, path, **kw):
        return {"vendor": self.vendor, "method": "PUT", "path": path}
