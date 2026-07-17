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
    if any(x in n for x in ["bandage","gauze","plaster","cotton","dressing"]): return IMAGES["bandage"]
    if any(x in n for x in ["syrup","suspension","linctus","liquid","solution","drops","elixir"]): return IMAGES["syrup"]
    if any(x in n for x in ["injection","inj","infusion","vial","amp"]): return IMAGES["injection"]
    if any(x in n for x in ["cream","oint","gel","lotion"]): return IMAGES["cream"]
    if any(x in n for x in ["inhaler","evohaler","nebul"]): return IMAGES["inhaler"]
    if any(x in n for x in ["baby","infant","paed","toto","nappy","feeding"]): return IMAGES["baby"]
    if any(x in n for x in ["vitamin","multivit","supplement","omega","folic","iron"]): return IMAGES["vitamin"]
    return IMAGES["tablet"]

def get_category(name):
    n = name.lower()
    if any(x in n for x in ["bandage","gauze","plaster","cotton","dressing","glove","syringe","cannula","catheter","suture","giving set","scalp vein","lancet","needle","feeding tube","urine bag","soluset","drug envelope","elastoplast","face mask","surgical blade","sterile"]): return "Medical Supplies"
    if any(x in n for x in ["amoxicillin","amoxil","ampiclox","augmentin","azithromycin","ciprofloxacin","metronidazole","doxycycline","flucloxacillin","cephalexin","cefixime","ceftriaxone","cefuroxime","clindamycin","clarithromycin","levofloxacin","tetracycline","nitrofurantoin","norfloxacin","amoklavin","acinet","claxy","zinnat","zithromax","rocephin","flagyl","cotri","biotrim","cipladon","finemox","kamoxiclav","leflox","flamox","drox","gramocef","aminosidine","clarie","claritek","zaha","agycin","azithrin","zithrox","secnidazole","ofloxacin","ceftazidime","desefin","aclosara","claranta","griseofulvin","ketoconazole tabs","fluconazole tabs","itraconazole","terbinafine tabs","ivermectol","abz","zentel","netazox","nitazoxanide","dazolic","fosfomycin","acyclovir","univir"]): return "Antibiotics"
    if any(x in n for x in ["coartem","lonart","artemether","artesunate","artequick","fansidar","quinine","malodar","dazel","p-alaxin","lum artem","natoa","triokit","laekit"]): return "Malaria"
    if any(x in n for x in ["paracetamol","ibuprofen","diclofenac","tramadol","brufen","brustan","panadol","ponstan","mefanamic","ketesse","ketorolac","piroxicam","meloxicam","indomethacin","celecoxib","etoricoxib","aceclofenac","cataflam","voltfast","tramacet","betapyn","action analgesic","mara moja","contus","dynapar","enzoflam","ibucap","ibugesic","ibumex","gofen","anamol","cetamol","parol","adol","gacet","ace 250","parabuzz","pcm","rilif","lobak","myospaz","dolact","diclomol","unigan","powergesic","beecox","zulu","acetal mr","acepar","airtal","etorix","etricox","febo","melcam","sumatriptan","deep freeze","deep heat","fastum","lofnac","rufenac","volini","dolor gel","diclogen","actilife pain"]): return "Pain Relief"
    if any(x in n for x in ["omeprazole","esomeprazole","pantoprazole","lansoprazole","rabeprazole","omis","risek","nexium","esomac","esofag","esopride","esose","pan 40","pantocid","pantogerd","gastro","gaviscon","nilacid","relcer","ulgicid","magsim","alugel","aprazole","proloc","sabezole","lanzol","erostin","gastrokit","gastroplus","gastrokid","helicure","sign kit","surekit","l-sign","duphalac","lactulose","lactulac","avolac","movicol","osmolax","dulcolax","senna","glycerin supp","kleen enema","micronema","fibo","skillax","reme-d","buscopan","cyclopam","domperidone","metoclopramide","ondansetron","emitino","emitoss","emefilm","emitos","entamaxin","enterogermina","floranorm","peptica"]): return "Digestive Health"
    if any(x in n for x in ["metformin","glucomet","glucophage","glibenclamide","nogluc","diamicron","galvus","treviamet","empiget","evania","insulin","actrapid","mixtard","oncall","microfine","insulin syringe","amaryl"]): return "Diabetes"
    if any(x in n for x in ["amlodipine","amlozaar","amlozest","enalapril","atenolol","bisoprolol","carvedilol","propranolol","hydrochlorothiazide","nifedipine","losartan","telmisartan","nebilong","carditan","cardinol","natrilix","labetalol","methyldopa","hydopa","telmi","lortan","presartan","prenor","safetelmi","exforge","telgood","spironolactone","frusemide","furosemide","lasix","daflon","warfarin","ascard","lipitor","avastatin","rostat","rozavel","aztor","vasta"]): return "Blood Pressure"
    if any(x in n for x in ["cetirizine","loratadine","chlorpheniramine","promethazine","fexet","aerius","clarityne","claritine","piriton","atrizin","levocetrizine","glencet","flamoset","vilestamine","lorhistina","alerfree","alercheck","celestamine","lorabil","cetrizine","cetzan","galcet"]): return "Allergy"
    if any(x in n for x in ["salbutamol","ventolin","budecort","seretide","foralin","azmasol","combivent","nebzmart","inhaler","montelukast","levolukast","lmontus","montallerg","montel","monteru","montiget","vokast","aeron","rhinathiol","rhinaphyto","benylin","bromsal","brozelin","coscof","dacof","dacold","alcof","contus","flugone","lacof","menthodex","tricohist","tridex","upacof","zecuf","ascoril","good morning lung","karvin","karvol","salbutamol syrup","sekrol","telova","homagon","cypon","cypro b","becoactin","apflu","benaflu","cadistin","delased","fenplus","flucoldex","gypon","herbigor","mymin","rhizin","vastamin","zefcolin"]): return "Respiratory"
    if any(x in n for x in ["vitamin","folic acid","ferrous","iron","zinc","calcium","multivit","omega","scotts","seven seas","wellbaby","wellkid","wellwoman","pregnacare","feroglobin","ranferon","byofer","hemoforce","astymin","dynamogen","orofer","saferon","tot hema","ideos","osteocare","purecal","ozical","sara d3","ezeevit","c-vitan","ascorbic","vitamin b","vitamin c","vitamin d","vitamin k","ginsomin","perfectil","renovit","neurocare","pronerve","nervilin","neuro-forte","gabanerve","pregabalin","multi-well","multinerve","myoatom","tres orix","trimetabol","cypon","cypro b","becoactin","apetamin","bonnisan","abidec","ranferon","feroglobin","byofer","hemoforce","astymin","dynamogen","orofer","saferon","tot hema","ideos","osteocare","purecal","ozical","mz cal","mz-cal","cartil","cartilife","eposoft","osteocerin","jamieson","magnesium"]): return "Vitamins & Supplements"
    if any(x in n for x in ["hydrocortisone cream","clotrimazole","miconazole","ketoconazole cream","terbinafine cream","candid","funbact","betason","elycort","cosvate","momate","dermovate","beclomin","clozole","bulkot","intamine","norash","mediven","flazine","dermazine","dermofix","pharmasal","whitefields","tetracycline skin","mupiban","fucidin","fusiderm","anomex","zupricin","terbibact","clotrine","hilderm","panderm","xtraderm","scarin","tacrovate","elica","melacare","calamine","benzyl benzoate","tetmosol","scabees","scabion","liceoma","tineahit","grabacin","mebo","emulsifying","liquid paraffin","castor oil","heel cream","ketoplus shampoo","ketoconazole shampoo","hazellic","aquasoft","oilatum","epimax","epimol","sudo cream","sudocream","bepanthen","povidone","tincture","methylated spirit","surgical spirit"]): return "Skin Care"
    if any(x in n for x in ["feeding bottle","nipple","pacifier","breast pump","baby joy","baby oil","baby powder","baby shampoo","gripe water","bonnisan","infacol","neopeptine","babymol","calpol","bepanthen nappy","nappy","cotton bud","nasal aspirator","bonjela","biogaia","wellbaby","aptamil","nan milk","sma","cow gate","liptomil","pediasure","mamalait","aquaphor","aryuv","softcare wipes","baby wipes","maternity pad","sanitary pad","abidec","beta gripe","woodwards gripe","drinking cup","teether","bottle brush","silicone feeder"]): return "Baby & Mother Care"
    if any(x in n for x in ["eye drop","eye oint","ear drop","otrivin","nasal drop","nasal spray","boric acid","gentamycin eye","ciproken","ceprolen","oculast","lubtears","refresh tears","systane","optive","patanol","olopat","maxidex","maxitrol","predforte","tobradex","eyfem","nepaflam","optipred","apdrops","lumercare","pharmamoicell","flona","momate nasal","otobiotic","otorex","probeta","ciproglax","nasal relief","bennett","normal saline nasal"]): return "Eye & Ear Care"
    if any(x in n for x in ["femiplan","microgynon","postinor","gestinor","yasmin","lydia","safe 72","primolut","duphaston","cabergoline","bromocriptine","ovacare","fertilion","promimba","m2 tone","polygynax","gynaforte","candid v","vagid","vagiduo","vigiduo","clotrimazole pessary","emcon","letroz","auziflora"]): return "Women's Health"
    if any(x in n for x in ["dextrose","normal saline 500","ringers","potassium chloride","sodium bicarbonate","water for injection","hypertonic","dopamine","noradrenaline","atropine inj","lignocaine","diazepam","hydrocortisone inj","dexamethasone inj","furosemide inj","frusemide inj","gentamycin inj","ondansetron inj","metoclopramide inj","buscopan inj","omeprazole inj","esomeprazole inj","amoxiclav inj","artesunate inj","iron sucrose","calcium gluconate","vitamin k inj","vitamin b inj","texakind","tranexamic","labetalol inj","diprofos","tramadol inj","diclofenac inj","chlorpheniramine inj","promethazine inj","fluconazole infusion","metronidazole infusion","levofloxacin iv","ciprofloxacin inj","paracetamol infusion","ceftazidime inj","desefin inj","ondansetron 4mg","ondansetron 8mg"]): return "IV & Injections"
    if any(x in n for x in ["colgate","sensodyne","toothbrush","mouthwash","betadine mouth","andolex","deltarine","chlorodin","dentogel","remidin","peardine","sonatec","chx mouthwash","touch and go","strepsils"]): return "Dental Care"
    if any(x in n for x in ["serum","toner","cleanser","sun cream","sun gel","essence","ampoule","snail","centella","niacinamide","hyaluronic","azelaic","glycolic","glow","brightening","cerave","la roche","ordinary","anua","birch","peach","rice","red bean","ground rice","seoul","dynasty","revive eye","beta panthenol","mighty bamboo","salicylic acid cleanser","low ph","heartleaf","madagascar","galactomyces","relief sun","wonder releaf","glutathione"]): return "Skincare & Beauty"
    return "General Medicine"

