from app import create_app
from app.extensions import db
from app.models.medicine import Medicine

app = create_app()

# Image URLs by category
IMAGES = {
    "bandage": "https://images.unsplash.com/photo-1583947215259-38e31be8751f?w=400",
    "tablet": "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?w=400",
    "syrup": "https://images.unsplash.com/photo-1550572017-edd951aa8f72?w=400",
    "injection": "https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=400",
    "cream": "https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=400",
    "drops": "https://images.unsplash.com/photo-1587854692152-cbe660dbde88?w=400",
    "inhaler": "https://images.unsplash.com/photo-1576671081837-49000212a370?w=400",
    "baby": "https://images.unsplash.com/photo-1515488042361-ee00e0ddd4e4?w=400",
    "vitamin": "https://images.unsplash.com/photo-1616671276441-2f2c277b8bf6?w=400",
    "default": "https://images.unsplash.com/photo-1471864190281-a93a3070b6de?w=400",
}

def get_image(name):
    n = name.lower()
    if any(x in n for x in ["bandage", "gauze", "plaster", "cotton", "dressing"]):
        return IMAGES["bandage"]
    if any(x in n for x in ["syrup", "suspension", "linctus", "liquid", "solution", "drops"]):
        return IMAGES["syrup"]
    if any(x in n for x in ["injection", "inj", "infusion", "vial", "amp"]):
        return IMAGES["injection"]
    if any(x in n for x in ["cream", "oint", "gel", "lotion"]):
        return IMAGES["cream"]
    if any(x in n for x in ["inhaler", "evohaler", "nebul"]):
        return IMAGES["inhaler"]
    if any(x in n for x in ["baby", "infant", "paed", "toto", "nappy", "feeding"]):
        return IMAGES["baby"]
    if any(x in n for x in ["vitamin", "multivit", "supplement", "omega", "folic", "iron"]):
        return IMAGES["vitamin"]
    return IMAGES["tablet"]

