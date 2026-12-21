"""Rebuild curated public-source snapshot. This is not a copy of the regional directory."""
import json,re
from pathlib import Path
ROOT=Path(__file__).parent
rows=[]
LIF="https://www.lif.se/om-lif/medlemmar/"
KI="https://www.kiinnovation.se/incubator-companies/"
MAP="https://industrymap.ssci.se/"
EV1="https://www.linkedin.com/posts/nucleatehq_lifescience-innovation-sweden-activity-7394008982102798337-xGwM"
EV2="https://www.linkedin.com/posts/nucleatehq_biotech-lifesciences-immunology-activity-7430266950896844800-3TlN"
BEYOND="https://se.linkedin.com/posts/novartis-sverige_beyond-vi-beh%C3%B6ver-bli-b%C3%A4ttre-p%C3%A5-att-f%C3%B6rst%C3%A5-activity-7535976821880971264-efIM"
POST1="https://www.linkedin.com/feed/update/urn%3Ali%3Aactivity%3A7398617919942893573/"
IND="https://industrifonden.com/portfolio-category/life-science/"
HAD="https://hadeanventures.com/portfolio/"
def add(name,cat,region,topic,route,src,summary,*,scope="Greater Stockholm",rel="No public Nucleate record identified",event=None,engage=2,expertise=4,capacity=None,contact=3,sector=5,audience=4):
    slug=re.sub(r'[^a-z0-9]+','-',name.lower()).strip('-')
    local=5 if scope=="Greater Stockholm" else (2 if scope=="Regional lead" else 1)
    relation=5 if rel.startswith("Public: sponsor") else (4 if rel.startswith("Public: speaker") or rel.startswith("Public: venue") else (3 if rel.startswith("Public: ecosystem") else (2 if rel.startswith("Portfolio owner") else None)))
    ev=[dict(id=slug+"-1",label="Public organisation or directory source",url=src,summary=summary)]
    if event: ev.append(dict(id=slug+"-event",label="Public event record",url=event,summary=rel.replace("Public: ","")))
    roles={"Pharma":"External partnerships, medical education or corporate affairs","Biotech":"Scientific or business development leadership","Medtech / diagnostics":"Clinical, product or partnerships leadership","Healthtech":"Founder, product or partnerships leadership","VC / investor":"Life science investment or platform team","Innovation agency / hub":"Innovation programme or ecosystem lead","Industry association":"Community or events team","Service / tools":"Life science partnerships or marketing lead","Venue / ecosystem":"Community or events partnerships team","Academia / research":"Research group or innovation engagement lead"}
    rows.append(dict(id=slug,name=name,category=cat,region=region,scope=scope,topic=topic,contact_role=roles[cat],contact_url=route,
      relationship=rel,evidence=ev,signals=dict(sector=sector,local=local,audience=audience,innovation=engage,expertise=expertise,relationship=relation,activation=capacity,contact=contact),
      angle=f"Explore a programme contribution focused on {topic}.",unknown="Confirm the relevant contact, current availability and permitted collaboration format; no sponsorship budget or willingness is established."))
