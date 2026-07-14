# ETL Data Pipeline and Business Intelligence Dashboard

> **End-to-end data integration pipeline** built with Talend Open Studio ,
> SQL Server and Microsoft Power BI , Final Year Project (PFE) ,
> Licence Big Data & Data Analytics , 2025/2026.

---

## Project Overview

This project implements a complete ETL pipeline that automates the
ingestion , transformation and storage of heterogeneous data sources
into a structured Data Warehouse , feeding interactive Power BI dashboards.

**The problem it solves :** replace a fully manual data processing workflow
( FTP downloads , unmaintained jobs , unreliable reporting ) with an automated ,
traceable and scalable pipeline.

---

## Architecture

```
FTP Server          Talend Open Studio       SQL Server (pfe)        Power BI
──────────          ──────────────────       ────────────────        ────────
articles.csv   ──►  Article_Load        ──►  dbo.article      ─┐
commandes.csv  ──►  Commande_Load       ──►  dbo.commande     ─┤
stc_cmd.csv    ──►  STC_filtre          ──►  dbo.STC_Out      ─┤  Staging
MSC_110.txt    ──►  MSC_Stock           ──►  dbo.STG_MSC_110  ─┤
MSC_112.txt    ──►  MSC_Stock2          ──►  dbo.STG_MSC_112  ─┤
                    MSC_Stockfinal      ──►  dbo.Out_Mvt_Stock─┘
                                             │
                    11 Dimension jobs   ──►  11 Dim tables    ─┐  Dimensions
                                             │                  │
                    3 Fact jobs         ──►  Fact_Vente       ─┤
                                             Fact_Suivi_Cmd   ─┤  Facts
                                             Fact_Dispo_Prod  ─┘
                                                   │
                                             3 Dashboards ◄── DAX Measures
```

---

## Data Warehouse Model

**Constellation Schema** : 3 fact tables sharing 4 common dimensions

```
Dim_client          ┐
Dim_commande        ├──► Fact_Suivi_Commande
Dim_date *          ┤
Dim_localisation    ┘

Dim_produit *       ┐
Dim_fournisseur *   ├──► Fact_Vente
Dim_mvt_stock *     ┤
Dim_employe         ┘

Dim_produit *       ┐
Dim_fournisseur *   ├──► Fact_Suivi_Dispo_Produit
Dim_mvt_stock *     ┤
Dim_date *          ┘

* = shared dimension between multiple fact tables
```

---

## Tech Stack

| Tool | Version | Role |
|------|---------|------|
| Talend Open Studio | 7.3.1 | ETL jobs development |
| SQL Server Express | 17 | Data Warehouse storage |
| SSMS | 18 | Database management |
| Power BI Desktop | Latest | Dashboards & DAX measures |
| FileZilla Server | Local | FTP simulation for testing |
| Python 3 | 3.10+ | Synthetic data generation |

---

## KPIs Delivered

| Dashboard Page | KPI | Result |
|----------------|-----|--------|
| Analyse des Ventes | Chiffre d'affaires total | ~12 M |
| Analyse des Ventes | Prix moyen unitaire | ~46 |
| Analyse des Ventes | Produits distincts | ~500 |
| Analyse des Ventes | Fournisseurs actifs | ~10 |
| Suivi des Commandes | Total commandes | 8 000 |
| Suivi des Commandes | Taux expédition | ~99.8% |
| Suivi des Commandes | Quantité commandée | ~99 K |
| Suivi des Commandes | Délai moyen expédition | ~8 j |
| Disponibilité Produit | Stock net | ~674 K |
| Disponibilité Produit | Stock entrant | ~832 K |
| Disponibilité Produit | Stock sortant | ~158 K |
| Disponibilité Produit | Nb mouvements | 13 000 |

---

## Key Technical Challenge

**Fixed-width MSC files with no delimiter**

The stock movement files ( MSC ) had no separator character ,
each field occupied a fixed number of characters at a precise position.
Standard `tFileInputDelimited` component could not handle this.

**Solution :** Used `tJavaRow` with positional `substring` extraction
and split the processing into 3 independent jobs
( `MSC_Stock` , `MSC_Stock2` , `MSC_Stockfinal` ) for isolated validation
at each step.

```
MSC_110.txt ──► MSC_Stock  ──► dbo.STG_MSC_110 ─┐
                                                   ├──► MSC_Stockfinal ──► dbo.Out_Mouvements_Stock
MSC_112.txt ──► MSC_Stock2 ──► dbo.STG_MSC_112 ─┘
```

---

## Repository Structure

```
📁 etl-pipeline-project/
├── 📁 data/                    ← Synthetic source files
│   ├── articles.csv
│   ├── commandes.csv
│   ├── stc_commandes.csv
│   ├── MSC_110.txt             ← Fixed-width, structure 1
│   ├── MSC_112.txt             ← Fixed-width, structure 2
│   └── README.md               ← Field mapping documentation
├── 📁 sql/
│   └── create_tables.sql       ← All staging + dim + fact DDL
├── 📁 scripts/
│   └── generate_data.py        ← Synthetic data generator
├── 📁 docs/
│   └── architecture.png        ← Pipeline architecture diagram
└── README.md
```

---

## How to Run

### 1. Generate the data
```bash
pip install faker pandas numpy
python scripts/generate_data.py
```

### 2. Set up SQL Server
```sql
CREATE DATABASE pfe;
USE pfe;
-- Run sql/create_tables.sql
```

### 3. Configure Talend
- Import jobs from Talend Open Studio
- Set context variables : FTP host , SQL Server connection string
- Run jobs in order : staging to dimensions to facts

### 4. Connect Power BI
- Open Power BI Desktop
- Connect to SQL Server database `pfe`
- Import the constellation model
- Create DAX measures as documented

---

## DAX Measures

```dax
Chiffre_Affaires_Total =
    SUMX(Fact_Vente,
         Fact_Vente[Quantite_Commandee] * Fact_Vente[Prix_Unitaire])

Taux_Expedition =
    DIVIDE(
        CALCULATE(COUNTROWS(Fact_Suivi_Commande),
                  Fact_Suivi_Commande[Statut] = "Expedie"),
        COUNTROWS(Fact_Suivi_Commande)
    ) * 100

Stock_Net = [Stock_Entrant] - [Stock_Sortant]
```

---

## Methodology

**Agile Scrum : 4 sprints over 85 working days**

| Sprint | Period | Deliverable |
|--------|--------|-------------|
| S1 | Feb 2026 | FTP reception job |
| S2 | Mar 2026 | 6 staging tables |
| S3 | Apr 2026 | 11 dimension tables |
| S4 | May 2026 | 3 fact tables + 3 dashboards |

---

## Author

**Sofien Ayari**
Licence Big Data & Analyse de Données
Université Centrale , École IT , 2025/2026

[![LinkedIn](https://img.shields.io/badge/LinkedIn-sofien--ayari-blue)](https://linkedin.com/in/sofien-ayari-98208639a/)
[![GitHub](https://img.shields.io/badge/GitHub-dzouf-black)](https://github.com/dzouf)
