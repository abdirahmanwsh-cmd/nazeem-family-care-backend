import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from medicine_image_enricher import find_matching_db_image


def test_find_matching_db_image_prefers_exact_normalized_match():
    medicine_rows = [
        {"name": "Paracetamol 500mg", "image_url": "https://example.com/paracetamol.jpg"},
        {"name": "Insulin Syringe 100U", "image_url": "https://example.com/insulin.jpg"},
    ]

    assert find_matching_db_image("PARACETAMOL 500MG", medicine_rows) == "https://example.com/paracetamol.jpg"
    assert find_matching_db_image("insulin syringe", medicine_rows) == "https://example.com/insulin.jpg"


def test_find_matching_db_image_returns_none_for_no_match():
    medicine_rows = [{"name": "Amoxicillin 250mg", "image_url": "https://example.com/amoxicillin.jpg"}]

    assert find_matching_db_image("Vitamin C", medicine_rows) is None