# Public Nucleate records are separate from portfolio-owner reported history.
add("Chiesi Nordic","Pharma","Stockholm / Solna","translational science and industry perspectives","https://www.chiesipharma.se/en/contact/","https://www.chiesipharma.se/en/contact/","Swedish corporate office in Stockholm and rare-disease R&D presence in Solna.",rel="Public: sponsor/supporter, Sweden’s Innovation Edge (2025) and From Nobel to Nasdaq (2026)",event=EV1,engage=5,capacity=5,contact=5)
rows[-1]["evidence"].append(dict(id="chiesi-nobel",label="From Nobel to Nasdaq",url=EV2,summary="Nucleate listed support from Chiesi Nordic and Vectura."))
add("Novartis Sweden","Pharma","Kista","patient-centred innovation and market access","https://www.novartis.com/se-se/om-novartis/kontakta-oss","https://www.novartis.com/se-se/om-novartis","Swedish operations in Kista with a focus on developing and commercialising medicines.",rel="Public: ecosystem connection via Beyond panel; Nucleate sponsorship not publicly verified",event=BEYOND,engage=5,contact=5)
add("Sartorius","Service / tools","Nordic relevance; Stockholm office not verified","bioprocessing and research-to-manufacturing workflows","https://www.sartorius.com/en/contact-us/local-contact","https://www.sartorius.com/en/contact-us/local-contact","Official contact directory lists Swedish operations in Malmö and Umeå; no Stockholm office verified.",scope="Nordic relevance",rel="Portfolio owner reports prior collaboration; public event verification pending",engage=3,contact=4)
add("Vectura","Venue / ecosystem","Stockholm / Hagastaden","innovation environments and event hosting","https://vectura.se/contact/","https://vectura.se/","Develops innovation campuses, including Forskaren in Hagastaden.",rel="Public: venue partner/supporter, Sweden’s Innovation Edge and From Nobel to Nasdaq",event=EV2,engage=5,capacity=5,contact=5)
add("The Park","Venue / ecosystem","Hagastaden, Stockholm","community building and event hosting",EV1,POST1,"Public event coverage identifies The Park as host and event supporter.",rel="Public: venue partner/supporter, Sweden’s Innovation Edge (2025)",event=EV1,engage=5,capacity=5,contact=3)
add("AAX Biotech","Biotech","Solna","antibody development and building a biotech company","https://www.aaxbiotech.com/contactus","https://www.aaxbiotech.com/contactus","Solna company developing next-generation therapeutics with biotech and pharma collaborators.",rel="Public: speaker organisation, Sweden’s Innovation Edge (2025)",event=EV1,engage=5,expertise=5,contact=5)
add("Oxcia","Biotech","Stockholm ecosystem; office to verify","DNA damage-response research and science-to-startup translation","https://oxcia.com/","https://oxcia.com/","Biotech focused on oxidative DNA damage and DNA damage response.",scope="Regional lead",rel="Public: speaker organisation, Sweden’s Innovation Edge (2025)",event=EV1,engage=5,expertise=5)
add("EY","Service / tools","Stockholm event participation","life science strategy and commercialisation",EV1,EV1,"Nucleate event announcement lists an EY client executive as panelist.",rel="Public: speaker organisation, Sweden’s Innovation Edge (2025)",event=EV1,engage=5,expertise=5,sector=3)
add("Karolinska Institutet","Academia / research","Solna / Stockholm","academic spinouts and translational research","https://ki.se/en/collaboration","https://ki.se/en/collaboration/industry-collaborations/partner-with-medical-and-life-science-researchers","KI describes industry collaboration through its external engagement function.",rel="Public: speaker organisation, Sweden’s Innovation Edge and From Nobel to Nasdaq",event=EV2,engage=5,expertise=5,contact=4)
add("Diamyd Medical","Biotech","Stockholm","precision medicine and clinical translation","https://www.diamyd.com/docs/Contact.aspx","https://www.diamyd.com/docs/Contact.aspx","Stockholm biotech with a dedicated corporate partnering contact route.",rel="Public: speaker organisation, From Nobel to Nasdaq (2026)",event=EV2,engage=5,expertise=5,contact=5)
add("KI Innovation / KI Science Park","Innovation agency / hub","Solna / Hagastaden","research commercialisation and founder support","https://www.kiinnovation.se/membership-and-more/","https://www.kiinnovation.se/membership-and-more/","Life science community offers events, collaboration and a sponsorship programme for its own activities.",rel="Public: speaker organisation, From Nobel to Nasdaq (2026)",event=EV2,engage=5,expertise=5,contact=5,capacity=3)
add("Life Science Invest","VC / investor","Stockholm event participation; office to verify","angel investing and early biotech financing","https://lifescienceinvest.se/","https://lifescienceinvest.se/business-angels/lsi-alpha/magnus-klaesson/","Investment network has entrepreneurial and pharmaceutical industry expertise.",scope="Regional lead",rel="Public: speaker organisation, From Nobel to Nasdaq (2026)",event=EV2,engage=5,expertise=5)
add("Flemingsberg Science","Innovation agency / hub","Flemingsberg, Huddinge","healthcare innovation and academic–industry ecosystem partnerships","https://flemingsbergscience.se/en/klustermotor-life-science-flemingsberg/","https://flemingsbergscience.se/en/klustermotor-life-science-flemingsberg/","Regional cluster initiative supports collaboration between industry, academia and healthcare.",rel="Public: ecosystem connection via Beyond panel; not a Nucleate sponsorship",event=BEYOND,engage=5,expertise=5,contact=5)
# Additional pharma; LIF confirms local member address, not sponsorship interest.
pharmas=[
("AbbVie","Stockholm","industry–startup collaboration and drug development","https://www.abbvie.se/kontakta-oss.html","https://www.smileventurehub.com/portfolio-item/axx-biotech/","SmiLe identifies AAX Biotech as a winner of AbbVie's Scandinavian startup initiative.",5),
("AstraZeneca","Hagastaden, Stockholm","drug development and research translation","https://www.astrazeneca.se",LIF,"Lif lists Stockholm operations at Forskaren.",3),
("Amgen","Solna","biologics development and industry careers","https://www.amgen.se/om-amgen/kontakta-oss","https://www.amgen.se/om-amgen/kontakta-oss","Company lists a Solna office and a media contact route.",2),
("Roche","Stockholm","precision medicine and science-to-clinic collaboration","https://www.roche.se",LIF,"Lif lists Roche's Swedish operations in Stockholm.",2),
("Pfizer","Sollentuna","clinical development and industry perspectives","https://www.pfizer.se",LIF,"Lif lists the company's Swedish address in Sollentuna.",2),
("GSK","Solna","vaccines, specialty medicines and clinical collaboration","https://www.gsk.com/en-gb/locations/sweden/","https://www.gsk.com/en-gb/locations/sweden/","Solna team works across clinical research, medical collaboration and commercial roles.",3),
("Bristol Myers Squibb","Solna","biopharma development and clinical innovation","https://www.bms.se",LIF,"Lif identifies a local office in Solna.",2),
("Bayer","Solna","pharmaceutical innovation and collaboration","https://www.bayer.se",LIF,"Lif identifies a local office in Solna.",2),
("Boehringer Ingelheim","Stockholm","pharmaceutical R&D and industry careers","https://www.boehringer-ingelheim.se",LIF,"Lif lists a Stockholm office.",2),
("Eli Lilly","Solna","new medicines and clinical development","https://www.lilly.se",LIF,"Lif lists a Solna office.",2),
("Gilead Sciences","Solna","biopharmaceutical research and impact","https://www.gilead.com",LIF,"Lif lists Solna operations.",2),
("J&J Innovative Medicine","Solna","translational medicine and healthcare innovation","https://www.janssen.com/sweden",LIF,"Lif lists a Solna office.",2),
("MSD","Stockholm","clinical innovation and industry engagement","https://www.msd.se",LIF,"Lif lists Stockholm operations.",2),
("Merck","Solna","AI-led drug discovery and academia–industry collaboration","https://www.merck.se","https://www.scilifelab.se/data-driven/ddls-research-school/industry-collaboration/","Merck describes AI drug-discovery research with Stockholm University and interest in further research collaboration.",4),
("Sanofi","Stockholm","biopharma development and scientific careers","https://www.sanofi.se",LIF,"Lif lists Stockholm operations.",2),
("Takeda","Stockholm","patient-focused drug development","https://www.takeda.se",LIF,"Lif lists the Swedish office in Stockholm.",2),
("Biogen","Stockholm","neuroscience and biotech translation","https://www.biogen.com",LIF,"Lif lists a Stockholm office.",2),
("BioMarin","Stockholm","rare-disease drug development","https://www.biomarin.com",LIF,"Lif lists Stockholm operations.",2),
("Alnylam","Stockholm","RNA therapeutics and drug development",LIF,LIF,"Lif lists a Stockholm office.",2),
("Angelini Pharma","Stockholm","drug development and industry perspectives",LIF,LIF,"Lif lists a Stockholm office.",2),
("CSL Behring","Danderyd","biologics and rare-disease therapeutics","https://www.cslbehring.se",LIF,"Lif lists local operations in Danderyd.",2),
("Eisai","Danderyd","translation and pharmaceutical development","https://www.eisai.eu",LIF,"Lif lists a Danderyd office.",2),
("Incyte","Stockholm","oncology research and commercialisation","https://www.incyte.com",LIF,"Lif lists Stockholm operations.",2),
("Ipsen","Kista","specialty medicine and clinical translation","https://www.ipsennordic.com",LIF,"Lif lists an office in Kista.",2),
("Kyowa Kirin","Kista","specialty biopharmaceutical innovation",LIF,LIF,"Lif lists local operations in Kista.",2),
("Norgine","Stockholm","specialty pharma and industry careers","https://www.norgine.com",LIF,"Lif lists Stockholm operations.",2),
("Octapharma","Stockholm","biologics manufacturing and clinical innovation","https://www.octapharma.se",LIF,"Lif lists Stockholm operations.",2),
("Orion Pharma","Danderyd","Nordic pharmaceutical innovation","https://www.orionpharma.se",LIF,"Lif lists local operations in Danderyd.",2),
("Otsuka","Stockholm","therapeutic innovation and industry perspectives","https://www.otsuka.se",LIF,"Lif lists a Stockholm address.",2),
("Pierre Fabre","Stockholm","pharmaceutical innovation and research translation","https://www.pierre-fabre.com",LIF,"Lif lists Stockholm operations.",2),
("Santen","Solna","ophthalmology innovation","https://www.santen.se",LIF,"Lif lists a Solna location.",2),
("Servier","Solna","therapeutic development and industry careers","https://www.servier.se",LIF,"Lif lists Solna operations.",2),
("UCB","Stockholm","specialty medicine and industry perspectives","https://www.ucb.com",LIF,"Lif lists a Stockholm office.",2),
("Tillotts Pharma","Bromma","specialty pharma and scientific engagement","https://www.tillotts.se",LIF,"Lif lists Bromma operations.",2),
("Sobi","Solna","rare diseases and biotech translation","https://www.sobi.com",LIF,"Lif lists local Swedish operations in Solna.",2),
("Moberg Pharma","Bromma","local biotech commercialisation","https://www.mobergderma.se",LIF,"Lif lists Bromma operations.",2),
]
for n,reg,t,route,src,summ,eng in pharmas:
    add(n,"Pharma",reg,t,route,src,summ,engage=eng,contact=4)
