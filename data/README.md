# Source Data Files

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
