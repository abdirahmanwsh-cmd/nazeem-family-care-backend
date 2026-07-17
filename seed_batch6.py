from app import create_app
from app.extensions import db
from app.models.medicine import Medicine

app = create_app()

IMAGES = {
    "tablet": "https://images.unsplash.com/photo-1584308666744-24d5c474f2ae?w=400",
    "syrup": "https://images.unsplash.com/photo-1550572017-edd951aa8f72?w=400",
    "injection": "https://images.unsplash.com/photo-1559757148-5c350d0d3c56?w=400",
    "cream": "https://images.unsplash.com/photo-1556228578-8c89e6adf883?w=400",
    "inhaler": "https://images.unsplash.com/photo-1576671081837-49000212a370?w=400",
    "baby": "https://images.unsplash.com/photo-1515488042361-ee00e0ddd4e4?w=400",
    "vitamin": "https://images.unsplash.com/photo-1616671276441-2f2c277b8bf6?w=400",
    "supplies": "https://images.unsplash.com/photo-1583947215259-38e31be8751f?w=400",
    "default": "https://images.unsplash.com/photo-1471864190281-a93a3070b6de?w=400",
}

def get_image(name):
    n = name.lower()
    if any(x in n for x in ["bandage","gauze","plaster","cotton","dressing","glove","syringe","cannula","needle","catheter"]): return IMAGES["supplies"]
    if any(x in n for x in ["syrup","suspension","linctus","liquid","solution","drops","elixir"]): return IMAGES["syrup"]
    if any(x in n for x in ["injection","inj","infusion","vial","amp"]): return IMAGES["injection"]
    if any(x in n for x in ["cream","oint","gel","lotion"]): return IMAGES["cream"]
    if any(x in n for x in ["inhaler","evohaler","nebul"]): return IMAGES["inhaler"]
    if any(x in n for x in ["baby","infant","paed","nappy","feeding","diaper","wipes"]): return IMAGES["baby"]
    if any(x in n for x in ["vitamin","multivit","omega","folic","iron","supplement"]): return IMAGES["vitamin"]
    return IMAGES["tablet"]