# Verified local companies.
for n,cat,reg,t,route,src,summ,eng in [
("Oncopeptides","Biotech","Stockholm","targeted oncology treatments and company building","https://oncopeptides.com/sv/kontakt/","https://oncopeptides.com/about/","Stockholm-headquartered oncology biotech.",3),
("BioArctic","Biotech","Stockholm","antibody therapies and global research partnerships","https://www.bioarctic.com/about-us/","https://www.bioarctic.com/about-us/","Research-based biopharma developing treatments for neurodegenerative disorders.",4),
("Sigrid Therapeutics","Biotech","Sundbyberg","metabolic disease prevention and clinical development","https://www.sigridthx.com/contact","https://www.sigridthx.com/contact","Lists Sundbyberg location and collaboration inquiries.",3),
("Attgeno","Biotech","Stockholm","cardiovascular medicine and development milestones","https://attgeno.com",HAD,"Hadean identifies a Stockholm drug development company working on acute cardiovascular conditions.",3),
("Gesynta Pharma","Biotech","Stockholm","inflammation therapeutics and financing","https://www.gesynta.se","https://hadeanventures.com/news-article-gesynta-pharma-announces-second-closing-of-series-b-now-totaling-sek-347m-healthcap-and-hadean-growth-fund-join-strong-investor-syndicate/","Investor news identifies a Stockholm financing round for the biotech.",4),
("Medivir","Biotech","Stockholm / Huddinge","oncology research and commercial development","https://www.medivir.com",LIF,"Lif lists Stockholm and Huddinge contact details.",2),
("Dilafor","Biotech","Solna","clinical-stage company development","https://www.dilafor.com",LIF,"Lif lists KI Science Park in Solna.",3),
("iCoat Medical","Biotech","Stockholm","translating innovative medical technologies","https://www.icoatmedical.com",LIF,"Lif lists Stockholm operations.",2),
("Elekta","Medtech / diagnostics","Stockholm","oncology technology and product commercialisation","https://www.elekta.com/company/offices/","https://www.elekta.com/company/offices/","Head office and legal manufacturer in Stockholm.",2),
("RaySearch Laboratories","Medtech / diagnostics","Stockholm","radiotherapy software and research-to-product","https://www.raysearchlabs.com/contact/","https://www.raysearchlabs.com/contact/","Stockholm headquarters hosts most of the company's R&D.",3),
("Ascilion","Medtech / diagnostics","Kista","biomarkers, biosensing and industry–academic collaboration","https://www.ascilion.com/contact","https://www.ascilion.com/contact","Kista company describes collaborations with industry, hospitals and universities in molecular diagnostics.",5),
("Symcel","Medtech / diagnostics","Solna / Stockholm","cell and microbial testing and scientific product development","https://symcel.com/contact","https://symcel.com/contact","Stockholm contact page offers research and testing product support.",3),
("B. Braun","Medtech / diagnostics","Danderyd","medical technology and healthcare collaboration","https://www.bbraun.se",LIF,"Lif lists a Danderyd location.",2),
("Bausch + Lomb","Medtech / diagnostics","Stockholm","vision care and medical technology","https://www.bausch.co.uk",LIF,"Lif lists Stockholm operations.",2),
("Sectra Medical","Medtech / diagnostics","Stockholm office","medical imaging technology and healthcare digitalisation","https://medical.sectra.com/contact/contact-sectra-sweden/","https://medical.sectra.com/contact/contact-sectra-sweden/","Company lists a Swedish medical contact in Stockholm.",2),
("Tandem Health","Healthtech","Stockholm","clinical AI, product development and international growth","https://tandemhealth.ai/about/our-story","https://tandemhealth.ai/about/our-story","AI medical assistant company lists a Stockholm office and European healthcare customers.",4),
("Neko Health","Healthtech","Stockholm","preventive care, diagnostics and health technology","https://www.nekohealth.com/se/sv/om","https://www.nekohealth.com/se/sv/om","Describes developing its preventive health devices in Stockholm.",4),
("Alex Therapeutics","Healthtech","Stockholm","digital therapeutics and AI-enabled mental health","https://hadeanventures.com/portfolio/",HAD,"Hadean identifies a Stockholm digital therapeutics business.",3),
]:
    add(n,cat,reg,t,route,src,summ,engage=eng,contact=4)
