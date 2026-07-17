import re
from urllib.parse import quote

from app import create_app
from app.extensions import db
from app.models.medicine import Medicine


DEFAULT_IMAGE = "https://images.unsplash.com/photo-1576091160550-2173dba999ef?auto=format&fit=crop&w=800&q=80"


def choose_image_for_name(name):
    if not name:
        return DEFAULT_IMAGE

    lowered = name.lower()
    cleaned = re.sub(r"[^a-z0-9]+", " ", lowered).strip()
    tokens = [token for token in cleaned.split() if token and token not in {"and", "the", "for", "with", "of"}]

    if any(keyword in lowered for keyword in ["syrup", "suspension", "solution", "liquid", "drops", "drop", "mixture", "oral"]):
        base_query = "medical syrup"
    elif any(keyword in lowered for keyword in ["tablet", "tab", "capsule", "caplet", "pill", "pills", "softgel", "tabs"]):
        base_query = "medical tablets"
    elif any(keyword in lowered for keyword in ["cream", "ointment", "gel", "lotion", "salve", "balm"]):
        base_query = "medical cream"
    elif any(keyword in lowered for keyword in ["bandage", "gauze", "plaster", "cotton", "swab", "tape", "adhesive"]):
        base_query = "medical bandage"
    elif any(keyword in lowered for keyword in ["inject", "injection", "ampoule", "vial", "vaccine", "needle", "syringe", "insulin"]):
        base_query = "medical syringe"
    elif any(keyword in lowered for keyword in ["inhaler", "nebulizer", "asthma", "respiratory", "breathing"]):
        base_query = "medical inhaler"
    elif any(keyword in lowered for keyword in ["baby", "feeding", "bottle", "nipple", "pacifier", "diaper"]):
        base_query = "baby bottle"
    else:
        base_query = "medical medicine"

    if tokens:
        query_terms = [base_query] + tokens[:2]
        query = " ".join(query_terms)
    else:
        query = base_query

    return f"https://source.unsplash.com/featured/800x800/?{quote(query)}"


def populate_medicine_images():
    app = create_app()
    with app.app_context():
        medicines = Medicine.query.all()
        updated_count = 0

        for medicine in medicines:
            intended_image = choose_image_for_name(medicine.name)
            if medicine.image_url != intended_image:
                medicine.image_url = intended_image
                db.session.add(medicine)
                updated_count += 1

        db.session.commit()
        print(f"Updated {updated_count} medicines with real photo URLs")


if __name__ == '__main__':
    populate_medicine_images()