def get_category(name):
    n = name.lower()
    if any(x in n for x in ["bandage","gauze","plaster","cotton","dressing","glove","syringe","cannula","catheter","suture","giving set","scalp vein","lancet","needle","feeding tube","urine bag","soluset","drug envelope","elastoplast","face mask","surgical blade","sterile paraffin","nebulizer","primapore"]): return "Medical Supplies"
    if any(x in n for x in ["amoxicillin","amoxil","ampiclox","augmentin","azithromycin","ciprofloxacin","metronidazole","doxycycline","flucloxacillin","cephalexin","cefixime","ceftriaxone","cefuroxime","clindamycin","clarithromycin","levofloxacin","tetracycline","nitrofurantoin","norfloxacin","amoklavin","acinet","claxy","zinnat","zithromax","rocephin","flagyl","cotri","biotrim","cipladon","finemox","kamoxiclav","leflox","flamox","drox","gramocef","aminosidine","clarie","claritek","zaha","secnidazole","ofloxacin","ceftazidime","desefin","griseofulvin","fluconazole","itraconazole","terbinafine","ivermectol","abz","zentel","netazox","nitazoxanide","dazolic","fosfomycin","acyclovir","univir","ketoconazole 200","aclosara","claranta"]): return "Antibiotics"
    if any(x in n for x in ["coartem","lonart","artemether","artesunate","artequick","fansidar","quinine","malodar","dazel","p-alaxin","lum artem","natoa","triokit","laekit"]): return "Malaria"
    if any(x in n for x in ["paracetamol","ibuprofen","diclofenac","tramadol","brufen","brustan","panadol","ponstan","mefanamic","ketesse","ketorolac","piroxicam","meloxicam","indomethacin","celecoxib","etoricoxib","aceclofenac","cataflam","voltfast","tramacet","betapyn","mara moja","contus","dynapar","enzoflam","ibucap","ibugesic","ibumex","gofen","anamol","cetamol","parol","adol","gacet","parabuzz","pcm","rilif","lobak","myospaz","dolact","diclomol","unigan","powergesic","beecox","zulu","acetal mr","acepar","airtal","etorix","melcam","sumatriptan","deep freeze","deep heat","fastum","lofnac","rufenac","volini","dolor gel","diclogen","actilife pain","action analgesic"]): return "Pain Relief"
    if any(x in n for x in ["omeprazole","esomeprazole","pantoprazole","lansoprazole","rabeprazole","omis","risek","nexium","esomac","esofag","esopride","esose","pan 40","pantocid","pantogerd","gastro","gaviscon","nilacid","relcer","ulgicid","magsim","alugel","aprazole","proloc","sabezole","lanzol","erostin","gastrokit","gastroplus","gastrokid","helicure","sign kit","surekit","l-sign","duphalac","lactulose","lactulac","avolac","movicol","osmolax","dulcolax","senna","glycerin supp","kleen enema","micronema","fibo","skillax","reme-d","buscopan","cyclopam","domperidone","metoclopramide","ondansetron","emitino","emitoss","emefilm","emitos","entamaxin","enterogermina","floranorm","peptica"]): return "Digestive Health"
    if any(x in n for x in ["metformin","glucomet","glucophage","glibenclamide","nogluc","diamicron","galvus","treviamet","empiget","evania","insulin","actrapid","mixtard","oncall","microfine","insulin syringe","amaryl"]): return "Diabetes"
    if any(x in n for x in ["amlodipine","amlozaar","amlozest","enalapril","atenolol","bisoprolol","carvedilol","propranolol","hydrochlorothiazide","nifedipine","losartan","telmisartan","nebilong","carditan","cardinol","natrilix","labetalol","methyldopa","hydopa","telmi","lortan","presartan","prenor","safetelmi","exforge","telgood","spironolactone","frusemide","furosemide","lasix","daflon","warfarin","ascard","lipitor","avastatin","rostat","rozavel","aztor","vasta"]): return "Blood Pressure"
    if any(x in n for x in ["cetirizine","loratadine","chlorpheniramine","promethazine","fexet","aerius","clarityne","claritine","piriton","atrizin","levocetrizine","glencet","flamoset","vilestamine","lorhistina","alerfree","alercheck","celestamine","lorabil","cetrizine","cetzan","galcet"]): return "Allergy"
    if any(x in n for x in ["salbutamol","ventolin","budecort","seretide","foralin","azmasol","combivent","nebzmart","inhaler","montelukast","levolukast","lmontus","montallerg","montel","monteru","montiget","vokast","aeron","rhinathiol","rhinaphyto","benylin","bromsal","brozelin","coscof","dacof","dacold","alcof","contus","flugone","lacof","menthodex","tricohist","tridex","upacof","zecuf","ascoril","good morning lung","karvin","karvol","sekrol","telova","homagon","cypon","cypro b","becoactin","apflu","benaflu","cadistin","delased","fenplus","flucoldex","gypon","herbigor","mymin","rhizin","vastamin","zefcolin"]): return "Respiratory"
    if any(x in n for x in ["vitamin","folic acid","ferrous","iron","zinc","calcium","multivit","omega","scotts","seven seas","wellbaby","wellkid","wellwoman","pregnacare","feroglobin","ranferon","byofer","hemoforce","astymin","dynamogen","orofer","saferon","tot hema","ideos","osteocare","purecal","ozical","sara d3","ezeevit","c-vitan","ascorbic","vitamin b","vitamin c","vitamin d","vitamin k","ginsomin","perfectil","renovit","neurocare","pronerve","nervilin","neuro-forte","gabanerve","pregabalin","multi-well","multinerve","myoatom","tres orix","trimetabol","apetamin","bonnisan","abidec","mz cal","cartil","cartilife","eposoft","osteocerin","jamieson","magnesium","omega"]): return "Vitamins & Supplements"
    if any(x in n for x in ["hydrocortisone cream","clotrimazole","miconazole","ketoconazole cream","terbinafine cream","candid","funbact","betason","elycort","cosvate","momate","dermovate","beclomin","clozole","bulkot","intamine","norash","mediven","flazine","dermazine","dermofix","pharmasal","whitefields","tetracycline skin","mupiban","fucidin","fusiderm","anomex","zupricin","terbibact","clotrine","hilderm","panderm","xtraderm","scarin","tacrovate","elica","melacare","calamine","benzyl benzoate","tetmosol","scabees","scabion","liceoma","tineahit","grabacin","mebo","emulsifying","liquid paraffin","castor oil","heel cream","ketoplus","ketoconazole shampoo","hazellic","aquasoft","oilatum","epimax","epimol","sudo cream","sudocream","bepanthen","povidone","tincture","methylated spirit","surgical spirit"]): return "Skin Care"
    if any(x in n for x in ["feeding bottle","nipple","pacifier","breast pump","baby joy","baby oil","baby powder","baby shampoo","gripe water","bonnisan","infacol","neopeptine","babymol","calpol","bepanthen nappy","nappy","cotton bud","nasal aspirator","bonjela","biogaia","wellbaby","aptamil","nan milk","sma","cow gate","liptomil","pediasure","mamalait","aquaphor","aryuv","softcare wipes","baby wipes","maternity pad","sanitary pad","abidec","beta gripe","woodwards gripe","drinking cup","teether","bottle brush","silicone feeder","softcare"]): return "Baby & Mother Care"
    if any(x in n for x in ["eye drop","eye oint","ear drop","otrivin","nasal drop","nasal spray","boric acid","gentamycin eye","ciproken","ceprolen","oculast","lubtears","refresh tears","systane","optive","patanol","olopat","maxidex","maxitrol","predforte","tobradex","eyfem","nepaflam","optipred","apdrops","lumercare","pharmamoicell","flona","momate nasal","otobiotic","otorex","probeta","ciproglax","nasal relief","normal saline nasal"]): return "Eye & Ear Care"
    if any(x in n for x in ["femiplan","microgynon","postinor","gestinor","yasmin","lydia","safe 72","primolut","duphaston","cabergoline","bromocriptine","ovacare","fertilion","promimba","m2 tone","polygynax","gynaforte","candid v","vagid","vagiduo","vigiduo","clotrimazole pessary","emcon","letroz","auziflora"]): return "Women's Health"
    if any(x in n for x in ["dextrose","normal saline 500","ringers","potassium chloride","sodium bicarbonate","water for injection","hypertonic","dopamine","noradrenaline","atropine inj","lignocaine","diazepam","hydrocortisone inj","dexamethasone inj","furosemide inj","frusemide inj","gentamycin inj","ondansetron inj","metoclopramide inj","buscopan inj","omeprazole inj","esomeprazole inj","amoxiclav inj","artesunate inj","iron sucrose","calcium gluconate","vitamin k inj","vitamin b inj","texakind","tranexamic","labetalol inj","diprofos","tramadol inj","diclofenac inj","chlorpheniramine inj","promethazine inj","fluconazole infusion","metronidazole infusion","levofloxacin iv","ciprofloxacin inj","paracetamol infusion","ceftazidime inj","desefin inj","ondansetron 4mg","ondansetron 8mg"]): return "IV & Injections"
    if any(x in n for x in ["colgate","sensodyne","toothbrush","mouthwash","betadine mouth","andolex","deltarine","chlorodin","dentogel","remidin","peardine","sonatec","chx mouthwash","touch and go","strepsils"]): return "Dental Care"
    if any(x in n for x in ["serum","toner","cleanser","sun cream","sun gel","essence","ampoule","snail","centella","niacinamide","hyaluronic","azelaic","glycolic","glow","brightening","cerave","la roche","ordinary","anua","birch","peach","rice","red bean","ground rice","seoul","dynasty","revive eye","beta panthenol","mighty bamboo","salicylic acid cleanser","low ph","heartleaf","madagascar","galactomyces","relief sun","wonder releaf","glutathione"]): return "Skincare & Beauty"
    return "General Medicine"