# Regional leads: incubator/alumni listing is evidence of ecosystem links, not current address.
inc=[
("3N Bio","Medtech / diagnostics","antimicrobial resistance diagnostics","https://www.3n-bio.com"),
("AnaCardio","Biotech","heart failure therapeutics","https://anacardio.com"),
("Analecto","Medtech / diagnostics","precision medicine for chronic infection","https://www.analecto.com"),
("ApiRays","Medtech / diagnostics","bacterial infection diagnostics","https://www.apirays.com"),
("APLEX Bio","Biotech","multiplex biomarker detection","https://www.aplex.bio"),
("AsthmaTuner","Healthtech","digital asthma management","https://asthmatuner.se"),
("Basic Genomics","Biotech","single-cell nucleic acid analysis","https://www.basic-genomics.eu"),
("Brainsafe","Healthtech","concussion rehabilitation","https://brainsafe.se"),
("Ciprocity","Service / tools","microscopy technology","https://www.ciprocity.bio"),
("FenoMark Diagnostics","Medtech / diagnostics","cancer treatment decision diagnostics","https://www.fenomarkdiagnostics.com"),
("Geras Solutions","Healthtech","dementia decision support","https://gerassolutions.com"),
("HAGA.BIO","Biotech","spatial biomarker technologies","https://www.hagabioscience.com"),
("HepaPredict","Service / tools","drug metabolism and toxicity research","https://www.hepapredict.com"),
("Intelligyn","Healthtech","AI-based medical imaging support","https://www.intelligyn.ai"),
("JoinCells","Biotech","stem cell expansion","https://www.joincells.se"),
("Key2Brain","Biotech","brain-targeted drug delivery","https://www.key2brain.com"),
("Medify","Healthtech","clinical professional training","https://medify.life"),
("Microcardix","Medtech / diagnostics","biopsy technology","https://www.microcardix.com"),
("Moligo Technologies","Biotech","DNA manufacturing and gene technology","https://www.moligotechnologies.com"),
("Moltic Pharma","Biotech","neurological drug discovery","https://www.molticpharma.com"),
("NEXUS Epigenomics","Biotech","epigenomic profiling","https://www.nexus-epigenomics.com"),
("NorthernLight Diagnostics","Medtech / diagnostics","antidepressant response diagnostics","https://northernlightdiagnostics.com"),
("OneTwo Analytics","Healthtech","diabetes decision support","https://onetwo-analytics.com"),
("P3S","Healthtech","patient safety surveillance","https://www.p3s.se"),
("SeqCure Immunology","Biotech","cellular oncology immunotherapy","https://www.seqcureimmunology.com"),
("SEQURNA","Biotech","RNA preservation","https://www.sequrna.com"),
("Serendo Therapeutics","Biotech","autoimmune precision therapeutics","https://serendotx.com"),
("StratiPath","Medtech / diagnostics","AI-enabled cancer diagnostics","https://www.stratipath.com"),
("Thermaiscan","Medtech / diagnostics","breast cancer technology","https://www.thermaiscan.com"),
("ToxoTech","Biotech","toxin-derived therapeutics","https://www.toxotech.se"),
("True Dose","Medtech / diagnostics","precision drug monitoring","https://www.truedose.se"),
("Volumeer","Medtech / diagnostics","blood sample technology","https://www.volumeer.se"),
("Zerocyte","Medtech / diagnostics","maternal health technology","https://www.zerocyte.com"),
]
for n,cat,t,route in inc:
    add(n,cat,"KI incubator/alumni; current address to verify",t,route,KI,"Listed in KI Innovation's incubator or alumni directory; current company status and location require confirmation.",scope="Regional lead",engage=4,contact=2)
