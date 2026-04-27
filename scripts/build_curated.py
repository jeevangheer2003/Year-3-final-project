# build_curated.py — adds manually curated CS topic categories and industry links
# to each researcher in researchers.json.
#
# Run this after scrape.py.
# Topics are assigned by hand based on each researcher's actual research area.
# Industry links are derived from their biographies, research interests, and known
# collaborations with industry/government bodies.

import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

# ---------------------------------------------------------------------------
# The 12 clean CS topic categories used across the site
# ---------------------------------------------------------------------------
TOPICS = [
    "Artificial Intelligence & Machine Learning",
    "Cybersecurity & Privacy",
    "Robotics & Autonomous Systems",
    "Natural Language Processing",
    "Computer Networks & Communications",
    "Human-Computer Interaction",
    "Data Science & Analytics",
    "Software Engineering",
    "Computer Vision & Image Processing",
    "Distributed Systems & Cloud Computing",
    "Evolutionary Computing & Optimisation",
    "Blockchain & Decentralised Systems",
]

# ---------------------------------------------------------------------------
# Manual curation: topic assignments and industry links per researcher
# ---------------------------------------------------------------------------
CURATED = {
    "jose-m-alcaraz-calero": {
        "cs_topics": ["Computer Networks & Communications", "Cybersecurity & Privacy", "Distributed Systems & Cloud Computing"],
        "industry_links": ["Telefonica", "Ericsson", "BT", "NIST (USA)", "European Commission H2020"]
    },
    "emeka-abakasanga": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Computer Networks & Communications", "Data Science & Analytics"],
        "industry_links": ["NHS", "NIHR (National Institute for Health Research)", "Healthcare AI sector"]
    },
    "john-blake": {
        "cs_topics": ["Natural Language Processing", "Software Engineering"],
        "industry_links": ["Home Office", "INTERPOL", "Law enforcement agencies", "UK courts"]
    },
    "ricardo-melo-czekster": {
        "cs_topics": ["Cybersecurity & Privacy", "Software Engineering"],
        "industry_links": ["GCHQ", "NCSC (National Cyber Security Centre)", "NHS Digital", "Critical infrastructure operators"]
    },
    "kaniz-fatema": {
        "cs_topics": ["Cybersecurity & Privacy", "Data Science & Analytics", "Distributed Systems & Cloud Computing"],
        "industry_links": ["Information Commissioner's Office (ICO)", "NHS Digital", "Cloud service providers"]
    },
    "paul-grace": {
        "cs_topics": ["Distributed Systems & Cloud Computing", "Software Engineering", "Computer Networks & Communications"],
        "industry_links": ["BT", "Vodafone", "EU H2020 FIESTA-IoT project", "IBM Research"]
    },
    "lilit-hakobyan": {
        "cs_topics": ["Human-Computer Interaction"],
        "industry_links": ["NHS", "Age UK", "RNIB (Royal National Institute of Blind People)", "Assistive technology sector"]
    },
    "amal-htait": {
        "cs_topics": ["Natural Language Processing", "Data Science & Analytics"],
        "industry_links": ["BBC", "Social media analytics companies", "Information retrieval industry"]
    },
    "vitor-jesus": {
        "cs_topics": ["Blockchain & Decentralised Systems", "Cybersecurity & Privacy"],
        "industry_links": ["Financial services sector", "HMRC", "FinTech companies", "EU blockchain initiatives"]
    },
    "nitin-naik": {
        "cs_topics": ["Cybersecurity & Privacy", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["MOD (Ministry of Defence)", "Home Office", "NCSC", "Defence cyber sector"]
    },
    "fatemeh-raji": {
        "cs_topics": ["Cybersecurity & Privacy", "Blockchain & Decentralised Systems"],
        "industry_links": ["Information Commissioner's Office (ICO)", "Financial sector", "Social media platforms"]
    },
    "hai-wang": {
        "cs_topics": ["Data Science & Analytics", "Software Engineering"],
        "industry_links": ["BBC", "NHS", "Semantic web industry", "Knowledge graph sector"]
    },
    "thais-christina-webber-dos-santos": {
        "cs_topics": ["Cybersecurity & Privacy", "Data Science & Analytics"],
        "industry_links": ["NHS Digital", "Healthcare data sector", "GDPR compliance industry"]
    },
    "sylvia-wong": {
        "cs_topics": ["Natural Language Processing", "Human-Computer Interaction"],
        "industry_links": ["BBC", "Accessibility services", "EdTech companies", "Speech technology industry"]
    },
    "hongxia-wang": {
        "cs_topics": ["Computer Networks & Communications", "Data Science & Analytics"],
        "industry_links": ["Birmingham City Council", "Smart city initiatives", "IoT industry"]
    },
    "richard-lee": {
        "cs_topics": ["Human-Computer Interaction", "Software Engineering"],
        "industry_links": ["JISC", "Higher education institutions", "EdTech sector"]
    },
    "sourav-saha": {
        "cs_topics": ["Blockchain & Decentralised Systems", "Cybersecurity & Privacy", "Computer Networks & Communications"],
        "industry_links": ["FinTech sector", "Smart contract platforms", "Cybersecurity companies"]
    },
    "dr-roy-benson": {
        "cs_topics": ["Software Engineering", "Human-Computer Interaction"],
        "industry_links": ["Software development industry", "Engineering education bodies"]
    },
    "abinaya-sowriraghavan": {
        "cs_topics": ["Human-Computer Interaction", "Software Engineering"],
        "industry_links": ["EdTech companies", "UX design industry", "Accessibility sector"]
    },
    "diego-souza": {
        "cs_topics": ["Cybersecurity & Privacy", "Software Engineering"],
        "industry_links": ["Government security agencies", "Critical infrastructure sector", "Aston CyberHub"]
    },
    "xuhan-zhang": {
        "cs_topics": ["Natural Language Processing", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["Tech companies", "Search engine industry", "AI product companies"]
    },
    "nestor-leal-lopez": {
        "cs_topics": ["Computer Networks & Communications"],
        "industry_links": ["BT", "Vodafone", "EE", "Telecoms operators", "Aston CyberHub"]
    },
    "jahid-ali": {
        "cs_topics": ["Cybersecurity & Privacy", "Computer Networks & Communications"],
        "industry_links": ["NCSC", "Government cyber agencies", "Network security companies"]
    },
    "adebayo-daniel-omotola": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Data Science & Analytics"],
        "industry_links": ["AI research sector", "Data analytics industry"]
    },
    "samara-mayhoub": {
        "cs_topics": ["Computer Networks & Communications", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["Ericsson", "Nokia", "O2", "Telecoms operators", "O-RAN Alliance"]
    },
    "shahbaz-khan": {
        "cs_topics": ["Cybersecurity & Privacy", "Artificial Intelligence & Machine Learning", "Computer Vision & Image Processing"],
        "industry_links": ["Cybersecurity companies", "Healthcare IoT sector", "Image security industry"]
    },
    "martin-adams": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Robotics & Autonomous Systems"],
        "industry_links": ["Robotics industry", "AI research labs", "Autonomous systems companies"]
    },
    "lucy-bastin": {
        "cs_topics": ["Data Science & Analytics", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["Environment Agency", "Natural England", "NASA", "UK Space Agency", "GBIF"]
    },
    "roberto-alamino": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Data Science & Analytics"],
        "industry_links": ["Financial sector", "Complex systems consultancy"]
    },
    "chloe-barnes": {
        "cs_topics": ["Evolutionary Computing & Optimisation", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["Games industry", "Optimisation software companies", "AI research labs"]
    },
    "ulysses-bernardet": {
        "cs_topics": ["Human-Computer Interaction", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["Healthcare simulation industry", "Entertainment and media", "VR/AR companies"]
    },
    "james-borg": {
        "cs_topics": ["Evolutionary Computing & Optimisation", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["AI research labs", "Optimisation consulting", "Simulation industry"]
    },
    "damien-foster": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Data Science & Analytics"],
        "industry_links": ["AI research labs", "Data science industry", "Academic research networks"]
    },
    "maria-chli": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Robotics & Autonomous Systems"],
        "industry_links": ["Financial trading firms", "Autonomous systems companies", "Smart city projects"]
    },
    "zhuangzhuang-dai": {
        "cs_topics": ["Robotics & Autonomous Systems", "Human-Computer Interaction"],
        "industry_links": ["Manufacturing sector", "Healthcare robotics", "Smart home industry"]
    },
    "farzaneh-farhadi": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Distributed Systems & Cloud Computing"],
        "industry_links": ["National Grid", "EV charging companies", "Energy sector", "Smart grid operators"]
    },
    "shereen-fouad": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Computer Vision & Image Processing"],
        "industry_links": ["NHS", "Healthcare AI companies", "Medical imaging sector"]
    },
    "alexandros-giagkos": {
        "cs_topics": ["Robotics & Autonomous Systems"],
        "industry_links": ["Aerospace sector", "Defence (MOD)", "Drone delivery companies", "UK Civil Aviation Authority"]
    },
    "harry-goldingay": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Evolutionary Computing & Optimisation"],
        "industry_links": ["Logistics companies", "Supply chain optimisation sector"]
    },
    "hassan-aqeel-khan": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Computer Vision & Image Processing"],
        "industry_links": ["NHS", "Medical device companies", "Neuroscience research institutes"]
    },
    "aniko-ek%C3%A1rt": {
        "cs_topics": ["Evolutionary Computing & Optimisation", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["Scheduling and planning software", "Logistics sector", "Optimisation consulting"]
    },
    "alina-patelli": {
        "cs_topics": ["Evolutionary Computing & Optimisation", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["Transport for West Midlands", "Smart city operators", "Traffic management sector"]
    },
    "martin-rudorfer": {
        "cs_topics": ["Robotics & Autonomous Systems", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["Amazon Robotics", "Manufacturing automation sector", "Warehouse logistics companies"]
    },
    "elizabeth-wanner": {
        "cs_topics": ["Evolutionary Computing & Optimisation"],
        "industry_links": ["Energy sector", "Logistics companies", "Scheduling software industry"]
    },
    "joe-yuen": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Human-Computer Interaction"],
        "industry_links": ["EdTech companies", "Universities", "AI in education sector"]
    },
    "luis-j-manso": {
        "cs_topics": ["Robotics & Autonomous Systems", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["Healthcare robotics", "Retail automation", "Service robot companies"]
    },
    "debaleena-roy": {
        "cs_topics": ["Natural Language Processing", "Data Science & Analytics"],
        "industry_links": ["Financial services", "FinTech companies", "Banks and investment firms"]
    },
    "phil-weber": {
        "cs_topics": ["Natural Language Processing", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["INTERPOL", "Law enforcement agencies", "UK courts", "Forensic science services"]
    },
    "ziyang-wang": {
        "cs_topics": ["Computer Vision & Image Processing", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["NHS", "Medical device companies", "Radiology software sector"]
    },
    "rachel-dodd": {
        "cs_topics": ["Human-Computer Interaction"],
        "industry_links": ["Assistive technology companies", "NHS", "Disability charities"]
    },
    "giorgio-morales": {
        "cs_topics": ["Computer Vision & Image Processing", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["UK Space Agency", "ESA (European Space Agency)", "Satellite imagery companies"]
    },
    "ferhat-sadak": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Computer Vision & Image Processing"],
        "industry_links": ["NHS fertility clinics", "IVF sector", "Medical AI companies"]
    },
    "alireza-rastegarpanah": {
        "cs_topics": ["Robotics & Autonomous Systems", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["Jaguar Land Rover", "Automotive industry", "EV battery sector", "Manufacturing automation"]
    },
    "david-saad": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Data Science & Analytics"],
        "industry_links": ["Financial sector", "Telecommunications industry", "AI research labs"]
    },
    "gareth-woods": {
        "cs_topics": ["Software Engineering", "Human-Computer Interaction"],
        "industry_links": ["Engineering education bodies", "JISC", "Higher education sector"]
    },
    "harry-flynn": {
        "cs_topics": ["Data Science & Analytics", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["Financial services", "Data analytics companies", "Government data science"]
    },
    "laura-rebollo-neira": {
        "cs_topics": ["Data Science & Analytics", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["Defence sector", "Medical imaging companies", "Signal processing industry"]
    },
    "richard-nock": {
        "cs_topics": ["Cybersecurity & Privacy", "Computer Networks & Communications"],
        "industry_links": ["GCHQ", "BT Research", "Government communications", "Quantum security sector"]
    },
    "maurizio-catucci": {
        "cs_topics": ["Cybersecurity & Privacy", "Software Engineering"],
        "industry_links": ["NCSC", "Financial sector security", "Cybersecurity consulting"]
    },
    "dan-dai": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Computer Vision & Image Processing"],
        "industry_links": ["Tech companies", "Healthcare AI sector", "Computer vision industry"]
    },
    # New researchers added from full portal listing
    "dan-abudu": {
        "cs_topics": ["Software Engineering"],
        "industry_links": ["Higher education sector", "Software development industry"]
    },
    "robert-harrison": {
        "cs_topics": ["Software Engineering", "Human-Computer Interaction"],
        "industry_links": ["Higher education sector", "Software development industry"]
    },
    "md-shoyaib-hossain": {
        "cs_topics": ["Cybersecurity & Privacy", "Computer Networks & Communications"],
        "industry_links": ["Aston CyberHub", "Government cyber agencies", "Network security sector"]
    },
    "stuart-kerrigan": {
        "cs_topics": ["Cybersecurity & Privacy"],
        "industry_links": ["Aston CyberHub", "Cybersecurity industry"]
    },
    "kartik-padalkar": {
        "cs_topics": ["Cybersecurity & Privacy"],
        "industry_links": ["Aston CyberHub", "Cybersecurity companies"]
    },
    "poonam-patil": {
        "cs_topics": ["Cybersecurity & Privacy", "Data Science & Analytics"],
        "industry_links": ["Aston CyberHub", "Aston Digital Futures Institute", "Data analytics sector"]
    },
    "andrew-mcmullan": {
        "cs_topics": ["Software Engineering", "Distributed Systems & Cloud Computing"],
        "industry_links": ["Software industry", "Cloud computing sector"]
    },
    # Applied Mathematics & Data Science additions
    "amit-chattopadhyay": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Data Science & Analytics"],
        "industry_links": ["Healthcare AI sector", "Aston India Centre for Applied Research", "Data science consultancy"]
    },
    "sotos-generalis": {
        "cs_topics": ["Data Science & Analytics"],
        "industry_links": ["Engineering simulation industry", "Academic research networks"]
    },
    "paul-griffiths": {
        "cs_topics": ["Data Science & Analytics"],
        "industry_links": ["Engineering consultancy", "Computational modelling sector"]
    },
    "thomas-harvey-ball": {
        "cs_topics": ["Data Science & Analytics", "Software Engineering"],
        "industry_links": ["Higher education sector", "Data science education"]
    },
    "jason-laurie": {
        "cs_topics": ["Data Science & Analytics"],
        "industry_links": ["Academic research networks", "Computational science sector"]
    },
    "juan-neirotti": {
        "cs_topics": ["Artificial Intelligence & Machine Learning", "Data Science & Analytics"],
        "industry_links": ["Financial sector", "AI research labs", "Academic research networks"]
    },
    "dmitry-nerukh": {
        "cs_topics": ["Data Science & Analytics"],
        "industry_links": ["Pharmaceutical industry", "Computational biology sector", "NHS"]
    },
    "philip-trevelyan": {
        "cs_topics": ["Data Science & Analytics"],
        "industry_links": ["Engineering sector", "Computational modelling industry"]
    },
    "dongdong-xu": {
        "cs_topics": ["Data Science & Analytics"],
        "industry_links": ["Academic research networks", "Engineering simulation sector"]
    },
    "igor-yurkevich": {
        "cs_topics": ["Data Science & Analytics"],
        "industry_links": ["Semiconductor industry", "Academic research networks"]
    },
    # Electronics & Computer Engineering additions
    "keith-blow": {
        "cs_topics": ["Computer Networks & Communications"],
        "industry_links": ["BT Research", "Optical networking industry", "Telecoms operators"]
    },
    "tony-clark": {
        "cs_topics": ["Software Engineering", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["Smart manufacturing sector", "Higher education institutions", "Engineering bodies"]
    },
    "andrew-cross": {
        "cs_topics": ["Computer Networks & Communications", "Distributed Systems & Cloud Computing"],
        "industry_links": ["Telecoms industry", "Semiconductor companies", "Electronics sector"]
    },
    "nick-doran": {
        "cs_topics": ["Computer Networks & Communications"],
        "industry_links": ["BT Research", "Optical networking industry", "Fujitsu", "Nokia Bell Labs"]
    },
    "v-v-dvoyrin": {
        "cs_topics": ["Computer Networks & Communications"],
        "industry_links": ["Optical communications industry", "Photonics sector"]
    },
    "andrew-ellis": {
        "cs_topics": ["Computer Networks & Communications"],
        "industry_links": ["BT Research", "Oclaro", "Optical networking industry", "Telecoms operators"]
    },
    "wladek-forysiak": {
        "cs_topics": ["Computer Networks & Communications"],
        "industry_links": ["BT Research", "Optical networking industry", "Fujitsu", "Telecoms operators"]
    },
    "vladimir-gordienko": {
        "cs_topics": ["Computer Networks & Communications"],
        "industry_links": ["Optical communications industry", "Telecoms sector"]
    },
    "alison-hodge": {
        "cs_topics": ["Software Engineering", "Human-Computer Interaction"],
        "industry_links": ["Higher education sector", "Engineering education bodies"]
    },
    "lee-jenkins": {
        "cs_topics": ["Software Engineering"],
        "industry_links": ["Higher education sector", "Engineering education bodies"]
    },
    "hani-kbashi": {
        "cs_topics": ["Computer Networks & Communications"],
        "industry_links": ["Optical fibre sensor industry", "Healthcare monitoring sector"]
    },
    "petro-lutsyk": {
        "cs_topics": ["Computer Networks & Communications"],
        "industry_links": ["Photonics industry", "Carbon nanotube technology sector"]
    },
    "richard-martin": {
        "cs_topics": ["Computer Networks & Communications", "Data Science & Analytics"],
        "industry_links": ["Optical sensing industry", "NHS", "Medical devices sector"]
    },
    "geoffrey-stewart-morrison": {
        "cs_topics": ["Natural Language Processing"],
        "industry_links": ["INTERPOL", "UK courts", "Forensic science services", "Law enforcement agencies"]
    },
    "ian-phillips": {
        "cs_topics": ["Computer Networks & Communications"],
        "industry_links": ["Electronics industry", "Higher education sector"]
    },
    "hilary-price": {
        "cs_topics": ["Software Engineering"],
        "industry_links": ["Higher education sector", "Engineering education bodies"]
    },
    "yaroslav-prylepskiy": {
        "cs_topics": ["Computer Networks & Communications", "Data Science & Analytics"],
        "industry_links": ["Optical communications industry", "Telecoms operators"]
    },
    "alex-rozhin": {
        "cs_topics": ["Computer Networks & Communications"],
        "industry_links": ["Photonics industry", "Optical communications sector"]
    },
    "xuewen-shu": {
        "cs_topics": ["Computer Networks & Communications"],
        "industry_links": ["Optical fibre sensor industry", "Telecoms sector"]
    },
    "thomas-thatapudi": {
        "cs_topics": ["Software Engineering"],
        "industry_links": ["Higher education sector", "Electronics industry"]
    },
    "sergei-turitsyn": {
        "cs_topics": ["Computer Networks & Communications"],
        "industry_links": ["BT Research", "Huawei", "Nokia Bell Labs", "Optical networking industry"]
    },
    "david-webb": {
        "cs_topics": ["Computer Networks & Communications"],
        "industry_links": ["Optical fibre sensor industry", "Telecoms sector", "NHS"]
    },
    "zhengjia-xu": {
        "cs_topics": ["Robotics & Autonomous Systems", "Artificial Intelligence & Machine Learning"],
        "industry_links": ["Aston CyberHub", "Robotics industry", "Automotive sector"]
    },
}

# ---------------------------------------------------------------------------
# Load researchers.json and add curated fields
# ---------------------------------------------------------------------------
with open(os.path.join(DATA_DIR, "researchers.json"), encoding="utf-8") as f:
    researchers = json.load(f)

matched = 0
unmatched = []

for r in researchers:
    slug = r["slug"]
    if slug in CURATED:
        r["cs_topics"] = CURATED[slug]["cs_topics"]
        r["industry_links"] = CURATED[slug]["industry_links"]
        matched += 1
    else:
        r["cs_topics"] = []
        r["industry_links"] = []
        unmatched.append(slug)

# ---------------------------------------------------------------------------
# Build a clean topics index: topic → list of researchers
# ---------------------------------------------------------------------------
topics_index = {t: [] for t in TOPICS}

for r in researchers:
    for topic in r.get("cs_topics", []):
        if topic in topics_index:
            topics_index[topic].append({
                "slug": r["slug"],
                "name": r["name"],
                "department": r["department"],
                "role": r.get("role", "")
            })

# Save updated researchers.json
with open(os.path.join(DATA_DIR, "researchers.json"), "w", encoding="utf-8") as f:
    json.dump(researchers, f, indent=2, ensure_ascii=False)

# Save topics_curated.json — used by the topics page
topics_curated = [
    {
        "topic": t,
        "count": len(topics_index[t]),
        "researchers": topics_index[t]
    }
    for t in TOPICS if len(topics_index[t]) > 0
]
topics_curated.sort(key=lambda x: x["count"], reverse=True)

with open(os.path.join(DATA_DIR, "topics_curated.json"), "w", encoding="utf-8") as f:
    json.dump(topics_curated, f, indent=2, ensure_ascii=False)

print(f"Curated {matched} researchers. Unmatched: {len(unmatched)}")
if unmatched:
    print("  Missing:", unmatched)
print(f"Saved researchers.json with cs_topics and industry_links")
print(f"Saved topics_curated.json ({len(topics_curated)} topics)")
print()
for t in topics_curated:
    print(f"  {t['topic']}: {t['count']} researchers")
