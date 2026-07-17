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
    if any(x in n for x in ["baby","infant","paed","nappy","feeding","diaper"]): return IMAGES["baby"]
    if any(x in n for x in ["vitamin","multivit","omega","folic","iron","supplement"]): return IMAGES["vitamin"]
    return IMAGES["tablet"]

def get_category(name):
    n = name.lower()
    if any(x in n for x in ["bandage","gauze","plaster","cotton","dressing","glove","syringe","cannula","catheter","suture","giving set","scalp vein","lancet","needle","feeding tube","urine bag","soluset","drug envelope","elastoplast","face mask","surgical blade","sterile paraffin","nebulizer kit","nebulizer mask","primapore"]): return "Medical Supplies"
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

medicines_batch5 = [
    ("GABANERVE TABS 10S", 100.0, 10, True),
    ("GALACTOMYCES PURE VITAMIN C GLOW SERUM", 3300.0, 12, False),
    ("GALVUS MET 50/1000MG TABS 30S", 4220.0, 60, True),
    ("GASTRO GEL 200ML", 450.0, 3, False),
    ("GASTRO GEL 100ML", 250.0, 5, False),
    ("GASTRO IV 40MG INJECTION", 600.0, 22, True),
    ("GASTROKID SACHETS 10S", 250.0, 32, False),
    ("GASTROKIT 7S", 2600.0, 1, True),
    ("GASTROPLUS CAPS 10S", 100.0, 21, False),
    ("GAUZE ROLL 1.5KG", 1300.0, 3, False),
    ("GAVISCON DOUBLE ACTION 150ML", 1250.0, 4, False),
    ("GAVISCON INFANT SACHETS 30S", 150.0, 30, False),
    ("GAVISCON PEPPERMINT 200ML", 1100.0, 5, False),
    ("GENTAMYCIN EYE/EAR DROPS 5ML", 250.0, 1, True),
    ("GENTAMYCIN INJECTION", 500.0, 25, True),
    ("GINSOMIN CAPSULES 30S", 1500.0, 1, False),
    ("GLENCET TAB LEVOCETRIZINE", 65.0, 18, False),
    ("GLOW DEEP SERUM RICE ALPHA ARBUTIN", 3100.0, 19, False),
    ("GLOW SERUM 30ML", 3000.0, 19, False),
    ("GLUCOMET 500MG TABS 56S", 10.0, 27, True),
    ("GLUCOMET 850MG TABS 28S", 15.0, 56, True),
    ("GLUCOMET 850MG TABS 56S", 15.0, 154, True),
    ("GLUCOMET N TABLETS 28S", 20.0, 56, True),
    ("GLUCOMET TABS 500MG 28S", 15.0, 56, True),
    ("GLUCOMET XR 1000MG 30S", 25.0, 35, True),
    ("GLUCOPHAGE 1000MG TABS 60S", 20.0, 115, True),
    ("GLUCOPHAGE 500MG TABS 90S", 15.0, 139, True),
    ("GLUCOPHAGE 850MG TABS 60S", 20.0, 233, True),
    ("GLUTATHIONE NIACINAMIDE BODY LOTION", 2500.0, 3, False),
    ("GLYCERIN SUPPOSITORIES ADULT 12S", 100.0, 22, False),
    ("GLYCERINE SUPPOSITORIES CHILD 2G", 100.0, 18, False),
    ("GOOD MORNING LUNG TONIC", 200.0, 6, False),
    ("GRABACIN POWDER 10GM", 300.0, 3, False),
    ("GRAMOCEF-O CAPS 200MG 10S", 1000.0, 2, True),
    ("GRAMOCEF-O CAPS 400MG 10S", 1500.0, 4, True),
    ("GRAMOCEF-O SUSPENSION 100MG/5ML", 1500.0, 2, True),
    ("GRIPE WATER 100ML", 150.0, 2, False),
    ("GRISEOFULVIN 250MG 100S", 10.0, 485, True),
    ("GRISEOFULVIN 500MG TABS 100S", 20.0, 221, True),
    ("GRISEOFULVIN TABS 125MG 100S", 20.0, 371, True),
    ("GROUND RICE AND HONEY GLOW MASK 150ML", 2700.0, 10, False),
    ("GYNAFORTE PESSARIES 10S", 1200.0, 1, True),
    ("GYPON SYRUP 100ML", 350.0, 3, False),
    ("HAZELLIC ACNE AID SOAP", 800.0, 2, False),
    ("HEARTLEAF 77% SOOTHING TONER 250ML", 3000.0, 20, False),
    ("HEARTLEAF PORE CONTROL CLEANSING OIL 200ML", 3000.0, 10, False),
    ("HEARTLEAF QUERCETINOL PORE DEEP CLEANSING FOAM 150ML", 2400.0, 1, False),
    ("HEARTLEAF SILKY MOISTURE SUN CREAM 50ML", 2700.0, 12, False),
    ("HEARTLEAF SUCCINIC MOISTURE CLEANSING FOAM 150ML", 2500.0, 1, False),
    ("HEARTLEAF 70 INTENSE CALMING CREAM 50ML", 3100.0, 6, False),
    ("HEEL CREAM", 350.0, 5, False),
    ("HELICURE H-PYLORI KIT 7S", 1600.0, 2, True),
    ("HEMOFORCE FAMILY SYRUP 200ML", 500.0, 7, False),
    ("HERBIGOR HTC 100ML", 450.0, 5, False),
    ("HILDERM CH 30GM", 400.0, 4, False),
    ("HOMAGON CAPS 10S", 150.0, 4, False),
    ("HOMAGON SYRUP 100ML", 250.0, 3, False),
    ("HYDROCHLOROTHIAZIDE 25MG 100S", 10.0, 90, True),
    ("HYDROCHLOROTHIAZIDE 50MG TABS 100S", 10.0, 100, True),
    ("HYDROCORTISONE INJECTION 100MG", 300.0, 12, True),
    ("HYOSCINE BUTYLBROMIDE INJECTION", 300.0, 37, True),
    ("HYOSCINE SYRUP 60ML", 200.0, 2, False),
    ("HYOSCINE TABS 10MG 100S", 10.0, 74, False),
    ("HYPERTONIC SOLUTION SODIUM CHLORIDE 3%", 650.0, 8, True),
    ("IBUGESIC SUSPENSION 100ML", 250.0, 3, False),
    ("IBUGESIC SUSPENSION 60ML", 200.0, 5, False),
    ("IBUMEX SUSPENSION 100ML", 200.0, 3, False),
    ("IBUPROFEN 200MG TABS 100S", 10.0, 144, False),
    ("IBUPROFEN 400MG TABS 100S", 10.0, 86, False),
    ("IBUPROFEN SYRUP 100ML", 200.0, 0, False),
    ("IDEOS CHEWABLE TAB 30S", 1550.0, 2, False),
    ("IFAS 0-40MG TABS 30S", 500.0, 61, True),
    ("INDOMETHACIN 25MG 100S", 10.0, 38, True),
    ("INFACOL ORAL SUSPENSION 55ML", 1500.0, 3, False),
    ("INTAMINE CREAM 25GM", 250.0, 4, False),
    ("IRON SUCROSE INJECTION", 300.0, 8, True),
    ("ITRACONAZOLE ICON 100MG 4S", 450.0, 3, True),
    ("IV CANNULA 24G", 60.0, 200, False),
    ("IV CANNULA G18 GREEN", 30.0, 100, False),
    ("IV CANNULA G20 PINK", 14.0, 30, False),
    ("IV CANNULA G22", 50.0, 65, False),
    ("IV GIVING SETS", 20.0, 125, False),
    ("IVERMECTOL 3MG TABS 10S", 500.0, 10, True),
    ("IVERMECTOL 6MG TABS 10S", 700.0, 8, True),
    ("JAMIESON MELATONIN 3MG TABS 100S", 35.0, 5, False),
    ("JAMIESON MELATONIN WITH MAGNESIUM 5MG 60S", 60.0, 2, False),
    ("KALUMA BALM 1.2ML", 20.0, 63, False),
    ("KALUMA KING THROAT LOZENGES 100S", 20.0, 26, False),
    ("KAMAGRA 100MG TABS", 150.0, 7, True),
    ("KAMOXICLAV 1G 10S", 400.0, 2, True),
    ("KARVIN INHALANT CAPS 20S", 60.0, 38, False),
    ("KETOCONAZOLE 2% CREAM 20GM", 200.0, 1, False),
    ("KETOCONAZOLE 200MG 100S", 10.0, 266, True),
    ("KETOCONAZOLE SHAMPOO 100ML", 650.0, 4, False),
    ("KETOCONAZOLE SOAP", 450.0, 3, False),
    ("KETOLAC 0.5% EYE DROPS 5ML", 550.0, 2, True),
    ("KETOPLUS SHAMPOO 120ML", 1500.0, 2, False),
    ("KETOROLAC INJECTION TORADOL", 400.0, 4, True),
    ("KIDPRED 15 SYRUP 60ML", 1200.0, 4, True),
    ("KIDPRED 5 SYRUP 60ML", 650.0, 3, True),
    ("KLEEN ENEMA SOLUTION 135ML", 400.0, 3, False),
    ("KLY LUBRICATING GEL", 450.0, 4, False),
    ("LA ROCHE-POSAY B5+", 3400.0, 4, False),
    ("LABETALOL HYDROCHLORIDE 100MG/20ML VIAL", 2400.0, 5, True),
    ("LACOF ORIGINAL 100ML", 350.0, 5, False),
    ("LACTULOSE 100ML", 500.0, 7, False),
    ("LAEKIT 7S", 2700.0, 2, True),
    ("LANSOPRAZOLE 30MG CAPS 50S", 35.0, 105, False),
]

with app.app_context():
    count = 0
    for item in medicines_batch5:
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
    print(f"✅ Batch 5: {count} medicines seeded")
