# scraper for Aston research portal - pulls CS department researcher profiles
# needs: pip install requests beautifulsoup4
#
# run this first before build_network.py or build_map_data.py
# it saves researchers.json into the data/ folder
#
# note: the portal only shows 5 publications per profile page. the full list
# is on a /publications/ subpage but that's blocked by Cloudflare bot protection
# so we can only get the preview. citation counts come from div.metric.scopus-citations
# elements inside each publication item.

import requests
from bs4 import BeautifulSoup
import json
import time
import re
import os
from urllib.parse import urljoin

# base URL for all researcher profile pages on the Aston research portal
BASE_URL = "https://research.aston.ac.uk/en/persons/"

# output goes into the data/ folder, one level up from this script
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "data")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# pretend to be a real browser so the portal doesn't block the requests
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# Full list of CS department researchers with their Pure profile slugs.
# The slug is the last part of their profile URL on research.aston.ac.uk.
# Aniko Ekart's slug needs URL-encoding because of the accented character in her name.
RESEARCHERS = [
    # Software Engineering & Cybersecurity
    {"slug": "jose-m-alcaraz-calero",      "department": "Software Engineering & Cybersecurity"},
    {"slug": "emeka-abakasanga",           "department": "Software Engineering & Cybersecurity"},
    {"slug": "dan-abudu",                  "department": "Software Engineering & Cybersecurity"},
    {"slug": "john-blake",                 "department": "Software Engineering & Cybersecurity"},
    {"slug": "ricardo-melo-czekster",      "department": "Software Engineering & Cybersecurity"},
    {"slug": "kaniz-fatema",               "department": "Software Engineering & Cybersecurity"},
    {"slug": "paul-grace",                 "department": "Software Engineering & Cybersecurity"},
    {"slug": "lilit-hakobyan",             "department": "Software Engineering & Cybersecurity"},
    {"slug": "robert-harrison",            "department": "Software Engineering & Cybersecurity"},
    {"slug": "md-shoyaib-hossain",         "department": "Software Engineering & Cybersecurity"},
    {"slug": "amal-htait",                 "department": "Software Engineering & Cybersecurity"},
    {"slug": "vitor-jesus",                "department": "Software Engineering & Cybersecurity"},
    {"slug": "stuart-kerrigan",            "department": "Software Engineering & Cybersecurity"},
    {"slug": "nitin-naik",                 "department": "Software Engineering & Cybersecurity"},
    {"slug": "kartik-padalkar",            "department": "Software Engineering & Cybersecurity"},
    {"slug": "poonam-patil",               "department": "Software Engineering & Cybersecurity"},
    {"slug": "fatemeh-raji",               "department": "Software Engineering & Cybersecurity"},
    {"slug": "hai-wang",                   "department": "Software Engineering & Cybersecurity"},
    {"slug": "thais-christina-webber-dos-santos", "department": "Software Engineering & Cybersecurity"},
    {"slug": "sylvia-wong",                "department": "Software Engineering & Cybersecurity"},
    {"slug": "hongxia-wang",               "department": "Software Engineering & Cybersecurity"},
    {"slug": "richard-lee",                "department": "Software Engineering & Cybersecurity"},
    {"slug": "sourav-saha",                "department": "Software Engineering & Cybersecurity"},
    {"slug": "dr-roy-benson",              "department": "Software Engineering & Cybersecurity"},
    {"slug": "abinaya-sowriraghavan",      "department": "Software Engineering & Cybersecurity"},
    {"slug": "diego-souza",                "department": "Software Engineering & Cybersecurity"},
    {"slug": "xuhan-zhang",                "department": "Software Engineering & Cybersecurity"},
    {"slug": "nestor-leal-lopez",          "department": "Software Engineering & Cybersecurity"},
    {"slug": "jahid-ali",                  "department": "Software Engineering & Cybersecurity"},
    {"slug": "adebayo-daniel-omotola",     "department": "Software Engineering & Cybersecurity"},
    {"slug": "samara-mayhoub",             "department": "Software Engineering & Cybersecurity"},
    {"slug": "andrew-mcmullan",            "department": "Software Engineering & Cybersecurity"},
    {"slug": "shahbaz-khan",               "department": "Software Engineering & Cybersecurity"},
    # Applied AI & Robotics
    {"slug": "martin-adams",               "department": "Applied AI & Robotics"},
    {"slug": "lucy-bastin",                "department": "Applied AI & Robotics"},
    {"slug": "roberto-alamino",            "department": "Applied AI & Robotics"},
    {"slug": "chloe-barnes",               "department": "Applied AI & Robotics"},
    {"slug": "ulysses-bernardet",          "department": "Applied AI & Robotics"},
    {"slug": "james-borg",                 "department": "Applied AI & Robotics"},
    {"slug": "damien-foster",              "department": "Applied AI & Robotics"},
    {"slug": "maria-chli",                 "department": "Applied AI & Robotics"},
    {"slug": "zhuangzhuang-dai",           "department": "Applied AI & Robotics"},
    {"slug": "farzaneh-farhadi",           "department": "Applied AI & Robotics"},
    {"slug": "shereen-fouad",              "department": "Applied AI & Robotics"},
    {"slug": "alexandros-giagkos",         "department": "Applied AI & Robotics"},
    {"slug": "harry-goldingay",            "department": "Applied AI & Robotics"},
    {"slug": "hassan-aqeel-khan",          "department": "Applied AI & Robotics"},
    {"slug": "aniko-ek%C3%A1rt",           "department": "Applied AI & Robotics"},
    {"slug": "alina-patelli",              "department": "Applied AI & Robotics"},
    {"slug": "martin-rudorfer",            "department": "Applied AI & Robotics"},
    {"slug": "elizabeth-wanner",           "department": "Applied AI & Robotics"},
    {"slug": "joe-yuen",                   "department": "Applied AI & Robotics"},
    {"slug": "luis-j-manso",               "department": "Applied AI & Robotics"},
    {"slug": "debaleena-roy",              "department": "Applied AI & Robotics"},
    {"slug": "phil-weber",                 "department": "Applied AI & Robotics"},
    {"slug": "ziyang-wang",                "department": "Applied AI & Robotics"},
    {"slug": "rachel-dodd",                "department": "Applied AI & Robotics"},
    {"slug": "giorgio-morales",            "department": "Applied AI & Robotics"},
    {"slug": "ferhat-sadak",               "department": "Applied AI & Robotics"},
    {"slug": "alireza-rastegarpanah",      "department": "Applied AI & Robotics"},
    # Applied Mathematics & Data Science
    {"slug": "amit-chattopadhyay",         "department": "Applied Mathematics & Data Science"},
    {"slug": "sotos-generalis",            "department": "Applied Mathematics & Data Science"},
    {"slug": "paul-griffiths",             "department": "Applied Mathematics & Data Science"},
    {"slug": "thomas-harvey-ball",         "department": "Applied Mathematics & Data Science"},
    {"slug": "jason-laurie",               "department": "Applied Mathematics & Data Science"},
    {"slug": "juan-neirotti",              "department": "Applied Mathematics & Data Science"},
    {"slug": "dmitry-nerukh",              "department": "Applied Mathematics & Data Science"},
    {"slug": "david-saad",                 "department": "Applied Mathematics & Data Science"},
    {"slug": "philip-trevelyan",           "department": "Applied Mathematics & Data Science"},
    {"slug": "dongdong-xu",                "department": "Applied Mathematics & Data Science"},
    {"slug": "igor-yurkevich",             "department": "Applied Mathematics & Data Science"},
    {"slug": "gareth-woods",               "department": "Applied Mathematics & Data Science"},
    {"slug": "harry-flynn",                "department": "Applied Mathematics & Data Science"},
    {"slug": "laura-rebollo-neira",        "department": "Applied Mathematics & Data Science"},
    # Electronics & Computer Engineering
    {"slug": "keith-blow",                 "department": "Electronics & Computer Engineering"},
    {"slug": "tony-clark",                 "department": "Electronics & Computer Engineering"},
    {"slug": "andrew-cross",               "department": "Electronics & Computer Engineering"},
    {"slug": "dan-dai",                    "department": "Electronics & Computer Engineering"},
    {"slug": "nick-doran",                 "department": "Electronics & Computer Engineering"},
    {"slug": "v-v-dvoyrin",                "department": "Electronics & Computer Engineering"},
    {"slug": "andrew-ellis",               "department": "Electronics & Computer Engineering"},
    {"slug": "wladek-forysiak",            "department": "Electronics & Computer Engineering"},
    {"slug": "vladimir-gordienko",         "department": "Electronics & Computer Engineering"},
    {"slug": "alison-hodge",               "department": "Electronics & Computer Engineering"},
    {"slug": "lee-jenkins",                "department": "Electronics & Computer Engineering"},
    {"slug": "hani-kbashi",                "department": "Electronics & Computer Engineering"},
    {"slug": "petro-lutsyk",               "department": "Electronics & Computer Engineering"},
    {"slug": "richard-martin",             "department": "Electronics & Computer Engineering"},
    {"slug": "geoffrey-stewart-morrison",  "department": "Electronics & Computer Engineering"},
    {"slug": "richard-nock",               "department": "Electronics & Computer Engineering"},
    {"slug": "ian-phillips",               "department": "Electronics & Computer Engineering"},
    {"slug": "hilary-price",               "department": "Electronics & Computer Engineering"},
    {"slug": "yaroslav-prylepskiy",        "department": "Electronics & Computer Engineering"},
    {"slug": "alex-rozhin",                "department": "Electronics & Computer Engineering"},
    {"slug": "xuewen-shu",                 "department": "Electronics & Computer Engineering"},
    {"slug": "thomas-thatapudi",           "department": "Electronics & Computer Engineering"},
    {"slug": "sergei-turitsyn",            "department": "Electronics & Computer Engineering"},
    {"slug": "maurizio-catucci",           "department": "Electronics & Computer Engineering"},
    {"slug": "david-webb",                 "department": "Electronics & Computer Engineering"},
    {"slug": "zhengjia-xu",                "department": "Electronics & Computer Engineering"},
]


