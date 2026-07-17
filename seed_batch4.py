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
    if any(x in n for x in ["bandage","gauze","plaster","cotton","dressing","glove","syringe","cannula","catheter","suture","giving set","scalp vein","lancet","needle","feeding tube","urine bag","soluset","drug envelope","elastoplast","face mask","surgical blade","sterile paraffin"]): return "Medical Supplies"
    if any(x in n for x in ["amoxicillin","amoxil","ampiclox","augmentin","azithromycin","ciprofloxacin","metronidazole","doxycycline","flucloxacillin","cephalexin","cefixime","ceftriaxone","cefuroxime","clindamycin","clarithromycin","levofloxacin","tetracycline","nitrofurantoin","norfloxacin","amoklavin","acinet","claxy","zinnat","zithromax","rocephin","flagyl","cotri","biotrim","cipladon","finemox","kamoxiclav","leflox","flamox","drox","gramocef","aminosidine","clarie","claritek","zaha","secnidazole","ofloxacin","ceftazidime","desefin","griseofulvin","fluconazole","itraconazole","terbinafine","ivermectol","abz","zentel","netazox","nitazoxanide","dazolic","fosfomycin","acyclovir","univir","ketoconazole 200","flucloxacillin","aclosara","claranta"]): return "Antibiotics"
    if any(x in n for x in ["coartem","lonart","artemether","artesunate","artequick","fansidar","quinine","malodar","dazel","p-alaxin","lum artem","natoa","triokit","laekit"]): return "Malaria"
    if any(x in n for x in ["paracetamol","ibuprofen","diclofenac","tramadol","brufen","brustan","panadol","ponstan","mefanamic","ketesse","ketorolac","piroxicam","meloxicam","indomethacin","celecoxib","etoricoxib","aceclofenac","cataflam","voltfast","tramacet","betapyn","mara moja","contus","dynapar","enzoflam","ibucap","ibugesic","ibumex","gofen","anamol","cetamol","parol","adol","gacet","parabuzz","pcm","rilif","lobak","myospaz","dolact","diclomol","unigan","powergesic","beecox","zulu","acetal mr","acepar","airtal","etorix","melcam","sumatriptan","deep freeze","deep heat","fastum","lofnac","rufenac","volini","dolor gel","diclogen","actilife pain","action analgesic"]): return "Pain Relief"
    if any(x in n for x in ["omeprazole","esomeprazole","pantoprazole","lansoprazole","rabeprazole","omis","risek","nexium","esomac","esofag","esopride","esose","pan 40","pantocid","pantogerd","gastro","gaviscon","nilacid","relcer","ulgicid","magsim","alugel","aprazole","proloc","sabezole","lanzol","erostin","gastrokit","gastroplus","gastrokid","helicure","sign kit","surekit","l-sign","duphalac","lactulose","lactulac","avolac","movicol","osmolax","dulcolax","senna","glycerin supp","kleen enema","micronema","fibo","skillax","reme-d","buscopan","cyclopam","domperidone","metoclopramide","ondansetron","emitino","emitoss","emefilm","emitos","entamaxin","enterogermina","floranorm","peptica","gastro gel","relcer gel"]): return "Digestive Health"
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

