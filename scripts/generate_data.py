"""
Generated fake data for my ETL portfolio project
Generates all source files with realistic structure
matching the Talend jobs
"""

import pandas as pd
import numpy as np
import random
import os
from faker import Faker
from datetime import datetime, timedelta

fake = Faker('fr_FR')
random.seed(42)
np.random.seed(42)

OUTPUT = "/mnt/user-data/outputs/fake_data"
os.makedirs(OUTPUT, exist_ok=True)

# ── Constants ────────────────────────────────────────────────

FAMILLES = [
    "Electronique", "Alimentaire", "Textile", "Mobilier",
    "Informatique", "Outillage", "Papeterie", "Hygiene"
]

FOURNISSEURS = [
    "FournTech SARL", "DistribPro SAS", "LogiSupply SA",
    "MegaStock EURL", "ProVend SAS", "GlobalTrade SA",
    "FastDeliv SARL", "OptimSupply SAS", "CentreLog SA",
    "UniDistrib SARL"
]

MARQUES = [
    "TechPro", "DistribX", "LogiMax", "StockPrime",
    "ProLine", "GlobalBrand", "FastTech", "OptimPro",
    "CentreMark", "UniPro"
]

CITIES = [
    "Paris", "Lyon", "Marseille", "Toulouse", "Bordeaux",
    "Nantes", "Strasbourg", "Montpellier", "Rennes", "Lille",
    "Nice", "Toulon", "Grenoble", "Dijon", "Angers"
]

DEPOTS = ["DEP01", "DEP02", "DEP03", "DEP04", "DEP05"]

STATUTS = ["Expedie", "Expedie", "Expedie", "Expedie", "En attente"]

TRANSPORTEURS = [
    "TransLog Express", "RapidoFret", "ChronoDeliv",
    "MegaTrans", "SpeedFret"
]

UTILISATIONS = ["B2B", "B2C", "EXPORT", "INTERNE"]

# ── 1. articles.csv ──────────────────────────────────────────

print("Generating articles.csv ...")

articles = []
for i in range(1, 501):
    famille = random.choice(FAMILLES)
    fournisseur = random.choice(FOURNISSEURS)
    marque = random.choice(MARQUES)
    prix = round(random.uniform(3.0, 120.0), 2)
    date_debut = fake.date_between(start_date="-3y", end_date="-6m")
    date_fin = fake.date_between(start_date="-5m", end_date="+1y")
    articles.append({
        "Code_article": f"ART{i:05d}",
        "Designation": f"{marque} {famille} Ref{i:04d}",
        "Famille_article": famille,
        "Marque": marque,
        "Fournisseur": fournisseur,
        "Date_OP_debut": date_debut.strftime("%Y-%m-%d"),
        "Date_OP_fin": date_fin.strftime("%Y-%m-%d"),
        "Prix_unitaire": prix,
        "Reference_Produit": f"REF{i:06d}",
        "Code_Fournisseur": f"FOUR{random.randint(1,10):03d}",
        "Employe_Responsable": fake.name(),
        "Email_Employe": fake.email()
    })

df_articles = pd.DataFrame(articles)
df_articles.to_csv(f"{OUTPUT}/articles.csv", index=False, sep=";", encoding="utf-8")
print(f"  → {len(df_articles)} articles generated")

# ── 2. commandes.csv ─────────────────────────────────────────

print("Generating commandes.csv ...")

commandes = []
start_date = datetime(2023, 1, 1)
end_date   = datetime(2024, 12, 31)

for i in range(1, 8001):
    art = random.choice(articles)
    ville = random.choice(CITIES)
    statut = random.choices(
        ["Expedie", "En attente", "Annule"],
        weights=[998, 1, 1], k=1
    )[0]
    date_cmd = start_date + timedelta(
        days=random.randint(0, (end_date - start_date).days)
    )
    delai = random.randint(1, 15)
    date_exp = date_cmd + timedelta(days=delai)
    qte = random.randint(1, 50)
    prix = art["Prix_unitaire"]
    client_email = fake.email()
    territoire = f"T{random.randint(1,8):02d}"
    transporteur = random.choice(TRANSPORTEURS)
    utilisation = random.choice(UTILISATIONS)
    type_cmd = random.choice(["STC", "STD", "STD", "STD", "STD"])

    commandes.append({
        "Id_Commande": f"CMD{i:07d}",
        "Code_article": art["Code_article"],
        "Reference_Produit": art["Reference_Produit"],
        "Designation": art["Designation"],
        "Famille_article": art["Famille_article"],
        "Marque": art["Marque"],
        "Fournisseur": art["Fournisseur"],
        "Code_Fournisseur": art["Code_Fournisseur"],
        "Quantite_Commandee": qte,
        "Prix_unitaire": prix,
        "Chiffre_Affaires": round(qte * prix, 2),
        "Date_Commande": date_cmd.strftime("%Y-%m-%d"),
        "Date_Expedition": date_exp.strftime("%Y-%m-%d") if statut == "Expedie" else "",
        "Delai_Expedition_Jours": delai if statut == "Expedie" else 0,
        "Statut": statut,
        "Type_Commande": type_cmd,
        "Email_Client": client_email,
        "Nom_Client": fake.company(),
        "Ville": ville,
        "Code_Postal": fake.postcode(),
        "Pays": "France",
        "Code_Territoire": territoire,
        "Transporteur": transporteur,
        "Utilisation_Commande": utilisation,
        "Employe_Responsable": art["Employe_Responsable"],
        "Email_Employe": art["Email_Employe"],
        "Recepteur": fake.name(),
        "Email_Recepteur": fake.email()
    })

df_commandes = pd.DataFrame(commandes)
df_commandes.to_csv(
    f"{OUTPUT}/commandes.csv",
    index=False, sep=";", encoding="utf-8"
)
print(f"  → {len(df_commandes)} commandes generated")

