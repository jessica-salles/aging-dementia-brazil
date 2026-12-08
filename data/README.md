# Data

All data in this folder are public and aggregated. No individual-level data are used.

## raw/

| File | Source | Notes |
|---|---|---|
| `projecoes_2024_tab2_grupo_quinquenal.xlsx` | IBGE, *Projeções da População do Brasil e Unidades da Federação*, revision 2024 | Population by sex and 5-year age group, Brazil and states, 2000–2070. Year headers after 2000 are formulas in the file. |
| `dementia_prevalence_by_age_2019.csv` | Ministério da Saúde, *Relatório Nacional sobre a Demência* (2024), Table 6 | Mean prevalence (%) and standard deviation by age group in 2019, from the fourth round of an expert consensus (Delphi). Typed from the report. |
| `internacoes_uf_ano.csv` | DATASUS, TabNet, SIH/SUS, by place of hospitalization | Hospitalizations by state and year. Filters: ICD-10 morbidity list "Demência" and "Doença de Alzheimer"; ages 60+; processed January 2015 to September 2026. "-" means zero. Downloaded in November 2026. |

## processed/

Created by `src/prepare_data.py`.

| File | One row per | Columns |
|---|---|---|
| `population.csv` | state × 5-year age group (60+) × year (2015–2060) | state code, abbreviation, region, age group, year, population, total population of the state |
| `hospitalizations.csv` | year (2015–2025) | year, hospitalizations in Brazil |
