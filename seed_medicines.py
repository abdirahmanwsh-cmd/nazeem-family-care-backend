from app import create_app
from app.extensions import db
from app.models.medicine import Medicine

app = create_app()

medicines = [
    # Pain Relief
    {
        "name": "Paracetamol 500mg",
        "description": "Used to relieve mild to moderate pain and reduce fever.",
        "price": 10.0, "stock": 500, "category": "Pain Relief",
        "image_url": "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?w=400",
        "requires_prescription": False,
    },
    {
        "name": "Ibuprofen 400mg",
        "description": "Anti-inflammatory used for pain, fever and inflammation.",
        "price": 25.0, "stock": 300, "category": "Pain Relief",
        "image_url": "https://images.unsplash.com/photo-1550572017-edd951aa8f72?w=400",
        "requires_prescription": False,
    },
    {
        "name": "Diclofenac 50mg",
        "description": "Used for joint pain, muscle pain and inflammation.",
        "price": 20.0, "stock": 200, "category": "Pain Relief",
        "image_url": "https://images.unsplash.com/photo-1550572017-edd951aa8f72?w=400",
        "requires_prescription": False,
    },
    {
        "name": "Tramadol 50mg",
        "description": "Strong painkiller for moderate to severe pain.",
        "price": 45.0, "stock": 100, "category": "Pain Relief",
        "image_url": "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?w=400",
        "requires_prescription": True,
    },
    # Antibiotics
    {
        "name": "Amoxicillin 500mg",
        "description": "Antibiotic for chest, ear, throat and urinary infections.",
        "price": 15.0, "stock": 400, "category": "Antibiotics",
        "image_url": "https://images.unsplash.com/photo-1471864190281-a93a3070b6de?w=400",
        "requires_prescription": True,
    },
    {
        "name": "Azithromycin 500mg",
        "description": "Antibiotic for respiratory, skin and sexually transmitted infections.",
        "price": 60.0, "stock": 150, "category": "Antibiotics",
        "image_url": "https://images.unsplash.com/photo-1471864190281-a93a3070b6de?w=400",
        "requires_prescription": True,
    },
    {
        "name": "Ciprofloxacin 500mg",
        "description": "Broad spectrum antibiotic for urinary, gut and skin infections.",
        "price": 30.0, "stock": 200, "category": "Antibiotics",
        "image_url": "https://images.unsplash.com/photo-1471864190281-a93a3070b6de?w=400",
        "requires_prescription": True,
    },
    {
        "name": "Metronidazole 400mg",
        "description": "Used for bacterial and parasitic infections including amoeba and giardia.",
        "price": 12.0, "stock": 300, "category": "Antibiotics",
        "image_url": "https://images.unsplash.com/photo-1471864190281-a93a3070b6de?w=400",
        "requires_prescription": True,
    },
    {
        "name": "Doxycycline 100mg",
        "description": "Antibiotic used for malaria prevention, chest and skin infections.",
        "price": 20.0, "stock": 200, "category": "Antibiotics",
        "image_url": "https://images.unsplash.com/photo-1471864190281-a93a3070b6de?w=400",
        "requires_prescription": True,
    },
    # Malaria
    {
        "name": "Coartem (Artemether/Lumefantrine)",
        "description": "First line treatment for uncomplicated malaria in Kenya.",
        "price": 150.0, "stock": 200, "category": "Malaria",
        "image_url": "https://images.unsplash.com/photo-1587854692152-cbe660dbde88?w=400",
        "requires_prescription": True,
    },
    {
        "name": "Quinine 300mg",
        "description": "Used for severe and complicated malaria treatment.",
        "price": 40.0, "stock": 100, "category": "Malaria",
        "image_url": "https://images.unsplash.com/photo-1587854692152-cbe660dbde88?w=400",
        "requires_prescription": True,
    },
    {
        "name": "Fansidar (Sulfadoxine/Pyrimethamine)",
        "description": "Used for malaria prevention in pregnant women (IPT).",
        "price": 30.0, "stock": 150, "category": "Malaria",
        "image_url": "https://images.unsplash.com/photo-1587854692152-cbe660dbde88?w=400",
        "requires_prescription": True,
    },
    # Digestive Health
    {
        "name": "Omeprazole 20mg",
        "description": "Reduces stomach acid for heartburn, ulcers and acid reflux.",
        "price": 25.0, "stock": 250, "category": "Digestive Health",
        "image_url": "https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=400",
        "requires_prescription": False,
    },
    {
        "name": "ORS Sachets",
        "description": "Oral rehydration salts for dehydration from diarrhea and vomiting.",
        "price": 10.0, "stock": 500, "category": "Digestive Health",
        "image_url": "https://images.unsplash.com/photo-1594736797933-d0501ba2fe65?w=400",
        "requires_prescription": False,
    },
    {
        "name": "Zinc Sulphate 20mg",
        "description": "Used alongside ORS to reduce duration and severity of diarrhea in children.",
        "price": 15.0, "stock": 300, "category": "Digestive Health",
        "image_url": "https://images.unsplash.com/photo-1594736797933-d0501ba2fe65?w=400",
        "requires_prescription": False,
    },
    {
        "name": "Buscopan (Hyoscine) 10mg",
        "description": "Relieves stomach cramps, bloating and irritable bowel syndrome.",
        "price": 20.0, "stock": 200, "category": "Digestive Health",
        "image_url": "https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=400",
        "requires_prescription": False,
    },
    # Diabetes
    {
        "name": "Metformin 500mg",
        "description": "First line medication for type 2 diabetes management.",
        "price": 15.0, "stock": 200, "category": "Diabetes",
        "image_url": "https://images.unsplash.com/photo-1576671081837-49000212a370?w=400",
        "requires_prescription": True,
    },
    {
        "name": "Glibenclamide 5mg",
        "description": "Used to lower blood sugar in type 2 diabetes.",
        "price": 10.0, "stock": 150, "category": "Diabetes",
        "image_url": "https://images.unsplash.com/photo-1576671081837-49000212a370?w=400",
        "requires_prescription": True,
    },
    # Blood Pressure
    {
        "name": "Amlodipine 5mg",
        "description": "Calcium channel blocker for high blood pressure and chest pain.",
        "price": 20.0, "stock": 200, "category": "Blood Pressure",
        "image_url": "https://images.unsplash.com/photo-1576671081837-49000212a370?w=400",
        "requires_prescription": True,
    },
    {
        "name": "Enalapril 10mg",
        "description": "ACE inhibitor used to treat high blood pressure and heart failure.",
        "price": 25.0, "stock": 150, "category": "Blood Pressure",
        "image_url": "https://images.unsplash.com/photo-1576671081837-49000212a370?w=400",
        "requires_prescription": True,
    },
    {
        "name": "Hydrochlorothiazide 25mg",
        "description": "Diuretic used to treat high blood pressure and fluid retention.",
        "price": 10.0, "stock": 200, "category": "Blood Pressure",
        "image_url": "https://images.unsplash.com/photo-1576671081837-49000212a370?w=400",
        "requires_prescription": True,
    },
    # Allergy & Respiratory
    {
        "name": "Cetirizine 10mg",
        "description": "Antihistamine for allergies, hay fever and itchy skin.",
        "price": 15.0, "stock": 300, "category": "Allergy",
        "image_url": "https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=400",
        "requires_prescription": False,
    },
    {
        "name": "Loratadine 10mg",
        "description": "Non-drowsy antihistamine for allergic rhinitis and skin rashes.",
        "price": 20.0, "stock": 250, "category": "Allergy",
        "image_url": "https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=400",
        "requires_prescription": False,
    },
    {
        "name": "Salbutamol Inhaler 100mcg",
        "description": "Relieves asthma and breathing difficulties. Fast acting bronchodilator.",
        "price": 350.0, "stock": 80, "category": "Respiratory",
        "image_url": "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?w=400",
        "requires_prescription": True,
    },
    # Vitamins & Supplements
    {
        "name": "Vitamin C 500mg",
        "description": "Boosts immunity and helps with iron absorption.",
        "price": 30.0, "stock": 400, "category": "Vitamins & Supplements",
        "image_url": "https://images.unsplash.com/photo-1616671276441-2f2c277b8bf6?w=400",
        "requires_prescription": False,
    },
    {
        "name": "Folic Acid 5mg",
        "description": "Essential for pregnant women to prevent neural tube defects.",
        "price": 10.0, "stock": 300, "category": "Vitamins & Supplements",
        "image_url": "https://images.unsplash.com/photo-1616671276441-2f2c277b8bf6?w=400",
        "requires_prescription": False,
    },
    {
        "name": "Ferrous Sulphate 200mg",
        "description": "Iron supplement for treating and preventing iron deficiency anaemia.",
        "price": 10.0, "stock": 300, "category": "Vitamins & Supplements",
        "image_url": "https://images.unsplash.com/photo-1616671276441-2f2c277b8bf6?w=400",
        "requires_prescription": False,
    },
    {
        "name": "Multivitamin Tablets",
        "description": "Daily supplement with essential vitamins and minerals for general health.",
        "price": 50.0, "stock": 300, "category": "Vitamins & Supplements",
        "image_url": "https://images.unsplash.com/photo-1616671276441-2f2c277b8bf6?w=400",
        "requires_prescription": False,
    },
    # Skin
    {
        "name": "Hydrocortisone Cream 1%",
        "description": "Relieves itching, redness and inflammation from skin conditions.",
        "price": 80.0, "stock": 150, "category": "Skin Care",
        "image_url": "https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=400",
        "requires_prescription": False,
    },
    {
        "name": "Clotrimazole Cream 1%",
        "description": "Antifungal cream for ringworm, athlete's foot and candida infections.",
        "price": 90.0, "stock": 120, "category": "Skin Care",
        "image_url": "https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=400",
        "requires_prescription": False,
    },
]

with app.app_context():
    existing = Medicine.query.count()
    if existing == 0:
        for m in medicines:
            db.session.add(Medicine(**m))
        db.session.commit()
        print(f"✅ Seeded {len(medicines)} medicines successfully")
    else:
        print(f"⚠️  Medicines already exist ({existing} found). Skipping seed.")
