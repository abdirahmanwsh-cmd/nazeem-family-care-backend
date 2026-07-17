from app import create_app
from app.extensions import db
from app.models.medicine import Medicine

app = create_app()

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
    if any(x in n for x in ["bandage", "gauze", "plaster", "cotton", "dressing"]): return IMAGES["bandage"]
    if any(x in n for x in ["syrup", "suspension", "linctus", "liquid", "solution", "drops", "elixir"]): return IMAGES["syrup"]
    if any(x in n for x in ["injection", "inj", "infusion", "vial", "amp"]): return IMAGES["injection"]
    if any(x in n for x in ["cream", "oint", "gel", "lotion"]): return IMAGES["cream"]
    if any(x in n for x in ["inhaler", "evohaler", "nebul"]): return IMAGES["inhaler"]
    if any(x in n for x in ["baby", "infant", "paed", "toto", "nappy", "feeding"]): return IMAGES["baby"]
    if any(x in n for x in ["vitamin", "multivit", "supplement", "omega", "folic", "iron"]): return IMAGES["vitamin"]
    return IMAGES["tablet"]

def get_category(name):
    n = name.lower()
    if any(x in n for x in ["bandage","gauze","plaster","cotton","dressing","glove","syringe","cannula","catheter","suture","giving set","scalp vein","lancet","needle","feeding tube","urine bag","soluset","drug envelope","elastoplast"]): return "Medical Supplies"
    if any(x in n for x in ["amoxicillin","amoxil","ampiclox","augmentin","azithromycin","ciprofloxacin","metronidazole","doxycycline","flucloxacillin","cephalexin","cefixime","ceftriaxone","cefuroxime","clindamycin","clarithromycin","levofloxacin","tetracycline","nitrofurantoin","norfloxacin","amoklavin","acinet","claxy","zinnat","zithromax","rocephin","flagyl","cotri","biotrim","cipladon","finemox","kamoxiclav","leflox","flamox","drox","gramocef","aminosidine","clarie","claritek","zaha","agycin","azithrin","zithrox","secnidazole","ofloxacin","ceftazidime","desefin","aclosara","claranta","augmentin","amoxiclav","cefuroxime ds","acyclovir","univir","griseofulvin","ketoconazole tabs","fluconazole tabs","itraconazole","terbinafine tabs","ivermectol","albendazole","mebendazole","abz","zentel","netazox","nitazoxanide","dazolic","fosfomycin"]): return "Antibiotics"
    if any(x in n for x in ["coartem","lonart","artemether","artesunate","artequick","fansidar","quinine","malodar","dazel","p-alaxin","lum artem","natoa","triokit","laekit","esclam"]): return "Malaria"
    if any(x in n for x in ["paracetamol","ibuprofen","diclofenac","tramadol","brufen","brustan","panadol","ponstan","mefanamic","ketesse","ketorolac","piroxicam","meloxicam","indomethacin","celecoxib","etoricoxib","aceclofenac","cataflam","voltfast","tramacet","betapyn","action analgesic","mara moja","contus","dynapar","enzoflam","ibucap","ibugesic","ibumex","gofen","anamol","cetamol","parol","adol","gacet","ace 250","parabuzz","pcm","rilif","lobak","myospaz","dolact","diclomol","unigan","powergesic","beecox","zulu mr","zulu tabs","acetal mr","acepar","aceclofenac","airtal","etorix","etricox","febo","ketesse","melcam","meloxicam","piroxicam","sumatriptan","deep freeze","deep heat","fastum","lofnac","rufenac","volini","dolor gel","diclogen","diclofenac gel","powergesic gel","actilife pain"]): return "Pain Relief"
    if any(x in n for x in ["omeprazole","esomeprazole","pantoprazole","lansoprazole","rabeprazole","omis","risek","nexium","esomac","esofag","esopride","esose","pan 40","pantocid","pantogerd","gastro","gaviscon","nilacid","relcer","ulgicid","magsim","alugel","aprazole","proloc","sabezole","lanzol","erostin","gastrokit","gastroplus","gastrokid","helicure","sign kit","surekit","l-sign","duphalac","lactulose","lactulac","avolac","movicol","osmolax","dulcolax","senna","glycerin supp","kleen enema","micronema","fibo","skillax","reme-d","buscopan","cyclopam","domperidone","metoclopramide","ondansetron","emitino","emitoss","emefilm","emitos","natoa","novogermina","entamaxin","enterogermina","floranorm","gastrokid","peptica","relcer","gastro gel","nilacid","ulgicid","magsim","alugel"]): return "Digestive Health"
    if any(x in n for x in ["metformin","glucomet","glucophage","glibenclamide","nogluc","diamicron","galvus","treviamet","empiget","evania","insulin","actrapid","mixtard","oncall","microfine","insulin syringe","amaryl"]): return "Diabetes"
    if any(x in n for x in ["amlodipine","amlozaar","amlozest","enalapril","atenolol","bisoprolol","carvedilol","propranolol","hydrochlorothiazide","nifedipine","losartan","telmisartan","nebilong","carditan","cardinol","natrilix","labetalol","methyldopa","hydopa","telmi","lortan","presartan","prenor","safetelmi","exforge","telgood","spironolactone","spillar","frusemide","furosemide","lasix","daflon","warfarin","ascard","aspirin","lipitor","avastatin","avastatin","rostat","rozavel","aztor","vasta"]): return "Blood Pressure"
    if any(x in n for x in ["cetirizine","loratadine","chlorpheniramine","promethazine","fexet","aerius","clarityne","claritine","piriton","atrizin","levocetrizine","glencet","flamoset","vilestamine","lorhistina","alerfree","alercheck","celestamine","lorabil","cetrizine","cetzan","galcet"]): return "Allergy"
    if any(x in n for x in ["salbutamol","ventolin","budecort","seretide","foralin","azmasol","combivent","nebzmart","inhaler","montelukast","levolukast","lmontus","montallerg","montel","monteru","montiget","vokast","aeron","rhinathiol","rhinaphyto","benylin","bromsal","brozelin","coscof","dacof","dacold","alcof","contus","flugone","lacof","menthodex","tricohist","tridex","upacof","zecuf","ascoril","good morning lung","karvin","karvol","salbutamol syrup","sekrol","telova","homagon","cypon","cypro b","becoactin","apflu","benaflu","cadistin","delased","fenplus","flucoldex","gypon","herbigor","ibugesic","ibumex","mymin","rhizin","vastamin","zefcolin","contus plus","contus paed"]): return "Respiratory"
    if any(x in n for x in ["vitamin","folic acid","ferrous","iron","zinc","calcium","multivit","omega","scotts","seven seas","wellbaby","wellkid","wellwoman","pregnacare","feroglobin","ranferon","byofer","hemoforce","astymin","dynamogen","orofer","saferon","tot hema","ideos","osteocare","purecal","ozical","sara d3","ezeevit","c-vitan","ascorbic","vitamin b","vitamin c","vitamin d","vitamin k","ginsomin","perfectil","renovit","neurocare","pronerve","nervilin","neuro-forte","gabanerve","pregabalin","multi-well","multinerve","myoatom","tres orix","trimetabol","cypon","cypro b","becoactin","apetamin","bonnisan","abidec","wellbaby","wellkid","scotts","seven seas","ranferon","feroglobin","byofer","hemoforce","astymin","dynamogen","orofer","saferon","tot hema","ideos","osteocare","purecal","ozical","mz cal","mz-cal","cartil","cartilife","cartil omega","eposoft","osteocerin","jamieson","magnesium","omega"]): return "Vitamins & Supplements"
    if any(x in n for x in ["hydrocortisone cream","betamethasone","clotrimazole","miconazole","ketoconazole cream","terbinafine cream","candid","funbact","betason","elycort","cosvate","momate","dermovate","beclomin","clozole","bulkot","intamine","norash","mediven","flazine","dermazine","dermofix","pharmasal","whitefields","tetracycline skin","mupiban","fucidin","fusiderm","anomex","zupricin","terbibact","clotrine","hilderm","panderm","xtraderm","scarin","tacrovate","elica","melacare","calamine","benzyl benzoate","tetmosol","scabees","scabion","liceoma","tineahit","grabacin","mebo","emulsifying","liquid paraffin","castor oil","heel cream","ketoplus shampoo","ketoconazole shampoo","hazellic","aquasoft","oilatum","epimax","epimol","epimax plus","sudo cream","sudocream","bepanthen","hydrocortisone","betadine","povidone","tincture","methylated spirit","surgical spirit"]): return "Skin Care"
    if any(x in n for x in ["feeding bottle","nipple","pacifier","breast pump","baby joy","baby oil","baby powder","baby shampoo","gripe water","bonnisan","infacol","neopeptine","babymol","calpol","anamol","bepanthen nappy","sudocream","sudo cream","nappy","cotton bud","nasal aspirator","bonjela","biogaia","wellbaby","aptamil","nan milk","sma","cow gate","liptomil","pediasure","mamalait","aquaphor","aryuv","softcare wipes","baby wipes","maternity pad","sanitary pad","abidec","beta gripe","woodwards gripe","gripe water","drinking cup","teether","bottle brush","silicone feeder","feeding tube"]): return "Baby & Mother Care"
    if any(x in n for x in ["eye drop","eye oint","ear drop","otrivin","nasal drop","nasal spray","boric acid","gentamycin eye","ciproken","ceprolen","oculast","lubtears","refresh tears","systane","optive","patanol","olopat","maxidex","maxitrol","predforte","tobradex","eyfem","nepaflam","optipred","apdrops","lumercare","pharmamoicell","flona","momate nasal","otobiotic","otorex","probeta","ciproglax","apdyl","nasal relief","bennett","normal saline nasal"]): return "Eye & Ear Care"
    if any(x in n for x in ["femiplan","microgynon","postinor","gestinor","yasmin","lydia","safe 72","primolut","duphaston","cabergoline","bromocriptine","ovacare","fertilion","promimba","m2 tone","polygynax","gynaforte","candid v","vagid","vagiduo","vigiduo","clotrimazole pessary","emcon","microgynon fe","letroz","auziflora","acogermina"]): return "Women's Health"
    if any(x in n for x in ["dextrose","normal saline 500","ringers","potassium chloride","sodium bicarbonate","water for injection","hypertonic","dopamine","noradrenaline","atropine inj","lignocaine","diazepam","hydrocortisone inj","dexamethasone inj","furosemide inj","frusemide inj","gentamycin inj","ondansetron inj","metoclopramide inj","buscopan inj","omeprazole inj","esomeprazole inj","ceftriaxone","amoxiclav inj","artesunate inj","iron sucrose","calcium gluconate","vitamin k inj","vitamin b inj","texakind","tranexamic","labetalol inj","diprofos","ketesse inj","ketorolac inj","tramadol inj","diclofenac inj","chlorpheniramine inj","promethazine inj","atropine drops","fluconazole infusion","metronidazole infusion","levofloxacin iv","ciprofloxacin inj","paracetamol infusion","ceftazidime inj","desefin inj","noradrenaline","dopamine","ondansetron 4mg","ondansetron 8mg"]): return "IV & Injections"
    if any(x in n for x in ["colgate","sensodyne","toothbrush","mouthwash","betadine mouth","andolex","deltarine","chlorodin","dentogel","remidin","peardine","sonatec","chx mouthwash","touch and go","strepsils","throat"]): return "Dental Care"
    if any(x in n for x in ["serum","toner","cleanser","sun cream","sun gel","essence","ampoule","snail","centella","niacinamide","hyaluronic","azelaic","glycolic","glow","brightening","cerave","la roche","ordinary","anua","birch","peach","rice","red bean","ground rice","seoul","dynasty","revive eye","beta panthenol","mighty bamboo","salicylic acid cleanser","low ph","heartleaf","madagascar","galactomyces","relief sun","wonder releaf","glutathione","korean"]): return "Skincare & Beauty"
    return "General Medicine"