# Additional priority investors and enabling organisations.
for n,cat,reg,t,route,src,summ,eng,scope in [
("Industrifonden","VC / investor","Stockholm","early-stage life science investing","https://industrifonden.com/portfolio-category/life-science/",IND,"Stockholm-based venture fund has a dedicated life science portfolio.",5,"Greater Stockholm"),
("HealthCap","VC / investor","Stockholm","breakthrough therapies and venture investment","https://www.healthcap.eu/contact/","https://www.healthcap.eu/","Life science investor and company builder with Stockholm office.",4,"Greater Stockholm"),
("Hadean Ventures","VC / investor","Solna","science-led venture capital and fundraising","https://hadeanventures.com/contact/","https://hadeanventures.com/contact/","Lists a KI Science Park office in Solna.",4,"Greater Stockholm"),
("Eir Ventures","VC / investor","Stockholm","Nordic biotech and early financing","https://eirventures.eu/contact/","https://eirventures.eu/contact/","Venture firm has a Stockholm office.",4,"Greater Stockholm"),
("Flerie","VC / investor","Stockholm","biotech investment and company building","https://www.flerie.com/en/about/","https://www.flerie.com/en/about/","Stockholm-based biotech and pharmaceutical investor supporting science-led entrepreneurs.",5,"Greater Stockholm"),
("KDventures","VC / investor","Solna","commercial development and life science investment","https://www.kd-ventures.com/en/about-us","https://www.kd-ventures.com/en/about-us","Life science portfolio investor located at KI Science Park.",4,"Greater Stockholm"),
("Sciety","VC / investor","Stockholm","Nordic life science and healthtech fundraising","https://sciety.com/about-us/","https://swedenbio.se/en/medlemmar/sciety-ab/","Industry association lists a life science and healthtech investor syndicate.",4,"Greater Stockholm"),
("Voima Ventures","VC / investor","Stockholm","deep-tech research spinouts and early investment","https://voimaventures.com/","https://voimaventures.com/","Science-driven deep-tech investor lists Stockholm office.",4,"Greater Stockholm"),
("Sting","Innovation agency / hub","Stockholm","health startup growth and commercialisation","https://www.sting.co/about/sting-projects","https://www.sting.co/about/sting-projects","Health Action supports health and life science companies with collaborations, growth and investment.",5,"Greater Stockholm"),
("SwedenBIO","Industry association","Stockholm","industry networks and life science partnerships","https://swedenbio.se/information-in-english/","https://swedenbio.se/kalendarium/swedenbio-summit-2026/","Stockholm summit features sector networking and collaborative programmes.",5,"Greater Stockholm"),
("Stockholm Science City","Innovation agency / hub","Stockholm / Hagastaden","ecosystem development and cross-sector collaboration","https://ssci.se/en/life-science-map","https://ssci.se/vad-vi-gor","Promotes Stockholm life science innovation environments, particularly Hagastaden.",5,"Greater Stockholm"),
("Vinnova","Innovation agency / hub","Stockholm","public innovation funding and founder education","https://www.vinnova.se/en/innovation/life-sciences/","https://www.vinnova.se/en/about-us/our-mission/","Public innovation agency based in Stockholm; funding is governed by formal programmes.",5,"Greater Stockholm"),
("KTH Innovation","Innovation agency / hub","Stockholm","technology transfer and scientific entrepreneurship","https://www.kth.se/en/om/innovation/om","https://www.kth.se/en/om/innovation/om","Supports innovation and entrepreneurship in the Stockholm ecosystem.",5,"Greater Stockholm"),
("Business Sweden","Innovation agency / hub","National mandate; Stockholm–Uppsala relevance","international expansion and life science market access","https://www.business-sweden.com/campaigns/join-sweden/life-science/","https://www.business-sweden.com/campaigns/join-sweden/life-science/","Promotes life science investment and international commercial development in Sweden.",5,"Nordic relevance"),
("SciLifeLab","Academia / research","Stockholm regional activities","data-driven life science and academia–industry research","https://www.scilifelab.se/data-driven/ddls-research-school/industry-collaboration/","https://www.scilifelab.se/data-driven/ddls-research-school/industry-collaboration/","Public platform identifies industry–academia research collaboration opportunities.",5,"Greater Stockholm"),
("Precisium AI","Biotech","Sweden; Stockholm location unverified","AI-driven drug discovery and spatial omics","https://www.scilifelab.se/data-driven/ddls-research-school/industry-collaboration/","https://www.scilifelab.se/data-driven/ddls-research-school/industry-collaboration/","Listed as a Swedish biotech seeking research collaborations in AI and computational biology.",4,"Regional lead"),
]:
    add(n,cat,reg,t,route,src,summ,scope=scope,engage=eng,contact=4,expertise=5)