def get_page(url, retries=3):
    # try up to 3 times in case of temporary network issues
    for attempt in range(retries):
        try:
            resp = requests.get(url, headers=HEADERS, timeout=15)
            if resp.status_code == 200:
                return resp.text
            elif resp.status_code == 404:
                # profile doesn't exist - no point retrying
                return None
            else:
                print(f"  HTTP {resp.status_code} for {url}")
                time.sleep(2)
        except requests.RequestException as e:
            print(f"  Request error: {e}")
            time.sleep(3)
    return None


def text(el):
    # helper to safely get text from a BeautifulSoup element (returns "" if None)
    return el.get_text(strip=True) if el else ""


def parse_profile(html, slug, department):
    soup = BeautifulSoup(html, "html.parser")

    # start with an empty researcher dict - fields get filled in below
    researcher = {
        "slug": slug,
        "department": department,
        "profile_url": "https://research.aston.ac.uk/en/persons/" + slug + "/",
        "name": "",
        "honorific": "",
        "role": "",
        "email": "",
        "photo_url": "",
        "orcid": "",
        "scopus_url": "",
        "biography": "",
        "research_interests": [],
        "fingerprint_keywords": [],
        "publications": [],
        "total_publications": 0,
        "total_citations": 0,
        "h_index": 0,
        "external_links": {}
    }

    # --- Name ---
    # the name lives in an h1 inside div.header.person-details
    name_el = soup.select_one("div.header.person-details > h1")
    if name_el:
        researcher["name"] = name_el.get_text(strip=True)

    # --- Honorific (Professor, Dr) ---
    # rendered separately from the name in a small paragraph element
    title_el = soup.select_one("div.rendering_persontitlerendererportal p")
    if title_el:
        researcher["honorific"] = title_el.get_text(strip=True)

    # --- Job title ---
    job_el = soup.select_one("span.job-title")
    if job_el:
        researcher["role"] = job_el.get_text(strip=True)

    # --- Photo ---
    # try a few selectors as the markup varies between profiles
    photo_el = soup.select_one("section.profile img.image, div.profile img.image, figure img.image")
    if not photo_el:
        photo_el = soup.select_one("img.image")
    if photo_el:
        src = photo_el.get("src", "")
        # skip if it's the generic "no portrait" placeholder image
        if src and "no-portrait" not in src:
            if src.startswith("/"):
                src = "https://research.aston.ac.uk" + src
            researcher["photo_url"] = src

    # --- Email ---
    email_el = soup.find("a", href=re.compile(r"^mailto:"))
    if email_el:
        researcher["email"] = email_el["href"].replace("mailto:", "").strip()

    # --- ORCID ---
    orcid_el = soup.find("a", href=re.compile(r"orcid\.org"))
    if orcid_el:
        researcher["orcid"] = orcid_el["href"].strip()
        researcher["external_links"]["orcid"] = orcid_el["href"].strip()

    # --- Scopus ---
    scopus_el = soup.find("a", href=re.compile(r"scopus\.com"))
    if scopus_el:
        researcher["scopus_url"] = scopus_el["href"].strip()
        researcher["external_links"]["scopus"] = scopus_el["href"].strip()

    # --- Biography + Research Interests ---
    # both sections live inside the same profile info div, separated by h3 subheaders
    profile_div = soup.select_one("div.rendering_profileinformationportal, div.rendering_person_profileinformationportal")
    if profile_div:
        for h3 in profile_div.select("h3.subheader"):
            section_name = h3.get_text(strip=True).lower()
            textblock = h3.find_next_sibling("div", class_="textblock")
            if not textblock:
                continue
            if "biography" in section_name:
                researcher["biography"] = textblock.get_text(separator=" ", strip=True)
            elif "research interest" in section_name:
                items = textblock.select("li")
                if items:
                    researcher["research_interests"] = [li.get_text(strip=True) for li in items]
                else:
                    # fallback: some profiles use plain paragraphs instead of a list
                    raw = textblock.get_text(separator="\n", strip=True)
                    researcher["research_interests"] = [line.strip() for line in raw.split("\n") if line.strip()]

    # --- Fingerprint keywords ---
    # these come from the Elsevier fingerprint engine and are shown as clickable
    # badge buttons in the section.person-fingerprint area of the page
    for btn in soup.select("section.person-fingerprint button.concept-badge-large"):
        concept_el = btn.select_one("span.concept")
        thesaurus_el = btn.select_one("span.thesauri")
        wrapper = btn.select_one("span.concept-wrapper")
        if not concept_el:
            continue
        keyword = concept_el.get_text(strip=True)
        thesaurus = thesaurus_el.get_text(strip=True) if thesaurus_el else ""
        # percentage is stored in the title attribute of the wrapper span
        pct_str = wrapper.get("title", "") if wrapper else ""
        pct_match = re.search(r"(\d+(?:\.\d+)?)", pct_str)
        percentage = float(pct_match.group(1)) if pct_match else None
        rank_value = btn.get("data-rank-value")
        researcher["fingerprint_keywords"].append({
            "keyword": keyword,
            "thesaurus": thesaurus,
            "percentage": percentage,
            "rank": float(rank_value) if rank_value else None
        })

    # --- Publications ---
    # the portal only shows 5 recent publications on the profile page.
    # the full list is on /publications/ but that's Cloudflare-protected.
    pubs = []
    for pub_el in soup.select("div.relation-list-publications li.list-result-item"):
        title_link = pub_el.select_one("h3.title a")
        if not title_link:
            continue
        title_span = title_link.select_one("span")
        title = title_span.get_text(strip=True) if title_span else title_link.get_text(strip=True)
        pub_url = title_link.get("href", "")
        if pub_url.startswith("/"):
            pub_url = "https://research.aston.ac.uk" + pub_url

        # extract year from the date span using a regex
        date_el = pub_el.select_one("span.date")
        date_text = text(date_el)
        year_match = re.search(r"\b(19|20)\d{2}\b", date_text)
        year = int(year_match.group()) if year_match else None

        journal_el = pub_el.select_one("span.journal a span")
        journal = text(journal_el)

        pub_type_el = pub_el.select_one("span.type_classification")
        pub_type = text(pub_type_el)

        # co-authors shown as person links inside each pub item
        authors = []
        for a in pub_el.select("a.link.person span"):
            authors.append(a.get_text(strip=True))

        doi_el = pub_el.find("a", href=re.compile(r"doi\.org"))
        doi = doi_el["href"] if doi_el else ""

        # Citations — prefer Scopus count over SciVal if both are present.
        # The metric div uses class "scopus-citations" for both sources, so we
        # check the label text to tell them apart.
        scopus_citations = 0
        for metric_el in pub_el.select("div.metric.scopus-citations"):
            count_el = metric_el.select_one("span.count")
            label_el = metric_el.select_one("span.label")
            label = label_el.get_text(strip=True) if label_el else ""
            if count_el and "Scopus" in label:
                try:
                    scopus_citations = int(count_el.get_text(strip=True))
                    break
                except ValueError:
                    pass
        # if no Scopus citation found, fall back to whatever number is there (SciVal)
        if scopus_citations == 0:
            for metric_el in pub_el.select("div.metric.scopus-citations"):
                count_el = metric_el.select_one("span.count")
                if count_el:
                    try:
                        scopus_citations = int(count_el.get_text(strip=True))
                        break
                    except ValueError:
                        pass

        pubs.append({
            "title": title,
            "url": pub_url,
            "year": year,
            "journal": journal,
            "type": pub_type,
            "authors": authors,
            "doi": doi,
            "citations": scopus_citations
        })

    researcher["publications"] = pubs
    researcher["total_publications"] = len(pubs)

    # compute total citations by summing across all visible publications
    researcher["total_citations"] = sum(p["citations"] for p in pubs)

    # compute h-index from the visible publications only (not the full list).
    # h-index = largest h where at least h papers have >= h citations each.
    sorted_cites = sorted((p["citations"] for p in pubs), reverse=True)
    h = 0
    for i, c in enumerate(sorted_cites, 1):
        if c >= i:
            h = i
        else:
            break
    researcher["h_index"] = h

    return researcher