# Verify KPIs roughly match
ca = df_commandes["Chiffre_Affaires"].sum()
taux = (df_commandes["Statut"] == "Expedie").mean() * 100
delai = df_commandes[df_commandes["Statut"]=="Expedie"]["Delai_Expedition_Jours"].mean()
print(f"  → CA total : {ca/1e6:.2f} M")
print(f"  → Taux expédition : {taux:.2f}%")
print(f"  → Délai moyen : {delai:.2f} j")

# ── 3. stc_commandes.csv ─────────────────────────────────────

print("Generating stc_commandes.csv ...")

df_stc = df_commandes[df_commandes["Type_Commande"] == "STC"].copy()
df_stc.to_csv(
    f"{OUTPUT}/stc_commandes.csv",
    index=False, sep=";", encoding="utf-8"
)
print(f"  → {len(df_stc)} STC commandes generated")

# ── 4. MSC fixed-width files ──────────────────────────────────
# Structure 1 (MSC_110): positions définis dans Annexe A
# Code_Article(10) | Designation(30) | Quantite(10) |
# Unite(5) | Date(8) | Code_Depot(6) | Sens_MVT(1)
# Total = 70 chars per line

print("Generating MSC_110.txt (structure 1 - fixed width) ...")

def pad(value, length):
    """Pad or truncate string to exact length."""
    value = str(value)
    if len(value) >= length:
        return value[:length]
    return value.ljust(length)

msc_110_lines = []
msc_112_lines = []

for i in range(1, 6501):
    art = random.choice(articles)
    depot = random.choice(DEPOTS)
    sens = random.choice(["E", "E", "E", "S"])
    qte = random.randint(10, 999)
    date_mvt = start_date + timedelta(
        days=random.randint(0, (end_date - start_date).days)
    )
    date_str = date_mvt.strftime("%Y%m%d")
    unite = "PCE"

    # Structure 1 — MSC_110
    line_110 = (
        pad(art["Code_article"], 10) +
        pad(art["Designation"][:30], 30) +
        pad(str(qte), 10) +
        pad(unite, 5) +
        pad(date_str, 8) +
        pad(depot, 6) +
        pad(sens, 1)
    )
    msc_110_lines.append(line_110)

with open(f"{OUTPUT}/MSC_110.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(msc_110_lines))
print(f"  → {len(msc_110_lines)} lines in MSC_110.txt")

# Structure 2 — MSC_112
# Same fields but different order / lengths (the real challenge)
# Code_Depot(6) | Date(8) | Code_Article(10) |
# Sens_MVT(1) | Quantite(10) | Unite(5) | Designation(30)
# Total = 70 chars per line

print("Generating MSC_112.txt (structure 2 - different field order) ...")

for i in range(1, 6501):
    art = random.choice(articles)
    depot = random.choice(DEPOTS)
    sens = random.choice(["E", "E", "S", "S"])
    qte = random.randint(10, 500)
    date_mvt = start_date + timedelta(
        days=random.randint(0, (end_date - start_date).days)
    )
    date_str = date_mvt.strftime("%Y%m%d")
    unite = "PCE"

    # Structure 2 — different field order than MSC_110
    line_112 = (
        pad(depot, 6) +
        pad(date_str, 8) +
        pad(art["Code_article"], 10) +
        pad(sens, 1) +
        pad(str(qte), 10) +
        pad(unite, 5) +
        pad(art["Designation"][:30], 30)
    )
    msc_112_lines.append(line_112)

with open(f"{OUTPUT}/MSC_112.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(msc_112_lines))
print(f"  → {len(msc_112_lines)} lines in MSC_112.txt")

# ── 5. README for data folder ────────────────────────────────

readme = """# Source Data Files

Synthetic data generated to demonstrate the ETL pipeline.
No real company data is included.

## File descriptions

| File | Format | Rows | Description |
|------|--------|------|-------------|
| articles.csv | CSV (semicolon) | 500 | Product reference catalog |
| commandes.csv | CSV (semicolon) | 8000 | Order transactions |
| stc_commandes.csv | CSV (semicolon) | ~1600 | STC order subset |
| MSC_110.txt | Fixed-width (70 chars) | 6500 | Stock movements structure 1 |
| MSC_112.txt | Fixed-width (70 chars) | 6500 | Stock movements structure 2 |

## Fixed-width file structure

### MSC_110.txt
| Field | Start | Length |
|-------|-------|--------|
| Code_Article | 1 | 10 |
| Designation | 11 | 30 |
| Quantite_Mvt | 41 | 10 |
| Unite | 51 | 5 |
| Date | 56 | 8 |
| Code_Depot_Physique | 64 | 6 |
| Sens_MVT | 70 | 1 |

### MSC_112.txt (different field order)
| Field | Start | Length |
|-------|-------|--------|
| Code_Depot_Physique | 1 | 6 |
| Date | 7 | 8 |
| Code_Article | 15 | 10 |
| Sens_MVT | 25 | 1 |
| Quantite_Mvt | 26 | 10 |
| Unite | 36 | 5 |
| Designation | 41 | 30 |

## Notes
- Sens_MVT: E = Entrée (stock in), S = Sortie (stock out)
- All dates format: YYYYMMDD
- Generated with Python Faker library (fr_FR locale)
"""

with open(f"{OUTPUT}/README.md", "w", encoding="utf-8") as f:
    f.write(readme)

print("\n✅ All files generated successfully in:", OUTPUT)
print("\nFiles created:")
for fname in os.listdir(OUTPUT):
    size = os.path.getsize(f"{OUTPUT}/{fname}")
    print(f"  {fname:30s} {size/1024:.1f} KB")