medicines_batch2 = [
    ("ASCARD 75MG TABS 30S", 10.0, 241, False),
    ("ASCORBIC ACID TABS 100MG 100S", 5.0, 445, False),
    ("ASCORIL D 100ML", 550.0, 8, False),
    ("ASCORIL EXPECTORANT 100ML", 400.0, 3, False),
    ("ASCORIL EXPECTORANT 200ML", 550.0, 2, False),
    ("ASHTON AND PARSONS POWDER 20S", 50.0, 6, False),
    ("ASTYMIN LIQUID 200ML", 750.0, 7, False),
    ("ATENOLOL 50MG 30S", 10.0, 6, True),
    ("ATM SUSPENSION 200MG 15ML", 350.0, 5, True),
    ("ATM TABS 500MG 3S", 450.0, 7, True),
    ("ATRIZIN SYRUP 60ML", 300.0, 6, False),
    ("ATROPINE 0.6MG/1ML INJECTION", 200.0, 10, True),
    ("ATROPINE 1MG/ML INJECTION", 200.0, 4, True),
    ("ATROPINE DROPS 5ML", 500.0, 1, True),
    ("AUGMENTIN 375MG TABS 20S", 1700.0, 2, True),
    ("AUGMENTIN 457MG/5ML SUSPENSION 70ML", 1400.0, 0, True),
    ("AUGMENTIN 625MG 14S", 1400.0, 5, True),
    ("AUGMENTIN BD SYRUP 228MG/5ML 70ML", 900.0, 6, True),
    ("AUGMENTIN SYRUP 600/42.9MG 100ML", 2500.0, 1, True),
    ("AUGMENTIN TABS 1G 14S", 1650.0, 4, True),
    ("AUZIFLORA V CAPS", 1600.0, 1, False),
    ("AVASTATIN 10MG TABS 28S", 20.0, 18, True),
    ("AVASTATIN 20MG TABS 28S", 20.0, 56, True),
    ("AVASTATIN 40MG TABS 30S", 30.0, 90, True),
    ("AVOLAC SOLUTION 100ML", 500.0, 1, False),
    ("AVOLAC SOLUTION 200ML", 600.0, 3, False),
    ("AZELAIC ACID 10 HYALURON REDNESS SOOTHING SERUM 30ML", 3700.0, 8, False),
    ("AZITHROMYCIN 250MG TABS 6S", 250.0, 8, True),
    ("AZITHROMYCIN 500MG TABS 3S", 200.0, 27, True),
    ("AZITHROMYCIN 500MG TABS ZAHA", 350.0, 17, True),
    ("AZMASOL HFA INHALER", 500.0, 5, True),
    ("AZTOR 20MG TABS 50S", 2600.0, 1, True),
    ("BABY JOY NO2 DIAPERS", 1250.0, 1, False),
    ("BABY JOY NO3 DIAPERS", 1250.0, 3, False),
    ("BABY JOY NO4 DIAPERS", 1250.0, 3, False),
    ("BABY JOY NO5 DIAPERS", 1250.0, 5, False),
    ("BABY OIL 200ML", 250.0, 2, False),
    ("BABY POWDER", 200.0, 2, False),
    ("BABY SHAMPOO 200ML", 220.0, 2, False),
    ("BABYMOL SUSPENSION 100ML", 400.0, 10, False),
    ("BECLOMIN OINTMENT 15GM", 250.0, 17, True),
    ("BECOACTIN SYRUP 200ML", 550.0, 9, False),
    ("BECOACTIN TABS 30S", 25.0, 89, False),
    ("BEECOX MR TABS 10S", 120.0, 64, True),
    ("BENAFLU TOTO SYRUP 100ML", 300.0, 5, False),
    ("BENAFLU TOTO SYRUP 60ML", 250.0, 3, False),
    ("BENYLIN DRY COUGH 100ML", 900.0, 3, False),
    ("BENYLIN EXPECTORANT 100ML", 950.0, 6, False),
    ("BENYLIN PAEDIATRIC SYRUP", 1050.0, 6, False),
    ("BENZYL BENZOATE 100ML", 200.0, 5, False),
    ("BEPANTHEN NAPPY CARE OINTMENT 30GM", 1400.0, 2, False),
    ("BEPANTHEN OINTMENT 30G", 1100.0, 5, False),
    ("BETA GRIPE WATER 100ML", 250.0, 4, False),
    ("BETA GRIPE WATER 60ML", 200.0, 3, False),
    ("BETA PANTHENOL REPAIR CREAM 50ML", 3800.0, 8, False),
    ("BETADINE MOUTH WASH GARGLE 125ML", 950.0, 2, False),
    ("BETAFEN PLUS SYRUP 60ML", 200.0, 3, False),
    ("BETAFEN PLUS SYRUP 100ML", 250.0, 7, False),
    ("BETAPYN TABS 18S", 50.0, 87, False),
    ("BETASERC 24MG TABS", 55.0, 178, True),
    ("BETASERC 8MG TABS", 60.0, 96, True),
    ("BETASON CREAM 15GM", 250.0, 7, False),
    ("BIOGAIA PROTECTIS BABY DROPS 5ML", 2100.0, 2, False),
    ("BIOGAIA PROTECTIS CHEWABLE TAB", 1200.0, 2, False),
    ("BIOTRIM SYRUP 50ML", 300.0, 4, True),
    ("BIRCH 70 MOISTURE BOOSTING CREAM 50ML", 3200.0, 6, False),
    ("BISOPROLOL 5MG TABS 28S", 10.0, 74, True),
    ("BLOOD LANCETS 100S", 300.0, 239, False),
    ("BONJELA TEETHING GEL 15GM", 1400.0, 4, False),
    ("BONNISAN LIQUID 120ML", 750.0, 3, False),
    ("BORIC ACID EAR DROPS 10ML", 250.0, 7, False),
    ("BROMOCRIPTINE TABS 30S", 40.0, 30, True),
    ("BROMSAL EXPECTORANT 100ML", 350.0, 5, False),
    ("BROZELIN EXPECTORANT SYRUP 100ML", 400.0, 5, False),
    ("BRUFEN PAEDIATRIC SUSPENSION 100ML", 900.0, 3, False),
    ("BRUSTAN SUSPENSION 100ML", 400.0, 11, False),
    ("BRUSTAN TABS 10S", 20.0, 109, False),
    ("BUDECORT 100MCG INHALER", 1000.0, 3, True),
    ("BUDECORT 200MCG INHALER", 1300.0, 2, True),
    ("BULKOT B CREAM", 200.0, 4, False),
    ("BULKOT CREAM", 200.0, 2, False),
    ("BULKOT MIXI CREAM 20GM", 250.0, 8, False),
    ("BUSCOPAN INJECTION 20MG", 200.0, 23, True),
    ("BUSCOPAN PLUS TABS 40S", 70.0, 18, False),
    ("BUSCOPAN TABS ORIGINAL 50S", 45.0, 92, False),
    ("BYOFER LIQUID 200ML", 500.0, 4, False),
    ("C-VITAN Z VITAMIN C WITH ZINC", 600.0, 11, False),
    ("CABERGOLINE TAB 0.5MG", 750.0, 6, True),
    ("CADISTIN EXPECTORANT 100ML", 250.0, 3, False),
    ("CALAMINE LOTION 100ML", 100.0, 7, False),
    ("CALCIUM GLUCONATE INJECTION", 500.0, 5, True),
    ("CALPOL INFANT SUSPENSION 60ML", 350.0, 14, False),
    ("CALPOL SUSPENSION 100ML", 450.0, 3, False),
    ("CANDID B CREAM 30GM", 500.0, 6, False),
    ("CANDID CREAM 20GM", 450.0, 3, False),
    ("CANDID EAR DROPS", 400.0, 1, False),
    ("CANDID POWDER 30G", 500.0, 4, False),
    ("CANDID V-3 VAGINAL PESSARY 3S", 550.0, 4, True),
    ("CANDID V-6 VAGINAL PESSARY 6S", 600.0, 4, True),
    ("CANDID V1 VAGINAL PESSARY", 550.0, 3, True),
    ("CANDID VAGINAL GEL", 550.0, 3, True),
    ("CANDITRAL CAPS 12S", 2400.0, 2, True),
    ("CANDIZOLE FLUCONAZOLE CAPS 200MG 10S", 300.0, 7, True),
]

with app.app_context():
    count = 0
    for item in medicines_batch2:
        name, price, stock, rx = item
        m = Medicine(
            name=name, price=price, stock=stock,
            requires_prescription=rx,
            category=get_category(name),
            image_url=get_image(name),
            description=f"{name} — available at Nazeem Family Care Pharmacy.",
        )
        db.session.add(m)
        count += 1
    db.session.commit()
    print(f"✅ Batch 2: {count} medicines seeded")
