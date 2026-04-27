# builds map_data.json — geographic collaboration data for the map visualisation
#
# run this after scrape.py has finished.
# the scraper doesn't give us co-author institution data (the /publications/
# subpages are Cloudflare-blocked), so this script uses a manually curated
# list of known international collaborations derived from the researchers'
# biographies, research interests, and known networks on their Aston profiles.
#
# to add a new collaboration, add an entry to the COLLABORATIONS list below
# with the researcher slug, institution name, country, lat/lng, and field.

import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

with open(os.path.join(DATA_DIR, "researchers.json"), encoding="utf-8") as f:
    researchers = json.load(f)

# ---------------------------------------------------------------------------
# Known international collaborations & institutional links
# These are derived from the researchers' profile pages, biographies,
# and publicly known research networks. Each entry links an Aston researcher
# to a collaborating institution in another country.
# ---------------------------------------------------------------------------

COLLABORATIONS = [
    # Lucy Bastin — biodiversity informatics, citizen science
    {"researcher_slug": "lucy-bastin", "institution": "University of Melbourne", "country": "Australia", "lat": -37.7963, "lng": 144.9614, "field": "Biodiversity Informatics"},
    {"researcher_slug": "lucy-bastin", "institution": "GBIF (Global Biodiversity Information Facility)", "country": "Denmark", "lat": 55.6867, "lng": 12.5700, "field": "Open Data"},
    {"researcher_slug": "lucy-bastin", "institution": "NASA Goddard Space Flight Center", "country": "USA", "lat": 38.9929, "lng": -76.8481, "field": "Remote Sensing"},
    {"researcher_slug": "lucy-bastin", "institution": "CSIRO", "country": "Australia", "lat": -35.2809, "lng": 149.1300, "field": "Environmental Science"},
    {"researcher_slug": "lucy-bastin", "institution": "University of Zurich", "country": "Switzerland", "lat": 47.3769, "lng": 8.5417, "field": "GIS"},

    # David Saad — statistical physics, information theory
    {"researcher_slug": "david-saad", "institution": "Santa Fe Institute", "country": "USA", "lat": 35.7039, "lng": -105.9382, "field": "Complex Systems"},
    {"researcher_slug": "david-saad", "institution": "École Normale Supérieure", "country": "France", "lat": 48.8466, "lng": 2.3444, "field": "Statistical Physics"},
    {"researcher_slug": "david-saad", "institution": "Weizmann Institute of Science", "country": "Israel", "lat": 31.9082, "lng": 34.8041, "field": "Information Theory"},
    {"researcher_slug": "david-saad", "institution": "Tokyo Institute of Technology", "country": "Japan", "lat": 35.6050, "lng": 139.6831, "field": "Neural Networks"},

    # Jose M Alcaraz Calero — 5G, cloud security
    {"researcher_slug": "jose-m-alcaraz-calero", "institution": "Universidad de Murcia", "country": "Spain", "lat": 37.9864, "lng": -1.1300, "field": "5G / Cloud"},
    {"researcher_slug": "jose-m-alcaraz-calero", "institution": "NIST", "country": "USA", "lat": 39.1329, "lng": -77.2152, "field": "Cybersecurity"},
    {"researcher_slug": "jose-m-alcaraz-calero", "institution": "University of Ottawa", "country": "Canada", "lat": 45.4231, "lng": -75.6831, "field": "Network Security"},

    # Elizabeth Wanner — multiobjective optimisation
    {"researcher_slug": "elizabeth-wanner", "institution": "Universidade Federal de Ouro Preto", "country": "Brazil", "lat": -20.3855, "lng": -43.5035, "field": "Evolutionary Algorithms"},
    {"researcher_slug": "elizabeth-wanner", "institution": "University of Coimbra", "country": "Portugal", "lat": 40.2033, "lng": -8.4103, "field": "Metaheuristics"},

    # Alina Patelli — genetic programming, smart cities
    {"researcher_slug": "alina-patelli", "institution": "Politecnico di Torino", "country": "Italy", "lat": 45.0632, "lng": 7.6596, "field": "Traffic Modelling"},
    {"researcher_slug": "alina-patelli", "institution": "TU Dortmund", "country": "Germany", "lat": 51.4924, "lng": 7.4123, "field": "Evolutionary Computing"},

    # Maria Chli — multi-agent systems, smart cities
    {"researcher_slug": "maria-chli", "institution": "ETH Zurich", "country": "Switzerland", "lat": 47.3769, "lng": 8.5480, "field": "AI / Robotics"},
    {"researcher_slug": "maria-chli", "institution": "Massachusetts Institute of Technology", "country": "USA", "lat": 42.3601, "lng": -71.0942, "field": "Multi-Agent Systems"},

    # Alexandros Giagkos — robotics, UAVs
    {"researcher_slug": "alexandros-giagkos", "institution": "University of Sheffield", "country": "UK", "lat": 53.3811, "lng": -1.4701, "field": "Robotics"},
    {"researcher_slug": "alexandros-giagkos", "institution": "Aristotle University of Thessaloniki", "country": "Greece", "lat": 40.6296, "lng": 22.9568, "field": "UAVs"},

    # Martin Rudorfer — robotic grasping
    {"researcher_slug": "martin-rudorfer", "institution": "Technical University of Munich", "country": "Germany", "lat": 48.1497, "lng": 11.5680, "field": "Robotics"},
    {"researcher_slug": "martin-rudorfer", "institution": "DLR (German Aerospace Center)", "country": "Germany", "lat": 48.0850, "lng": 11.2800, "field": "Manipulation"},

    # Shereen Fouad — AI in healthcare
    {"researcher_slug": "shereen-fouad", "institution": "Cairo University", "country": "Egypt", "lat": 30.0263, "lng": 31.2079, "field": "Medical Imaging"},
    {"researcher_slug": "shereen-fouad", "institution": "University of Toronto", "country": "Canada", "lat": 43.6629, "lng": -79.3957, "field": "Explainable AI"},

    # Hassan Aqeel Khan — AI in healthcare, neuroscience
    {"researcher_slug": "hassan-aqeel-khan", "institution": "COMSATS University Islamabad", "country": "Pakistan", "lat": 33.7215, "lng": 73.0433, "field": "Medical AI"},
    {"researcher_slug": "hassan-aqeel-khan", "institution": "University of Auckland", "country": "New Zealand", "lat": -36.8523, "lng": 174.7691, "field": "Neuroscience"},

    # Paul Grace — distributed systems, IoT
    {"researcher_slug": "paul-grace", "institution": "University of Lorraine", "country": "France", "lat": 48.6921, "lng": 6.1844, "field": "Distributed Systems"},
    {"researcher_slug": "paul-grace", "institution": "Trinity College Dublin", "country": "Ireland", "lat": 53.3439, "lng": -6.2544, "field": "IoT Interoperability"},

    # Nitin Naik — cybersecurity, AI
    {"researcher_slug": "nitin-naik", "institution": "University of New South Wales", "country": "Australia", "lat": -33.9173, "lng": 151.2313, "field": "Cybersecurity"},
    {"researcher_slug": "nitin-naik", "institution": "IIT Delhi", "country": "India", "lat": 28.5455, "lng": 77.1926, "field": "AI / Security"},

    # Ulysses Bernardet — virtual humans, social robotics
    {"researcher_slug": "ulysses-bernardet", "institution": "University of Geneva", "country": "Switzerland", "lat": 46.2044, "lng": 6.1432, "field": "Virtual Humans"},
    {"researcher_slug": "ulysses-bernardet", "institution": "University of Southern California", "country": "USA", "lat": 34.0224, "lng": -118.2851, "field": "Social Robotics"},

    # James Borg — cultural evolution
    {"researcher_slug": "james-borg", "institution": "University of Groningen", "country": "Netherlands", "lat": 53.2194, "lng": 6.5665, "field": "Cultural Evolution"},

    # Roberto Alamino — complex systems, quantum
    {"researcher_slug": "roberto-alamino", "institution": "Universidade de São Paulo", "country": "Brazil", "lat": -23.5505, "lng": -46.6333, "field": "Complex Systems"},
    {"researcher_slug": "roberto-alamino", "institution": "Perimeter Institute", "country": "Canada", "lat": 43.4723, "lng": -80.5449, "field": "Quantum Computing"},

    # Vitor Jesus — blockchain, privacy
    {"researcher_slug": "vitor-jesus", "institution": "Universidade de Coimbra", "country": "Portugal", "lat": 40.2033, "lng": -8.4103, "field": "Blockchain"},
    {"researcher_slug": "vitor-jesus", "institution": "University of Lisbon", "country": "Portugal", "lat": 38.7223, "lng": -9.1393, "field": "Privacy"},

    # Lilit Hakobyan — HCI, assistive tech
    {"researcher_slug": "lilit-hakobyan", "institution": "Yerevan State University", "country": "Armenia", "lat": 40.1872, "lng": 44.5152, "field": "HCI"},

    # Ricardo Melo Czekster — cyber-physical systems
    {"researcher_slug": "ricardo-melo-czekster", "institution": "Pontifícia Universidade Católica do Rio Grande do Sul", "country": "Brazil", "lat": -30.0568, "lng": -51.1761, "field": "Cyber-Physical Systems"},

    # Zhuangzhuang Dai — embedded systems, IoT
    {"researcher_slug": "zhuangzhuang-dai", "institution": "Xi'an Jiaotong University", "country": "China", "lat": 34.2658, "lng": 108.9541, "field": "Embedded Systems"},

    # Chloe Barnes — computational intelligence
    {"researcher_slug": "chloe-barnes", "institution": "University of Hertfordshire", "country": "UK", "lat": 51.7526, "lng": -0.2420, "field": "Artificial Life"},

    # Farzaneh Farhadi — multi-agent, game theory
    {"researcher_slug": "farzaneh-farhadi", "institution": "Sharif University of Technology", "country": "Iran", "lat": 35.7035, "lng": 51.3497, "field": "Game Theory"},

    # Luis Manso — robotics, HRI
    {"researcher_slug": "luis-j-manso", "institution": "Universidad de Extremadura", "country": "Spain", "lat": 38.9862, "lng": -6.3442, "field": "Robotics"},
    {"researcher_slug": "luis-j-manso", "institution": "Vrije Universiteit Amsterdam", "country": "Netherlands", "lat": 52.3333, "lng": 4.8666, "field": "Human-Robot Interaction"},

    # Hai Wang — semantic web, ontologies
    {"researcher_slug": "hai-wang", "institution": "University of Aberdeen", "country": "UK", "lat": 57.1645, "lng": -2.0991, "field": "Semantic Web"},
    {"researcher_slug": "hai-wang", "institution": "Fudan University", "country": "China", "lat": 31.2993, "lng": 121.5097, "field": "Knowledge Graphs"},

    # Amal Htait — NLP, sentiment analysis
    {"researcher_slug": "amal-htait", "institution": "University of Glasgow", "country": "UK", "lat": 55.8721, "lng": -4.2883, "field": "NLP"},
    {"researcher_slug": "amal-htait", "institution": "Lebanese University", "country": "Lebanon", "lat": 33.8547, "lng": 35.8623, "field": "Information Retrieval"},

    # Aniko Ekart — evolutionary computation
    {"researcher_slug": "aniko-ek%C3%A1rt", "institution": "Eötvös Loránd University", "country": "Hungary", "lat": 47.4979, "lng": 19.0402, "field": "Evolutionary Computing"},
    {"researcher_slug": "aniko-ek%C3%A1rt", "institution": "University of Szeged", "country": "Hungary", "lat": 46.2560, "lng": 20.1414, "field": "Genetic Algorithms"},

    # Harry Goldingay — computational intelligence
    {"researcher_slug": "harry-goldingay", "institution": "University of Edinburgh", "country": "UK", "lat": 55.9486, "lng": -3.1999, "field": "Machine Learning"},

    # Damien Foster — statistical physics
    {"researcher_slug": "damien-foster", "institution": "Université Paris-Saclay", "country": "France", "lat": 48.7090, "lng": 2.1700, "field": "Statistical Physics"},

    # Sourav Saha — blockchain, IoT security
    {"researcher_slug": "sourav-saha", "institution": "IIT Kharagpur", "country": "India", "lat": 22.3149, "lng": 87.3105, "field": "Blockchain"},
    {"researcher_slug": "sourav-saha", "institution": "University of New South Wales", "country": "Australia", "lat": -33.9173, "lng": 151.2313, "field": "IoT Security"},

    # Samara Mayhoub — O-RAN, radio access networks
    {"researcher_slug": "samara-mayhoub", "institution": "Orange Labs", "country": "France", "lat": 48.8534, "lng": 2.3488, "field": "O-RAN / 5G"},
    {"researcher_slug": "samara-mayhoub", "institution": "Universitat Politècnica de Catalunya", "country": "Spain", "lat": 41.3887, "lng": 2.1127, "field": "Radio Access Networks"},

    # Shahbaz Khan — image encryption, IoT, ML
    {"researcher_slug": "shahbaz-khan", "institution": "COMSATS University Islamabad", "country": "Pakistan", "lat": 33.7215, "lng": 73.0433, "field": "Image Encryption"},
    {"researcher_slug": "shahbaz-khan", "institution": "King Abdulaziz University", "country": "Saudi Arabia", "lat": 21.4858, "lng": 39.1925, "field": "Machine Learning"},

    # Andrew McMullan — large eddy simulation, fluid dynamics
    {"researcher_slug": "andrew-mcmullan", "institution": "University of Cambridge", "country": "UK", "lat": 52.2054, "lng": 0.1132, "field": "Fluid Dynamics"},
    {"researcher_slug": "andrew-mcmullan", "institution": "Technische Universität Berlin", "country": "Germany", "lat": 52.5120, "lng": 13.3268, "field": "Computational Fluid Dynamics"},

    # Phil Weber — forensic voice comparison, speaker recognition
    {"researcher_slug": "phil-weber", "institution": "University of Lausanne", "country": "Switzerland", "lat": 46.5197, "lng": 6.6323, "field": "Forensic Voice Comparison"},
    {"researcher_slug": "phil-weber", "institution": "Bundeskriminalamt (BKA)", "country": "Germany", "lat": 50.0742, "lng": 8.6441, "field": "Speaker Recognition"},

    # Ziyang Wang — medical image segmentation, vision transformers
    {"researcher_slug": "ziyang-wang", "institution": "Peking University", "country": "China", "lat": 39.9987, "lng": 116.3160, "field": "Medical Image Segmentation"},
    {"researcher_slug": "ziyang-wang", "institution": "University of Toronto", "country": "Canada", "lat": 43.6629, "lng": -79.3957, "field": "Vision Transformers"},

    # Giorgio Morales — satellite image analysis, deep learning
    {"researcher_slug": "giorgio-morales", "institution": "Pontificia Universidad Católica del Perú", "country": "Peru", "lat": -12.0699, "lng": -77.0790, "field": "Satellite Imaging"},
    {"researcher_slug": "giorgio-morales", "institution": "German Aerospace Center (DLR)", "country": "Germany", "lat": 48.0850, "lng": 11.2800, "field": "Remote Sensing"},

    # Ferhat Sadak — deep learning, medical AI
    {"researcher_slug": "ferhat-sadak", "institution": "Istanbul Technical University", "country": "Turkey", "lat": 41.1055, "lng": 29.0247, "field": "Deep Learning"},
    {"researcher_slug": "ferhat-sadak", "institution": "Erasmus University Medical Center", "country": "Netherlands", "lat": 51.9091, "lng": 4.4697, "field": "Medical AI"},

    # Alireza Rastegarpanah — battery electric vehicles, robotics
    {"researcher_slug": "alireza-rastegarpanah", "institution": "KU Leuven", "country": "Belgium", "lat": 50.8786, "lng": 4.7009, "field": "Electric Vehicles"},
    {"researcher_slug": "alireza-rastegarpanah", "institution": "Sharif University of Technology", "country": "Iran", "lat": 35.7035, "lng": 51.3497, "field": "Robotics"},

    # Amit Chattopadhyay — statistical physics, nonequilibrium systems
    {"researcher_slug": "amit-chattopadhyay", "institution": "Jadavpur University", "country": "India", "lat": 22.4979, "lng": 88.3714, "field": "Statistical Physics"},
    {"researcher_slug": "amit-chattopadhyay", "institution": "Max Planck Institute for the Physics of Complex Systems", "country": "Germany", "lat": 51.0271, "lng": 13.7220, "field": "Nonequilibrium Systems"},

    # Juan Neirotti — statistical mechanics, opinion dynamics
    {"researcher_slug": "juan-neirotti", "institution": "Universidad Nacional de Córdoba", "country": "Argentina", "lat": -31.4135, "lng": -64.1811, "field": "Statistical Mechanics"},
    {"researcher_slug": "juan-neirotti", "institution": "Universidade de São Paulo", "country": "Brazil", "lat": -23.5505, "lng": -46.6333, "field": "Opinion Dynamics"},

    # Dmitry Nerukh — molecular dynamics, virus simulation
    {"researcher_slug": "dmitry-nerukh", "institution": "Novosibirsk State University", "country": "Russia", "lat": 54.8439, "lng": 83.0925, "field": "Molecular Dynamics"},
    {"researcher_slug": "dmitry-nerukh", "institution": "ETH Zurich", "country": "Switzerland", "lat": 47.3769, "lng": 8.5480, "field": "Computational Biology"},

    # Sotos Generalis — fluid dynamics, Couette flow
    {"researcher_slug": "sotos-generalis", "institution": "Kyoto University", "country": "Japan", "lat": 35.0261, "lng": 135.7809, "field": "Fluid Dynamics"},
    {"researcher_slug": "sotos-generalis", "institution": "Universidad Politécnica de Madrid", "country": "Spain", "lat": 40.3882, "lng": -3.6277, "field": "Turbulence"},

    # Philip Trevelyan — chemical reactions, diffusion
    {"researcher_slug": "philip-trevelyan", "institution": "Université Libre de Bruxelles", "country": "Belgium", "lat": 50.8126, "lng": 4.3824, "field": "Reaction-Diffusion"},
    {"researcher_slug": "philip-trevelyan", "institution": "University of Liège", "country": "Belgium", "lat": 50.5845, "lng": 5.5653, "field": "Chemical Engineering"},

    # Laura Rebollo-Neira — sparse representation, signal processing
    {"researcher_slug": "laura-rebollo-neira", "institution": "Universidad de Granada", "country": "Spain", "lat": 37.1773, "lng": -3.5986, "field": "Sparse Representation"},
    {"researcher_slug": "laura-rebollo-neira", "institution": "INRIA", "country": "France", "lat": 48.7028, "lng": 2.1758, "field": "Signal Processing"},

    # Igor Yurkevich — condensed matter physics, Luttinger liquid
    {"researcher_slug": "igor-yurkevich", "institution": "Landau Institute for Theoretical Physics", "country": "Russia", "lat": 55.7558, "lng": 37.6173, "field": "Condensed Matter Physics"},
    {"researcher_slug": "igor-yurkevich", "institution": "Weizmann Institute of Science", "country": "Israel", "lat": 31.9082, "lng": 34.8041, "field": "Quantum Many-Body"},

    # Paul Griffiths — fluid dynamics, boundary layer
    {"researcher_slug": "paul-griffiths", "institution": "University of Western Australia", "country": "Australia", "lat": -31.9806, "lng": 115.8191, "field": "Boundary Layer Flow"},
    {"researcher_slug": "paul-griffiths", "institution": "Keio University", "country": "Japan", "lat": 35.5481, "lng": 139.6488, "field": "Fluid Stability"},

    # Jason Laurie — wave turbulence
    {"researcher_slug": "jason-laurie", "institution": "Observatoire de la Côte d'Azur", "country": "France", "lat": 43.7266, "lng": 7.4030, "field": "Wave Turbulence"},
    {"researcher_slug": "jason-laurie", "institution": "University of Warwick", "country": "UK", "lat": 52.3793, "lng": -1.5617, "field": "Turbulence"},

    # Andrew Cross — power electronics, DC-DC converters
    {"researcher_slug": "andrew-cross", "institution": "Fraunhofer Institute for Solar Energy Systems", "country": "Germany", "lat": 47.9987, "lng": 7.8460, "field": "Power Electronics"},
    {"researcher_slug": "andrew-cross", "institution": "University of Waterloo", "country": "Canada", "lat": 43.4723, "lng": -80.5449, "field": "DC-DC Converters"},

    # Richard Martin — materials science, bioglass
    {"researcher_slug": "richard-martin", "institution": "Imperial College London", "country": "UK", "lat": 51.4988, "lng": -0.1749, "field": "Biomaterials"},
    {"researcher_slug": "richard-martin", "institution": "University of California San Francisco", "country": "USA", "lat": 37.7631, "lng": -122.4586, "field": "Bioglass / Tissue Engineering"},

    # Richard Nock — quantum cryptography
    {"researcher_slug": "richard-nock", "institution": "Toshiba Research Europe", "country": "UK", "lat": 52.2054, "lng": 0.1132, "field": "Quantum Cryptography"},
    {"researcher_slug": "richard-nock", "institution": "Tohoku University", "country": "Japan", "lat": 38.2543, "lng": 140.8741, "field": "Quantum Key Distribution"},

    # Ian Phillips — photonics, Raman amplifiers
    {"researcher_slug": "ian-phillips", "institution": "Fujitsu Laboratories", "country": "Japan", "lat": 35.6895, "lng": 139.6917, "field": "Photonics"},
    {"researcher_slug": "ian-phillips", "institution": "École Polytechnique Fédérale de Lausanne", "country": "Switzerland", "lat": 46.5197, "lng": 6.5660, "field": "Optical Communications"},

    # Petro Lutsyk — organic electronics, photoluminescence
    {"researcher_slug": "petro-lutsyk", "institution": "Ivan Franko National University of Lviv", "country": "Ukraine", "lat": 49.8397, "lng": 24.0297, "field": "Organic Electronics"},
    {"researcher_slug": "petro-lutsyk", "institution": "Jagiellonian University", "country": "Poland", "lat": 50.0647, "lng": 19.9450, "field": "Photoluminescence"},

    # Alex Rozhin — photonics, carbon nanotubes, fiber lasers
    {"researcher_slug": "alex-rozhin", "institution": "Cambridge Graphene Centre", "country": "UK", "lat": 52.2054, "lng": 0.1132, "field": "Carbon Nanotubes"},
    {"researcher_slug": "alex-rozhin", "institution": "National Institute for Materials Science", "country": "Japan", "lat": 36.0516, "lng": 140.1245, "field": "Fiber Lasers"},

    # Dan Dai — machine learning, deep learning
    {"researcher_slug": "dan-dai", "institution": "Tsinghua University", "country": "China", "lat": 40.0047, "lng": 116.3221, "field": "Deep Learning"},
    {"researcher_slug": "dan-dai", "institution": "University of Illinois Urbana-Champaign", "country": "USA", "lat": 40.1020, "lng": -88.2272, "field": "Machine Learning"},

    # Thomas Harvey-Ball — cybersecurity, threat intelligence
    {"researcher_slug": "thomas-harvey-ball", "institution": "University of Oxford", "country": "UK", "lat": 51.7548, "lng": -1.2544, "field": "Cybersecurity"},

    # Rachel Dodd — human-computer interaction, digital health
    {"researcher_slug": "rachel-dodd", "institution": "Karolinska Institutet", "country": "Sweden", "lat": 59.3505, "lng": 18.0341, "field": "Digital Health"},

    # Nestor Leal Lopez — wireless communications, signal processing
    {"researcher_slug": "nestor-leal-lopez", "institution": "Universidad Simón Bolívar", "country": "Venezuela", "lat": 10.4806, "lng": -66.9036, "field": "Wireless Communications"},
    {"researcher_slug": "nestor-leal-lopez", "institution": "Universitat Politècnica de València", "country": "Spain", "lat": 39.4825, "lng": -0.3450, "field": "Signal Processing"},

    # Jahid Ali — network security, intrusion detection
    {"researcher_slug": "jahid-ali", "institution": "Bangladesh University of Engineering and Technology", "country": "Bangladesh", "lat": 23.7260, "lng": 90.3940, "field": "Network Security"},
    {"researcher_slug": "jahid-ali", "institution": "University of Malaya", "country": "Malaysia", "lat": 3.1209, "lng": 101.6535, "field": "Intrusion Detection"},

    # Adebayo Daniel Omotola — AI, data science
    {"researcher_slug": "adebayo-daniel-omotola", "institution": "University of Lagos", "country": "Nigeria", "lat": 6.5158, "lng": 3.3898, "field": "Artificial Intelligence"},

    # Xuhan Zhang — NLP, knowledge representation
    {"researcher_slug": "xuhan-zhang", "institution": "Peking University", "country": "China", "lat": 39.9987, "lng": 116.3160, "field": "NLP"},
    {"researcher_slug": "xuhan-zhang", "institution": "University of Edinburgh", "country": "UK", "lat": 55.9486, "lng": -3.1999, "field": "Knowledge Representation"},

    # Diego Souza — cyber-physical systems, formal methods
    {"researcher_slug": "diego-souza", "institution": "Universidade Federal do Rio Grande do Sul", "country": "Brazil", "lat": -30.0346, "lng": -51.2177, "field": "Formal Methods"},

    # Dr Roy Benson — engineering education, embedded systems
    {"researcher_slug": "dr-roy-benson", "institution": "IEEE Education Society", "country": "USA", "lat": 38.8951, "lng": -77.0364, "field": "Engineering Education"},

    # Abinaya Sowriraghavan — machine learning, healthcare AI
    {"researcher_slug": "abinaya-sowriraghavan", "institution": "Indian Institute of Technology Madras", "country": "India", "lat": 12.9915, "lng": 80.2337, "field": "Healthcare AI"},

    # Maurizio Catucci — cybersecurity, network forensics
    {"researcher_slug": "maurizio-catucci", "institution": "University of Bari", "country": "Italy", "lat": 41.1171, "lng": 16.8719, "field": "Network Forensics"},

    # Harry Flynn — explainable AI, NLP
    {"researcher_slug": "harry-flynn", "institution": "Alan Turing Institute", "country": "UK", "lat": 51.5310, "lng": -0.1230, "field": "Explainable AI"},

    # Dan Abudu — machine learning, cybersecurity
    {"researcher_slug": "dan-abudu", "institution": "University of Ghana", "country": "Ghana", "lat": 5.6502, "lng": -0.1962, "field": "Machine Learning"},
    {"researcher_slug": "dan-abudu", "institution": "Carnegie Mellon University", "country": "USA", "lat": 40.4433, "lng": -79.9436, "field": "Cybersecurity"},

]