medicines_batch6 = [
    ("LANZOL DT JUNIOR 15MG TABS 10S", 110.0, 30, False),
    ("LASIX 40MG TABS 20S", 1500.0, 1, True),
    ("LATEX EXAMINATION GLOVES MEDIUM 100S", 500.0, 3, False),
    ("LEFLOX TABS 500MG 10S", 1400.0, 1, True),
    ("LEFLOX TABS 750MG 10S", 1600.0, 5, True),
    ("LEVOFLOXACIN 500MG TABS 10S", 500.0, 7, True),
    ("LEVOFLOXACIN IV 5MG/ML 100ML", 600.0, 4, True),
    ("LEVOFLOXACIN TABS 750MG 10S", 500.0, 3, True),
    ("LEVOLUKAST KID TABLETS 30S", 80.0, 93, False),
    ("LEVOLUKAST TABLETS 30S", 85.0, 111, False),
    ("LEVOTHYROXINE 50MCG 30S", 500.0, 3, True),
    ("LICEOMA LOTION 60ML", 600.0, 6, False),
    ("LIDOCAINE SPRAY 50ML", 2200.0, 20, True),
    ("LIGNOCAINE INJECTION 2% 30ML", 400.0, 2, True),
    ("LIGNOCAINE + ADRENALINE 30ML", 300.0, 4, True),
    ("LIPITOR 20MG 30S", 3400.0, 1, True),
    ("LIPITOR 40MG 30S", 3500.0, 2, True),
    ("LIQUID PARAFFIN 100ML", 150.0, 3, False),
    ("LMONTUS KID TABS 10S", 65.0, 100, False),
    ("LMONTUS TABLETS 10S", 70.0, 79, False),
    ("LOBAK TABLETS 100S", 20.0, 54, False),
    ("LOFNAC GEL", 300.0, 4, False),
    ("LONART DS TABLETS 6S", 400.0, 0, True),
    ("LONART SUSPENSION 60ML", 400.0, 2, True),
    ("LONART TABS 24S", 200.0, 8, True),
    ("LOPERAMIDE TABS", 100.0, 20, False),
    ("LORABIL PLUS TABLETS 30S", 85.0, 30, False),
    ("LORHISTINA TABS 10MG 30S", 30.0, 76, False),
    ("LOW PH GOOD MORNING GEL CLEANSER 150ML", 2200.0, 21, False),
    ("LUBTEARS EYE DROPS 10ML", 550.0, 3, False),
    ("M2 TONE TABS", 55.0, 60, False),
    ("MADAGASCAR CENTELLA PROBIO-CICA ENRICH CREAM 50ML", 3200.0, 12, False),
    ("MADAGASCAR CENTELLA AMPOULE 55ML", 2500.0, 3, False),
    ("MADAGASCAR CENTELLA AMPOULE FOAM 125ML", 2600.0, 12, False),
    ("MADAGASCAR CENTELLA HYALU-CICA SUN SERUM 50ML", 2250.0, 14, False),
    ("MADAGASCAR CENTELLA PROBIO-CICA INTENSIVE AMPOULE 50ML", 3000.0, 6, False),
    ("MADAGASCAR CENTELLA TONE BRIGHTENING CAPSULE AMPOULE 50ML", 2500.0, 12, False),
    ("MAGNESIUM GLYCINATE", 3200.0, 17, False),
    ("MALODAR TABS 3S", 100.0, 10, True),
    ("MARA MOJA TABS 100S", 5.0, 173, False),
    ("MAXIDEX EYE DROPS 5ML", 450.0, 2, True),
    ("MAXITROL EYE DROPS 5ML", 450.0, 1, True),
    ("MAXITROL EYE OINTMENT", 700.0, 1, True),
    ("MEBO HERBAL OINTMENT 15GM", 1300.0, 2, False),
    ("MEDIVEN CREAM 15GM", 100.0, 5, False),
    ("MEDIVEN-S OINTMENT 15GM", 250.0, 10, False),
    ("MELACARE CREAM 15GM", 1600.0, 2, True),
    ("MELCAM 15MG MELOXICAM", 20.0, 41, True),
    ("MELCAM 7.5MG MELOXICAM", 15.0, 65, True),
    ("MELOXICAM 15MG TABS 100S", 10.0, 194, True),
    ("MENTHODEX COUGH MIXTURE 100ML", 550.0, 1, False),
    ("MENTHODEX COUGH MIXTURE 200ML", 750.0, 2, False),
    ("METCOS 10MG TABS 100S", 10.0, 446, False),
    ("METHYLATED SPIRIT 500ML", 250.0, 1, False),
    ("METHYLATED SPIRIT 70% 100ML", 150.0, 3, False),
    ("METHYLDOPA 250MG TABS", 15.0, 100, True),
    ("METOCLOPRAMIDE SYRUP 60ML", 250.0, 1, False),
    ("METOCLOPRAMIDE INJECTION", 300.0, 28, True),
    ("METRONIDAZOLE INFUSION 100ML", 600.0, 10, True),
    ("METRONIDAZOLE SUSPENSION 100ML", 300.0, 8, False),
    ("METRONIDAZOLE SUSPENSION 60ML", 200.0, 5, False),
    ("METRONIDAZOLE TABS 200MG 100S", 10.0, 145, False),
    ("METRONIDAZOLE TABS 400MG 100S", 10.0, 196, False),
    ("MICROGYNON TABS", 650.0, 2, True),
    ("MICROGYNON FE 28S", 400.0, 1, True),
    ("MICRONEMA 10ML", 350.0, 3, False),
    ("MICRONEMA 20ML", 400.0, 1, False),
    ("MIGHTY BAMBOO PANTHENOL CREAM 100ML", 3200.0, 17, False),
    ("MIXTARD 70/30 100IU 10ML", 900.0, 3, True),
    ("MIXTARD FLEXEPEN 100IU/3ML 5S", 1100.0, 5, True),
    ("MOMATE CREAM 15GM", 800.0, 0, True),
    ("MOMATE NASAL SPRAY 60MDI", 1300.0, 1, True),
    ("MOMATE OINTMENT 15G", 900.0, 2, True),
    ("MONTALLERG TABS 20S", 75.0, 89, False),
    ("MONTEL TABS 30S", 70.0, 44, False),
    ("MONTERU KIDS CHEWABLE TABS 10S", 110.0, 15, False),
    ("MONTERU TABS 10S", 120.0, 36, False),
    ("MONTIGET 10MG TABS 14S", 60.0, 3, False),
    ("MONTIGET GRANULES SACHETS 4MG 14S", 70.0, 43, False),
    ("MOVICOL 13.8G SACHETS 30S", 150.0, 14, False),
    ("MOVICOL PAED PLAIN SACHETS 30S", 90.0, 30, False),
    ("MULTI-WELL SYRUP 200ML", 1450.0, 3, False),
    ("MULTINERVE 200ML", 600.0, 5, False),
    ("MUPIBAN CREAM", 500.0, 3, True),
    ("MYMIN SYRUP 200ML", 500.0, 2, False),
    ("MYOSPAZ TABS 100S", 30.0, 30, False),
    ("MZ-CAL PLUS TABS 30S", 650.0, 1, False),
    ("NAN MILK 1", 1900.0, 1, False),
    ("NASAL ASPIRATOR", 600.0, 5, False),
    ("NATOA SUSPENSION 30ML", 150.0, 10, False),
    ("NATOA TABLETS 6S", 100.0, 17, False),
    ("NATRILIX SR 1.5MG 30S", 55.0, 60, True),
    ("NEBILONG 10MG TABS 30S", 65.0, 30, True),
    ("NEBILONG 5MG TABS 30S", 60.0, 45, True),
    ("NEBILONG AM TABS 30S", 65.0, 10, True),
    ("NEBULIZER KIT ADULT", 550.0, 15, False),
    ("NEBULIZER KIT PAEDIATRIC", 550.0, 15, False),
    ("NEBULIZER MASK INFANT", 600.0, 9, False),
    ("NEBZMART S1 2.5ML 10S", 500.0, 10, True),
    ("NEEDLES G21 100S", 10.0, 298, False),
    ("NEEDLES G23 100S", 10.0, 284, False),
    ("NEOPEPTINE CAPS", 50.0, 99, False),
    ("NEOPEPTINE DROPS 15ML", 800.0, 2, False),
    ("NERVILINE NT 30S", 80.0, 30, True),
    ("NETAZOX 200MG", 500.0, 3, True),
    ("NEURO-FORTE TABS 20S", 30.0, 55, False),
    ("NEUROCARE PLUS CAPS 30S", 90.0, 57, False),
]

with app.app_context():
    count = 0
    for item in medicines_batch6:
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
    print(f"✅ Batch 6: {count} medicines seeded")