medicines_batch3 = [
    ("CARBIMAZOLE 5MG 100S", 50.0, 200, True),
    ("CARDINOL 50MG TABS 28S", 300.0, 2, True),
    ("CARDITAN 50MG TABS 28S", 20.0, 26, True),
    ("CARDITAN AM TABS 28S", 30.0, 28, True),
    ("CARDITAN H TABS 50MG 28S", 20.0, 19, True),
    ("CARTIL FORTE 30S", 1900.0, 1, False),
    ("CARTIL OMEGA CAPS 30S", 2500.0, 1, False),
    ("CARTILIFE TABS 30S", 900.0, 1, False),
    ("CARVEDILOL TABS 12.5MG 28S", 30.0, 28, True),
    ("CASTOR OIL 100ML", 200.0, 4, False),
    ("CATAFLAM TABLETS 50MG 100S", 70.0, 90, False),
    ("CEFIXIME 200MG TABS 10S", 500.0, 4, True),
    ("CEFIXIME 400MG TABS 10S", 500.0, 5, True),
    ("CEFTAZIDIME INJECTION 1000MG", 600.0, 10, True),
    ("CEFTRIAXONE IMAXONE INJECTION", 500.0, 30, True),
    ("CEFUROXIME 250MG TABS", 400.0, 3, True),
    ("CEFUROXIME 500MG TABS 10S", 500.0, 6, True),
    ("CEFUROXIME DS 125MG 50ML", 350.0, 4, True),
    ("CELECOXIB 100MG CAPS", 40.0, 81, True),
    ("CELECOXIB 200MG CAPS", 60.0, 85, True),
    ("CELESTAMINE TABS 30S", 20.0, 38, False),
    ("CEPHALEXIN 500MG CAPS 100S", 40.0, 100, True),
    ("CEPHALEXIN DRY SYRUP 100ML", 400.0, 5, True),
    ("CEPROLEN D EYE DROPS 5ML", 400.0, 3, False),
    ("CERAVE BLEMISH CONTROL CLEANSER", 2500.0, 2, False),
    ("CETAMOL SYRUP 100ML", 150.0, 5, False),
    ("CETAMOL SYRUP 60ML", 100.0, 5, False),
    ("CETIRIZINE 10MG TABS 100S", 10.0, 730, False),
    ("CETIRIZINE SYRUP 60ML", 250.0, 1, False),
    ("CHLORPHENIRAMINE 4MG TABS 100S", 10.0, 332, False),
    ("CHLORPHENIRAMINE SYRUP 100ML", 200.0, 4, False),
    ("CHLORPHENIRAMINE INJECTION 10MG/ML", 300.0, 22, True),
    ("CHX MOUTHWASH MINT 200ML", 450.0, 4, False),
    ("CIPROFLOXACIN 500MG TABS 100S", 10.0, 45, True),
    ("CIPROFLOXACIN INJECTION 2MG/ML 100ML", 600.0, 19, True),
    ("CIPROGLAX-D EYE DROPS", 350.0, 2, False),
    ("CIPROKEN 0.3% EYE/EAR DROPS 5ML", 300.0, 8, False),
    ("CLARITHROMYCIN 250MG 20S", 60.0, 45, True),
    ("CLARITHROMYCIN 500MG 10S", 500.0, 3, True),
    ("CLARITYNE TABS 10MG 10S", 85.0, 11, False),
    ("CLARITINE SYRUP 100ML", 1100.0, 4, False),
    ("CLINDAMYCIN 300MG 10S", 450.0, 3, True),
    ("CLOTRIMAZOLE PESSARIES 200MG 3S", 300.0, 3, True),
    ("CLOTRIMAZOLE CREAM 15GM", 250.0, 1, False),
    ("COLDCAP CAPSULES 12S", 150.0, 6, False),
    ("COLDCAP SYRUP 100ML", 250.0, 5, False),
    ("COLGATE CHARCOAL 120G", 400.0, 9, False),
    ("COLGATE HERBAL 140G", 250.0, 3, False),
    ("COLGATE RED 75G", 250.0, 6, False),
    ("COMBIVENT 20UDV LIQUID", 200.0, 52, True),
    ("CONTUS PAED LINCTUS 100ML", 450.0, 3, False),
    ("CONTUS PLUS PAED SUSPENSION 100ML", 450.0, 10, False),
    ("CONTUS-650 TABS 10S", 150.0, 39, False),
    ("COSCOF DM LINCTUS 100ML", 400.0, 3, False),
    ("COTRIMOXAZOLE 960MG TABS", 15.0, 51, False),
    ("COTRIMOXAZOLE 480MG TABS", 10.0, 100, False),
    ("COTTON WOOL 100G", 200.0, 3, False),
    ("COTTON WOOL 200G", 300.0, 7, False),
    ("COTTON WOOL 400G", 300.0, 7, False),
    ("COTTON WOOL 50GM", 100.0, 3, False),
    ("CYCLOPAM SUSPENSION 30ML", 350.0, 4, False),
    ("CYCLOPAM-P TABS 100S", 20.0, 72, False),
    ("CYPON SYRUP 200ML", 650.0, 4, False),
    ("CYPRO B PLUS SYRUP 200ML", 450.0, 9, False),
    ("CYPRO B PLUS TABS 30S", 25.0, 100, False),
    ("DACOF DRY COUGH SYRUP 100ML", 300.0, 4, False),
    ("DACOF EXPECTORANT SYRUP 100ML", 250.0, 5, False),
    ("DACOF PAED 100ML", 250.0, 5, False),
    ("DACOLD SYRUP 100ML", 200.0, 4, False),
    ("DAFLON 500MG TABS 30S", 70.0, 74, False),
    ("DAZEL KIT", 800.0, 2, True),
    ("DAZOLIC TABS 500MG 100S", 50.0, 100, True),
    ("DEEP FREEZE COLD GEL 35GM", 650.0, 3, False),
    ("DEEP FREEZE COLD SPRAY 150ML", 1200.0, 3, False),
    ("DEEP HEAT RUB 35GM", 500.0, 4, False),
    ("DEEP HEAT RUB 67GM", 800.0, 2, False),
    ("DEEP HEAT SPRAY 150ML", 1100.0, 3, False),
    ("DEFLAZACORT 6MG TABS 30S", 40.0, 30, True),
    ("DELASED PAEDIATRIC 100ML", 400.0, 4, False),
    ("DELTARINE MOUTH WASH 150ML", 500.0, 2, False),
    ("DENTOGEL 10GM", 400.0, 3, False),
    ("DERMAZINE CREAM 50GM", 350.0, 2, True),
    ("DERMOFIX CREAM 20G", 1000.0, 2, True),
    ("DESEFIN 1G IV", 600.0, 22, True),
    ("DEXAMETHASONE 4MG TABS 100S", 10.0, 283, True),
    ("DEXAMETHASONE INJECTION 4MG/ML", 300.0, 39, True),
    ("DEXTROSE 10% 500ML", 500.0, 2, True),
    ("DEXTROSE 5% 500ML", 500.0, 14, True),
    ("DEXTROSE 5% IN NORMAL SALINE 500ML", 500.0, 5, True),
    ("DEXTROSE 50% 100ML", 500.0, 2, True),
    ("DIAMICRON 60MG TABS 30S", 45.0, 55, True),
    ("DIAZEPAM INJECTION 10MG/2ML", 300.0, 9, True),
    ("DICLOFENAC GEL 20GM", 200.0, 5, False),
    ("DICLOFENAC SODIUM INJECTION 75MG/3ML", 300.0, 26, True),
    ("DICLOFENAC TABS 50MG 100S", 10.0, 195, False),
    ("DICLOMOL SR TABS 100S", 10.0, 164, False),
    ("DIPROFOS INJECTION 2MG+5MG", 1200.0, 3, True),
    ("DOMPERIDONE 10MG TABS 100S", 10.0, 73, False),
    ("DOMPERIDONE SUSPENSION 30ML", 250.0, 9, False),
    ("DOPAMINE 200MG/5ML AMP", 700.0, 5, True),
    ("DOXYCYCLINE CAPS 100MG 100S", 10.0, 298, True),
    ("DULCOLAX 5MG TABS 30S", 30.0, 0, False),
    ("DUPHALAC SUSPENSION 200ML", 1350.0, 4, False),
    ("DUPHASTON TABS 10MG 20S", 1250.0, 2, True),
]

with app.app_context():
    count = 0
    for item in medicines_batch3:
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
    print(f"✅ Batch 3: {count} medicines seeded")