# Broad discovery list for additional prospects explicitly listed in the Stockholm/Uppsala industry map.
# Exact city, activity and current entity status remain to be verified.
for n,cat,t in [
("Abbott Medical Sweden","Medtech / diagnostics","medical devices"),("Abbott Rapid Diagnostics","Medtech / diagnostics","rapid diagnostics"),("Bactiguard","Medtech / diagnostics","infection prevention"),("Baxter Medical","Medtech / diagnostics","healthcare technology"),("Becton Dickinson Sweden","Medtech / diagnostics","medical technology"),("Beckman Coulter","Medtech / diagnostics","diagnostic and laboratory workflows"),("Bio-Rad Laboratories","Service / tools","research and diagnostic tools"),("A3P Biomedical","Medtech / diagnostics","biomarker diagnostics"),("Abera Bioscience","Biotech","biotechnology"),("Alvotech Sweden","Biotech","biopharmaceutical innovation"),("Asker Healthcare","Medtech / diagnostics","healthcare supply and devices"),("Atlas Antibodies","Service / tools","antibody tools"),("Attana","Service / tools","biosensor research tools"),("AddLife","Medtech / diagnostics","life science technology"),("Aventera Antibodies","Biotech","antibody research"),("Atrogi","Biotech","therapeutic innovation"),("AroCell","Medtech / diagnostics","diagnostics"),("Avia Pharma","Pharma","pharmaceutical commercialisation"),("Avanos Medical","Medtech / diagnostics","medical devices"),("Ascensia Diabetes Care","Medtech / diagnostics","diabetes monitoring"),("BCB Medical","Healthtech","health data"),("BeOne Medicines Sweden","Pharma","oncology innovation"),("Bioservo","Medtech / diagnostics","assistive technology"),("Cytiva","Service / tools","bioprocessing"),("Getinge","Medtech / diagnostics","medical technology"),("Xbrane Biopharma","Biotech","biologics"),("Sprint Bioscience","Biotech","drug discovery"),("Anocca","Biotech","cell therapy"),("Affibody","Biotech","biologic drug development")]:
    # The first subset was explicitly returned by the directory; remaining names use separate verified evidence where available.
    if n in {"Bioservo","Cytiva","Getinge","Xbrane Biopharma","Affibody"}: continue
    if n=="Sprint Bioscience":
        src="https://sprintbioscience.com/en/"; summ="Company describes its work on drug candidates for cancer treatment."
    elif n=="Anocca":
        src="https://www.anocca.com/company/about"; summ="Company describes its T-cell therapy technology and development operations in Sweden."
    else:
        src=MAP; summ="Name appears in the Stockholm–Uppsala life science map; proposed sector and focus are discovery annotations, requiring verification."
    add(n,cat,"Stockholm–Uppsala regional lead; city to verify",t,src,src,summ,scope="Regional lead",engage=1,expertise=3,contact=1,audience=3)
# Distinct scores from observed engagement; unverified financial signal stays null.
assert len({r["id"] for r in rows})==len(rows)
(ROOT/"data.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2))
from collections import Counter
print(len(rows),Counter(r["category"] for r in rows),Counter(r["scope"] for r in rows))
