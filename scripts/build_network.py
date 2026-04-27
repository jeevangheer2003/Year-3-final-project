# builds the network graph data from the scraped and curated researcher JSON
#
# run this after scrape.py and build_curated.py have finished.
# reads researchers.json and outputs two files:
#   network.json     — nodes and edges for the D3 force graph
#   departments.json — summary stats per department

import json
import os
from collections import defaultdict, Counter

# data folder is one level up from this script
DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")

with open(os.path.join(DATA_DIR, "researchers.json"), encoding="utf-8") as f:
    researchers = json.load(f)

# -------------------------------------------------------
# 1. Build researcher nodes
# each node is a stripped-down version of the researcher dict —
# only the fields the network visualisation actually needs
# -------------------------------------------------------
nodes = []
for r in researchers:
    nodes.append({
        "id": r["slug"],           # used as the unique identifier in D3
        "name": r["name"],
        "honorific": r["honorific"],
        "role": r["role"],
        "department": r["department"],
        "photo_url": r["photo_url"],
        "profile_url": r["profile_url"],
        "keywords": [kw["keyword"] for kw in r["fingerprint_keywords"]],
        "pub_count": r["total_publications"],  # controls node size in the graph
        "orcid": r["orcid"],
    })

# -------------------------------------------------------
# 2. Build shared-topic edges
# compare every pair of researchers and create an edge if they share
# at least one curated CS topic. weight = number of shared topics,
# which controls edge thickness in the D3 visualisation.
# using i+1 as the inner loop start avoids creating duplicate edges
# -------------------------------------------------------
edges = []
for i in range(len(researchers)):
    topics_i = set(researchers[i].get("cs_topics", []))
    for j in range(i + 1, len(researchers)):
        topics_j = set(researchers[j].get("cs_topics", []))
        shared = topics_i & topics_j
        if shared:
            edges.append({
                "source": researchers[i]["slug"],
                "target": researchers[j]["slug"],
                "weight": len(shared),
                "shared_keywords": sorted(shared)  # shown when hovering an edge
            })

print(f"Nodes: {len(nodes)}, Edges: {len(edges)}")

# -------------------------------------------------------
# 3. Department stats
# aggregate researcher count, publication count, and top keywords
# per department — used on the home page department cards
# -------------------------------------------------------
dept_stats = defaultdict(lambda: {"count": 0, "publications": 0, "keywords": Counter()})
for r in researchers:
    dept = r["department"]
    dept_stats[dept]["count"] += 1
    dept_stats[dept]["publications"] += r["total_publications"]
    for kw in r["fingerprint_keywords"]:
        dept_stats[dept]["keywords"][kw["keyword"]] += 1

departments = []
for dept, stats in dept_stats.items():
    departments.append({
        "name": dept,
        "researcher_count": stats["count"],
        "total_publications": stats["publications"],
        # top 10 keywords for the department, shown as tags on the home page
        "top_keywords": [{"keyword": kw, "count": cnt}
                         for kw, cnt in stats["keywords"].most_common(10)]
    })

# -------------------------------------------------------
# 5. Save files
# -------------------------------------------------------
network_data = {"nodes": nodes, "edges": edges}
with open(os.path.join(DATA_DIR, "network.json"), "w", encoding="utf-8") as f:
    json.dump(network_data, f, indent=2, ensure_ascii=False)
print(f"Saved network.json ({len(nodes)} nodes, {len(edges)} edges)")

with open(os.path.join(DATA_DIR, "departments.json"), "w", encoding="utf-8") as f:
    json.dump(departments, f, indent=2, ensure_ascii=False)
print(f"Saved departments.json")

print(f"\nTotal researchers: {len(researchers)}")