def scrape_researcher(entry):
    slug = entry["slug"]
    department = entry["department"]
    url = BASE_URL + slug + "/"
    print(f"Fetching: {url}")

    html = get_page(url)

    if html is None:
        print(f"  SKIPPED (404/unavailable): {slug}")
        return None

    researcher = parse_profile(html, slug, department)

    # if the name selector found nothing, fall back to a tidied version of the slug
    if not researcher["name"]:
        researcher["name"] = slug.replace("-", " ").replace("%C3%A1", "a").title()

    print(f"  OK: {researcher.get('honorific', '')} {researcher['name']} — "
          f"{len(researcher['publications'])} pubs, "
          f"{len(researcher['fingerprint_keywords'])} keywords")
    return researcher


def main():
    print("=" * 60)
    print("Aston CS Department — Research Data Scraper")
    print("=" * 60)

    all_researchers = []
    failed = []

    for i, entry in enumerate(RESEARCHERS):
        researcher = scrape_researcher(entry)
        if researcher:
            all_researchers.append(researcher)
        else:
            failed.append(entry["slug"])
        # small delay between requests to avoid hammering the server
        if i < len(RESEARCHERS) - 1:
            time.sleep(1.5)

    print(f"\nScraped {len(all_researchers)} researchers. Failed: {len(failed)}")
    if failed:
        print("Failed slugs:", failed)

    # save the full dataset used by the website
    out_path = os.path.join(OUTPUT_DIR, "researchers.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_researchers, f, indent=2, ensure_ascii=False)
    print(f"Saved: {out_path}")

    print("\nAll done! Data is in the data/ folder.")


if __name__ == "__main__":
    main()