medicines_batch4 = [
    ("DYNACORT 18MG TABS 30S", 60.0, 70, True),
    ("DYNAMOGEN AMP 10ML 20S", 1500.0, 1, False),
    ("DYNAPAR PLUS TABS", 30.0, 90, False),
    ("DYNAPAR-QPS SPRAY 30ML", 1400.0, 2, False),
    ("DYNASTY CREAM", 3500.0, 6, False),
    ("ELASTOPLAST 100S", 10.0, 347, False),
    ("ELECTRORUSH ORS LIQUID 200ML", 350.0, 14, False),
    ("ELICA OINTMENT 0.1%", 1050.0, 2, True),
    ("ELYCORT CREAM 15GM", 250.0, 3, False),
    ("EMCON 750MG TABLETS 2S", 100.0, 9, True),
    ("EMEFILM STRIPS 4MG 5S", 250.0, 13, False),
    ("EMITINO 4MG TABLETS 10S", 70.0, 19, False),
    ("EMITINO 8MG TABS 10S", 80.0, 42, False),
    ("EMITINO SUSPENSION 30ML", 650.0, 7, False),
    ("EMITOS 4MG TABS 10S", 50.0, 25, False),
    ("EMITOSS 8MG TABS 10S", 70.0, 19, False),
    ("EMITOSS SOLUTION 30ML", 600.0, 11, False),
    ("EMPIGET TABLET 25MG 14S", 125.0, 7, True),
    ("EMPIGET-M 12.5+1000MG TABS 14S", 120.0, 28, True),
    ("EMPIGET-M 12.5+500MG TABS 28S", 110.0, 28, True),
    ("EMPIGET-M 5/500MG 14S", 80.0, 28, True),
    ("EMULSIFYING OINTMENT", 700.0, 2, False),
    ("ENALAPRIL 5MG TABS 100S", 10.0, 70, True),
    ("ENO CALCIUM ANTACID TABLETS 100S", 20.0, 115, False),
    ("ENO LEMON SACHETS 48S", 30.0, 82, False),
    ("ENSURE NUTRITION VANILLA POWDER 400G", 2800.0, 1, False),
    ("ENTAMAXIN SUSPENSION 100ML", 350.0, 4, False),
    ("ENTAMAXIN CAPSULES 30S", 20.0, 74, False),
    ("ENTAMAXIN SUSPENSION 60ML", 350.0, 5, False),
    ("ENTEROGERMINA SUSPENSION 5ML 10S", 150.0, 9, False),
    ("ENZOFLAM 565MG TABS 30S", 50.0, 101, False),
    ("EPIMAX BABY JUNIOR SOAP", 750.0, 2, False),
    ("EPIMAX JUNIOR CREAM 400G", 1400.0, 2, False),
    ("EPIMAX ORIGINAL ALL PURPOSE 400GM", 1300.0, 1, False),
    ("EPIMOL B ALL PURPOSE CREAM 450G", 1900.0, 2, False),
    ("EPIMOL B PLUS CREAM 450G", 2000.0, 1, False),
    ("EPOSOFT SOFTGEL CAPS 30S", 1500.0, 1, False),
    ("EROSTIN 20MG TABS 10S", 50.0, 27, False),
    ("EROSTIN TABS 10MG 10S", 30.0, 30, False),
    ("ESOFAG 40MG TABS 30S", 30.0, 65, False),
    ("ESOMAC 20MG TABS 28S", 35.0, 124, False),
    ("ESOMAC 40MG TABS 14S", 75.0, 131, False),
    ("ESOMEPRAZOLE CAPS 20MG 30S", 20.0, 107, False),
    ("ESOMEPRAZOLE INJECTION 40MG", 500.0, 116, True),
    ("ESOMEPRAZOLE TABS 20MG 30S", 20.0, 153, False),
    ("ESOMEPRAZOLE TABS 40MG 30S", 40.0, 177, False),
    ("ESOPRIDE 20MG 30S", 65.0, 83, False),
    ("ESOPRIDE 40MG 30S", 90.0, 23, False),
    ("ETORICOXIB ETOFLAM MR TABS 10S", 100.0, 28, True),
    ("ETORIX 60MG TABS 40S", 50.0, 81, True),
    ("ETORIX TABS 120MG 20S", 75.0, 29, True),
    ("ETORIX TABS 90MG 30S", 60.0, 69, True),
    ("EUTHYROX 100MCG 30S", 500.0, 4, True),
    ("EUTHYROX 25MCG TABS 30S", 450.0, 6, True),
    ("EUTHYROX 50MG 30S", 450.0, 6, True),
    ("EVANIA EMPAGLIFLOZIN 25MG 10S", 85.0, 10, True),
    ("EXFORGE HCT TABS 10/160MG 28S", 1600.0, 1, True),
    ("EZEEVIT KID VITAMIN C+ZINC 20S", 500.0, 5, False),
    ("FASTUM GEL 20GM", 500.0, 1, False),
    ("FASTUM GEL 30GM", 750.0, 4, False),
    ("FEBO G 80MG TABS", 250.0, 5, True),
    ("FEMIPLAN PILLS 28S", 200.0, 10, True),
    ("FENPLUS SUSPENSION 100ML", 400.0, 4, False),
    ("FEROGLOBIN CAPS 30S", 1500.0, 2, False),
    ("FEROGLOBIN LIQUID 200ML", 1200.0, 3, False),
    ("FERTILION F 30S", 2100.0, 1, False),
    ("FERTILON M CAPS 30S", 2600.0, 1, False),
    ("FEXET TABS 120MG 20S", 70.0, 74, False),
    ("FEXET TABS 180MG 20S", 85.0, 71, False),
    ("FIBO SACHET 10S", 700.0, 2, False),
    ("FIBO SYRUP 120ML", 550.0, 6, False),
    ("FINEMOX CV 625MG TABS 10S", 500.0, 13, True),
    ("FINOSIN TABS 30S", 2100.0, 1, True),
    ("FLAMOSET 10MG TABS 100S LEVOCETRIZINE", 10.0, 54, False),
    ("FLAMOX ORAL SUSPENSION 250MG/5ML 100ML", 550.0, 7, True),
    ("FLATAMEAL DS SYRUP 200ML", 600.0, 5, False),
    ("FLATAMEAL-DS 200S", 20.0, 108, False),
    ("FLAZINE CREAM 15G", 200.0, 4, False),
    ("FLONA NASAL SPRAY 120 SPRAY", 1100.0, 6, False),
    ("FLORANORM SACHETS 10S", 130.0, 141, False),
    ("FLUCLOXACILLIN 250MG CAPS 100S", 10.0, 260, True),
    ("FLUCLOXACILLIN 500MG CAPS 100S", 15.0, 370, True),
    ("FLUCLOXACILLIN DRY POWDER 100ML", 400.0, 3, True),
    ("FLUCOLDEX E SUSPENSION 100ML", 300.0, 2, False),
    ("FLUCOLDEX TABS 12S", 150.0, 14, False),
    ("FLUCONAZOLE SUSPENSION 35ML", 350.0, 4, True),
    ("FLUCONAZOLE 150MG TABS 1S", 100.0, 15, True),
    ("FLUCONAZOLE INFUSION 100ML", 500.0, 10, True),
    ("FLUCONAZOLE SUSPENSION 60ML", 400.0, 3, True),
    ("FLUDEX C TABS 10S", 150.0, 16, True),
    ("FLUGONE CAPS 10S", 150.0, 27, False),
    ("FLUGONE DM 60ML", 300.0, 9, False),
    ("FLUGONE DM COUGH SYRUP 120ML", 400.0, 7, False),
    ("FLUGONE P+ SYRUP 120ML", 400.0, 6, False),
    ("FLUGONE P+ SYRUP 60ML", 350.0, 8, False),
    ("FOLEY CATHETER 2WAY G18", 200.0, 5, False),
    ("FOLEY CATHETER 2WAYS FG14", 200.0, 4, False),
    ("FOLEY CATHETER 2WAYS SIZE 16", 200.0, 5, False),
    ("FOLIC ACID TABS 100S", 10.0, 70, False),
    ("FOLIC ACID TABS 28S", 400.0, 2, False),
    ("FORALIN 100MCG INHALER 120D", 2000.0, 3, True),
    ("FOSFOMYCIN SACHETS MONODOSE", 1400.0, 1, True),
    ("FRUSEMIDE INJECTION 20MG/2ML", 200.0, 10, True),
    ("FRUSEMIDE TABS 40MG 100S", 10.0, 70, True),
    ("FUCIDIN CREAM 30G", 1150.0, 1, True),
    ("FUNBACT-A CREAM 30GM", 300.0, 3, False),
    ("FUROSEMIDE 20MG INJECTION", 300.0, 10, True),
]

with app.app_context():
    count = 0
    for item in medicines_batch4:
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
    print(f"✅ Batch 4: {count} medicines seeded")