def get_category(name):
    n = name.lower()
    if any(x in n for x in ["bandage", "gauze", "plaster", "cotton", "dressing", "glove", "syringe", "cannula", "catheter", "suture", "giving set", "scalp vein", "lancet"]):
        return "Medical Supplies"
    if any(x in n for x in ["amoxicillin", "amoxil", "ampiclox", "augmentin", "azithromycin", "ciprofloxacin", "metronidazole", "doxycycline", "flucloxacillin", "cephalexin", "cefixime", "ceftriaxone", "cefuroxime", "clindamycin", "clarithromycin", "levofloxacin", "tetracycline", "nitrofurantoin", "norfloxacin", "amoklavin", "acinet", "claxy", "zinnat", "zithromax", "rocephin", "flagyl", "cotri", "biotrim", "cipladon", "finemox", "kamoxiclav", "leflox", "flamox", "drox", "gramocef", "cefuroxime", "aminosidine", "clarie", "claritek", "clarithromycin", "zaha", "agycin", "azithrin", "zithrox"]):
        return "Antibiotics"
    if any(x in n for x in ["coartem", "lonart", "artemether", "artesunate", "artequick", "fansidar", "quinine", "malodar", "dazel", "p-alaxin", "lum artem", "natoa", "triokit"]):
        return "Malaria"
    if any(x in n for x in ["paracetamol", "ibuprofen", "diclofenac", "tramadol", "brufen", "brustan", "panadol", "ponstan", "mefanamic", "ketesse", "ketorolac", "piroxicam", "meloxicam", "indomethacin", "celecoxib", "etoricoxib", "aceclofenac", "cataflam", "voltfast", "tramacet", "betapyn", "action analgesic", "mara moja", "contus", "dynapar", "enzoflam", "ibucap", "ibugesic", "ibumex", "gofen", "anamol", "cetamol", "parol", "adol", "gacet", "ace 250", "brustan", "parabuzz", "pcm"]):
        return "Pain Relief"
    if any(x in n for x in ["omeprazole", "esomeprazole", "pantoprazole", "lansoprazole", "rabeprazole", "omis", "risek", "nexium", "esomac", "esofag", "esopride", "esose", "pan 40", "pantocid", "pantogerd", "gastro", "gaviscon", "nilacid", "relcer", "ulgicid", "magsim", "alugel", "aprazole", "proloc", "sabezole", "lanzol", "erostin", "gastrokit", "gastroplus", "gastrokid", "helicure", "esoclam", "laekit", "sign kit", "surekit", "l-sign"]):
        return "Digestive Health"
    if any(x in n for x in ["metformin", "glucomet", "glucophage", "glibenclamide", "nogluc", "diamicron", "galvus", "treviamet", "empiget", "evania", "insulin", "actrapid", "mixtard", "oncall", "blood lancet", "microfine", "insulin syringe"]):
        return "Diabetes"
    if any(x in n for x in ["amlodipine", "amlozaar", "amlozest", "enalapril", "atenolol", "bisoprolol", "carvedilol", "propranolol", "hydrochlorothiazide", "nifedipine", "lisinopril", "losartan", "telmisartan", "valsartan", "nebilong", "carditan", "cardinol", "natrilix", "labetalol", "methyldopa", "hydopa", "telmi", "lortan", "presartan", "prenor", "safetelmi", "exforge", "amlozaar", "telgood"]):
        return "Blood Pressure"
    if any(x in n for x in ["cetirizine", "loratadine", "chlorpheniramine", "promethazine", "fexet", "aerius", "clarityne", "claritine", "piriton", "atrizin", "levocetrizine", "glencet", "flamoset", "vilestamine", "lorhistina", "alerfree", "alercheck", "celestamine", "lorabil"]):
        return "Allergy"
    if any(x in n for x in ["salbutamol", "ventolin", "budecort", "seretide", "foralin", "azmasol", "combivent", "nebzmart", "inhaler", "montelukast", "levolukast", "lmontus", "montallerg", "montel", "monteru", "montiget", "vokast", "aeron"]):
        return "Respiratory"
    if any(x in n for x in ["vitamin", "folic acid", "ferrous", "iron", "zinc", "calcium", "multivit", "omega", "scotts", "seven seas", "wellbaby", "wellkid", "wellwoman", "pregnacare", "feroglobin", "ranferon", "byofer", "hemoforce", "astymin", "dynamogen", "orofer", "saferon", "tot hema", "ideos", "osteocare", "purecal", "ozical", "sara d3", "ezeevit", "c-vitan", "ascorbic", "vitamin b", "vitamin c", "vitamin d", "vitamin k"]):
        return "Vitamins & Supplements"
    if any(x in n for x in ["hydrocortisone", "betamethasone", "clotrimazole", "miconazole", "ketoconazole", "terbinafine", "fluconazole", "candid", "funbact", "betason", "elycort", "cosvate", "momate", "dermovate", "beclomin", "clozole", "bulkot", "intamine", "norash", "mediven", "flazine", "dermazine", "dermofix", "pharmasal", "whitefields", "tetracycline skin", "mupiban", "fucidin", "fusiderm", "anomex", "zupricin", "terbibact", "clotrine", "hilderm", "panderm", "xtraderm", "scarin", "beclomin", "tacrovate", "elica", "melacare"]):
        return "Skin Care"
    if any(x in n for x in ["feeding bottle", "nipple", "pacifier", "breast pump", "baby joy", "baby oil", "baby powder", "baby shampoo", "gripe water", "bonnisan", "infacol", "neopeptine", "babymol", "calpol", "anamol", "bepanthen", "sudocream", "sudo", "nappy", "cotton bud", "nasal aspirator", "bonjela", "biogaia", "wellbaby", "aptamil", "nan milk", "sma", "cow gate", "liptomil", "pediasure", "mamalait", "aquaphor", "aryuv", "softcare wipes", "baby wipes"]):
        return "Baby & Mother Care"
    if any(x in n for x in ["eye drop", "eye oint", "ear drop", "otrivin", "nasal", "boric acid", "gentamycin eye", "ciproken", "ceprolen", "oculast", "lubtears", "refresh tears", "systane", "optive", "patanol", "olopat", "maxidex", "maxitrol", "predforte", "tobradex", "eyfem", "nepaflam", "optipred", "apdrops", "lumercare", "pharmamoicell"]):
        return "Eye & Ear Care"
    if any(x in n for x in ["femiplan", "microgynon", "postinor", "gestinor", "yasmin", "lydia", "safe 72", "primolut", "duphaston", "cabergoline", "bromocriptine", "ovacare", "fertilion", "promimba", "m2 tone", "polygynax", "gynaforte", "candid v", "vagid", "vagiduo", "vigiduo", "clotrimazole pessary", "emcon"]):
        return "Women's Health"
    if any(x in n for x in ["dextrose", "normal saline", "ringers", "potassium chloride", "sodium bicarbonate", "water for injection", "hypertonic", "dopamine", "noradrenaline", "adrenaline", "atropine", "lignocaine", "diazepam", "hydrocortisone inj", "dexamethasone inj", "furosemide inj", "frusemide inj", "gentamycin inj", "ondansetron inj", "metoclopramide inj", "buscopan inj", "omeprazole inj", "esomeprazole inj", "ceftriaxone", "amoxiclav inj", "artesunate inj", "iron sucrose", "calcium gluconate", "vitamin k inj", "vitamin b inj", "texakind", "tranexamic"]):
        return "IV & Injections"
    if any(x in n for x in ["colgate", "sensodyne", "toothbrush", "mouthwash", "betadine mouth", "andolex", "deltarine", "chlorodin", "dentogel", "remidin", "peardine", "sonatec", "chx mouthwash", "touch and go"]):
        return "Dental Care"
    if any(x in n for x in ["korean", "serum", "toner", "cleanser", "sunscreen", "sun cream", "sun gel", "essence", "ampoule", "snail", "centella", "niacinamide", "hyaluronic", "azelaic", "glycolic", "vitamin c serum", "glow", "brightening", "cerave", "la roche", "ordinary", "anua", "cosrx", "birch", "peach", "rice", "red bean", "ground rice", "seoul", "dynasty", "revive eye", "beta panthenol", "mighty bamboo", "salicylic acid cleanser", "low ph", "heartleaf", "madagascar", "galactomyces", "relief sun", "wonder releaf", "releif sun"]):
        return "Skincare & Beauty"
    return "General Medicine"

