import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.api.payments.routes import extract_payment_payload


def test_extract_payment_payload_returns_dict_for_json_body(monkeypatch):
    class DummyRequest:
        def __init__(self):
            self.json_data = {"phone_number": "0712345678", "amount": 1000}
            self.form_data = None

        def get_json(self, silent=False):
            return self.json_data

        @property
        def form(self):
            return self.form_data

    dummy = DummyRequest()
    monkeypatch.setattr("app.api.payments.routes.request", dummy)

    assert extract_payment_payload() == {"phone_number": "0712345678", "amount": 1000}


def test_extract_payment_payload_falls_back_to_form_data(monkeypatch):
    class DummyRequest:
        def __init__(self):
            self.json_data = None
            self.form_data = {"phone_number": "0712345678", "amount": "1500"}

        def get_json(self, silent=False):
            return self.json_data

        @property
        def form(self):
            return self.form_data

    dummy = DummyRequest()
    monkeypatch.setattr("app.api.payments.routes.request", dummy)

    assert extract_payment_payload() == {"phone_number": "0712345678", "amount": "1500"}