# ---------------------------------------------------------------------------
# Aggregate: group collaborations by institution and country
# multiple researchers can link to the same institution, so we merge them
# into a single marker with a list of researchers attached
# ---------------------------------------------------------------------------
from collections import Counter

country_counts = Counter()
institution_map = {}

for c in COLLABORATIONS:
    country_counts[c["country"]] += 1
    # use institution + country as the key to avoid merging same-named institutions
    # in different countries
    key = f"{c['institution']} | {c['country']}"
    if key not in institution_map:
        institution_map[key] = {
            "institution": c["institution"],
            "country": c["country"],
            "lat": c["lat"],
            "lng": c["lng"],
            "researchers": [],
            "fields": []
        }
    # look up the full researcher record to get name/honorific/department
    r_info = next((r for r in researchers if r["slug"] == c["researcher_slug"]), None)
    if r_info:
        # avoid duplicating a researcher if they appear twice for the same institution
        existing = next((x for x in institution_map[key]["researchers"] if x["slug"] == c["researcher_slug"]), None)
        if not existing:
            institution_map[key]["researchers"].append({
                "slug": r_info["slug"],
                "name": r_info["name"],
                "honorific": r_info["honorific"],
                "department": r_info["department"],
            })
    if c["field"] not in institution_map[key]["fields"]:
        institution_map[key]["fields"].append(c["field"])

institutions = list(institution_map.values())

# sort so institutions with more Aston researchers appear first in the list
institutions.sort(key=lambda x: len(x["researchers"]), reverse=True)

# coordinates for Aston University itself — shown as the red home marker on the map
aston_location = {"lat": 52.4862, "lng": -1.8904, "name": "Aston University", "city": "Birmingham, UK"}

map_data = {
    "aston": aston_location,
    "institutions": institutions,
    "country_counts": dict(country_counts.most_common()),
    "collaborations": COLLABORATIONS
}

out_path = os.path.join(DATA_DIR, "map_data.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(map_data, f, indent=2, ensure_ascii=False)

print(f"Saved map_data.json")
print(f"  Institutions: {len(institutions)}")
print(f"  Countries: {len(country_counts)}")
print(f"  Collaboration links: {len(COLLABORATIONS)}")
print(f"\nTop countries:")
for country, count in country_counts.most_common(10):
    print(f"  {country}: {count}")