medicines_batch1 = [
    # Bandages & Medical Supplies
    ('CREPE BANDAGE 2"*5YARDS', 50.0, 48, False),
    ('CREPE BANDAGE 4"', 100.0, 43, False),
    ('CREPE BANDAGE 6"', 150.0, 0, False),
    ('GAUZE SWABS 4"*4 STERILE 100S', 50.0, 235, False),
    ('ZINC OXIDE PLASTER 3"', 200.0, 6, False),
    # Medicines A
    ('MYCOPHENOLATE MPHETAS 500MG 10S', 1500.0, 20, True),
    ('120ML FEEDING BOTTLE 0M+', 450.0, 3, False),
    ('2 ML SYRINGE 100S', 10.0, 200, False),
    ('270ML FEEDING BOTTLE 3M+', 450.0, 4, False),
    ('330ML FEEDING BOTTLE 6M+', 750.0, 6, False),
    ('345 RELIEF CREAM', 3300.0, 1, False),
    ('3D WATER BOTTLE 350ML', 450.0, 6, False),
    ('ABZ SUSPENSION 400MG 10ML', 60.0, 20, False),
    ('ABZ TABS 400MG 1S', 50.0, 7, False),
    ('ACE 250MG PCM SUPPOSITORIES 10S', 50.0, 25, False),
    ('ACECLOFENAC ACEPAR SP TABS 100MG 10S', 50.0, 15, True),
    ('ACEPAR MR TABS', 60.0, 42, True),
    ('ACETAL MR TABS 100S', 40.0, 91, True),
    ('ACINET 228/5ML DRY SYRUP 100ML', 400.0, 2, True),
    ('ACINET 457 DRY SYRUP 100ML', 500.0, 5, True),
    ('ACINET 625MG TABLETS 10S', 500.0, 8, True),
    ('ACINET TABS 1G 10S', 600.0, 5, True),
    ('ACLOSARA MR TABS 10S', 50.0, 44, True),
    ('ACLOSARA P SYRUP 60ML', 700.0, 3, True),
    ('ACLOSARA P TABS 10S', 50.0, 25, True),
    ('ACNESOL CREAM 25GM', 300.0, 1, False),
    ('ACNESTAR CREAM', 200.0, 0, False),
    ('ACOGERMINA SUSPENSION 10S', 100.0, 3, False),
    ('ACP SP TABS 10S', 50.0, 20, False),
    ('ACTILIFE PAIN RELIEF SPRAY', 800.0, 2, False),
    ('ACTILIFE WOMEN FLORA 15S', 1500.0, 1, False),
    ('ACTION ANALGESIC TABS 100S', 10.0, 82, False),
    ('ACTRAPID VIAL 100IU/10ML', 950.0, 5, True),
    ('ACYCLOVIR TABS 200MG 30S', 300.0, 140, True),
    ('ADOL 250MG SUPPOSITORIES', 60.0, 3, False),
    ('ADOL SUPPOSITORIES 125MG 10S', 50.0, 54, False),
    ('ADOVAS SYRUP 100ML', 450.0, 3, False),
    ('ADULT DIAPERS LARGE', 1500.0, 3, False),
    ('ADVANCED SNAIL MUCIN POWDER ESSENCE 100ML', 2700.0, 12, False),
    ('ADVANCED SNAIL RADIANCE DUAL ESSENCE 80ML', 3000.0, 6, False),
    ('ADVENZA TABS 30S', 2700.0, 1, True),
    ('AERIUS ORAL SOLUTION 0.5MG/ML 60ML', 1500.0, 2, False),
    ('AERIUS ORAL SOLUTION 150ML', 1500.0, 2, False),
    ('AERIUS TABS 30S', 100.0, 27, False),
    ('AERON MONTELUKAST 10MG 10S', 55.0, 0, True),
    ('AIRTAL 100MG TABLETS 10S', 80.0, 20, True),
    ('ALBEN SUSPENSION 10ML', 300.0, 25, False),
    ('ALCOF SYRUP 100ML', 200.0, 4, False),
    ('ALCOF SYRUP 60ML', 180.0, 2, False),
    ('ALERCHECK 0.1% EYE DROPS', 750.0, 1, False),
    ('ALERFREE TABLETS 10S', 20.0, 2, False),
    ('ALLOPURINOL 100MG 30S', 20.0, 193, True),
    ('ALLOPURINOL 300MG 30S', 25.0, 60, True),
    ('ALUGEL SUSPENSION 100ML', 300.0, 3, False),
    ('ALWAYS BLUE PADS', 130.0, 19, False),
    ('ALWAYS SOFTCARE PADS', 100.0, 0, False),
    ('AMARYL TABS 2MG 30S', 2350.0, 1, True),
    ('AMBROX SYRUP 100ML', 300.0, 3, False),
    ('AMINOSIDINE 125MG/5ML SYRUP', 600.0, 5, True),
    ('AMINOSIDINE 250MG 20S', 1100.0, 38, True),
    ('AMITRIPTYLINE 25MG TABS', 10.0, 85, True),
    ('AMLOZAAR TABS 30S', 80.0, 37, True),
    ('AMLOZAAR H TABS 30S', 80.0, 79, True),
    ('AMLOZEST 10MG TABS 30S', 40.0, 170, True),
    ('AMLOZEST 5MG TABS 30S', 35.0, 2, True),
    ('AMOKLAVIN 1GM 14S', 1400.0, 0, True),
    ('AMOKLAVIN 457MG/5ML 70ML', 950.0, 8, True),
    ('AMOKLAVIN 625MG 14S', 950.0, 0, True),
    ('AMOKLAVIN 642.9MG SYRUP 100ML', 1100.0, 0, True),
    ('AMOKLAVIN ES 642MG SYRUP', 1300.0, 0, True),
    ('AMOXICILLIN 500MG CAPS 100S', 10.0, 356, True),
    ('AMOXICLAV INJECTION 1.2G', 600.0, 3, True),
    ('AMOXIL FORTE CAPS 500MG', 35.0, 4736, True),
    ('AMOXIL SYRUP 125MG/5ML 100ML', 800.0, 6, True),
    ('AMOXIL SYRUP FORTE 250MG/5ML 100ML', 950.0, 5, True),
    ('AMOXYCILLIN CAPS 250MG', 10.0, 509, True),
    ('AMPICLOX 500MG 100S', 10.0, 465, True),
    ('AMPICLOX NEONATAL DROPS 10ML', 300.0, 0, True),
    ('AMPICLOX NEONATAL ORIGINAL', 600.0, 20, True),
    ('ANAMIL MEFANAMIC ACID CAPSULES', 10.0, 20, False),
    ('ANAMOL SUSPENSION 120MG/5ML 100ML', 400.0, 5, False),
    ('ANDOLEX-C ORAL RINSE 200ML', 2200.0, 2, False),
    ('ANDOLEX-C SPRAY 30ML', 1900.0, 1, False),
    ('ANOMEX OINTMENT 30G', 1000.0, 3, True),
    ('ANOMEX SUPPOSITORIES 5S', 90.0, 5, True),
    ('ANUA CERAMIDE PANTHENOL MOISTURE BARRIER CREAM 100ML', 3700.0, 6, False),
    ('ANUA NIACINAMIDE 10 TXA 4 SERUM 30ML', 3500.0, 0, False),
    ('ANUSOL OINTMENT 25G', 1100.0, 5, False),
    ('ANUSOL SUPPOSITORIES 12S', 90.0, 14, False),
    ('APDROPS EYE DROPS', 850.0, 1, False),
    ('APDYL H SYRUP 100ML', 450.0, 4, False),
    ('APETAMIN SYRUP 200ML', 800.0, 6, False),
    ('APFLU SYRUP 100ML', 300.0, 4, False),
    ('APRAZOLE PLUS ORAL SUSPENSION 20S', 70.0, 26, False),
    ('APTAMIL 1 800G', 3300.0, 0, False),
    ('APTAMIL 2 800G', 3300.0, 4, False),
    ('AQUAPHOR HEALING OINTMENT BABY', 3800.0, 5, False),
    ('AQUASOFT SOAP 75GM', 900.0, 2, False),
    ('ARTEMETHER 20/120 24S', 200.0, 1, True),
    ('ARTEQUICK TABS 4S', 750.0, 5, True),
    ('ARTESUNATE 120MG INJECTION', 600.0, 9, True),
    ('ARTESUNATE 60MG INJECTION', 600.0, 10, True),
    ('ARYUV BABY WIPES', 250.0, 11, False),
]

with app.app_context():
    count = 0
    for item in medicines_batch1:
        name, price, stock, rx = item
        m = Medicine(
            name=name,
            price=price,
            stock=stock,
            requires_prescription=rx,
            category=get_category(name),
            image_url=get_image(name),
            description=f"{name} — available at Nazeem Family Care Pharmacy.",
        )
        db.session.add(m)
        count += 1
    db.session.commit()
    print(f"✅ Batch 1: {count} medicines seeded")
