# Population aging and dementia in Brazil

**A learning project: what an older Brazil could mean for dementia, using public data**

> This project is for learning purposes. I applied dementia prevalence rates published by the Brazilian Ministry of Health to IBGE's population projections and compared my numbers with the official report. It is **not an official estimate** and makes **no causal claims**. The section on prevention only reports published studies and one clearly **hypothetical** scenario.

## Questions

1. How fast is Brazil's population aging, especially the group aged 80+?
2. If the share of people with dementia at each age stays the same, how many people could live with dementia by 2050?
3. Do hospital data show the size of the problem?
4. What does published research say about prevention, and what difference could a lower prevalence make?

## Data

| Source | What |
|---|---|
| IBGE, Population Projections, revision 2024 | Population by state and 5-year age group, 2015–2060 |
| Brazilian Ministry of Health, *Relatório Nacional sobre a Demência* (2024); Aliberti et al. (2025) | Dementia prevalence by age group, 2019 (expert consensus) |
| DATASUS, SIH/SUS (TabNet) | Hospitalizations of people aged 60+ with dementia as the main diagnosis, 2015–2025 |

## What I did

1. **Data preparation.** Reshaped the IBGE spreadsheet with pandas, including automatic checks ([`src/prepare_data.py`](src/prepare_data.py)).
2. **Estimation in SQL.** For each state, year and age group, I multiplied the population by the prevalence (`JOIN`, `GROUP BY`, `CASE WHEN`). The queries are in the [`sql/`](sql/) folder.
3. **Validation.** Compared my estimates with the three totals published in the official report.
4. **Comparison with hospital data.** Checked whether hospital records show the size of the problem.
5. **Scenario.** Compared constant prevalence with an illustrative 10% reduction.

## Main results

- Between 2025 and 2050, the share of Brazilians aged 60+ is projected to grow from 17% to 30%. The group aged 80+ almost triples, from 5 to 14 million.
- If prevalence at each age stays at 2019 levels, the estimated number of people with dementia grows from about **3.0 million (2025) to 7.1 million (2050)**. More than half of them would be aged 80+.
- **Validation:** my estimates differ from the published totals (Brazilian Ministry of Health report and Aliberti et al., 2025) by less than 2%.
- **Hospital data:** they show only about 1.6 hospitalizations per 1,000 people with dementia. Most care happens outside hospitals, and most cases are not diagnosed.
- **Illustrative scenario (hypothetical):** a prevalence 10% lower at each age by 2050 would mean about 710,000 fewer people with dementia that year.

![Estimated people with dementia in Brazil](reports/figures/dementia_estimate.png)

## What I learned

- **Choosing the right indicator.** My first idea was to use hospital data, but they capture only a tiny part of dementia, so I changed the approach.
- **Projections with validation.** I applied published rates to population projections and checked the results against an official source.
- **Separating claims.** I kept my results, published findings and hypothetical assumptions clearly apart.

## Limitations

- **Constant prevalence.** I assumed that prevalence at each age stays the same, and I used one national rate for all states.
- **Expert consensus.** The age-specific rates come from expert consensus based on a few Brazilian studies.
- **Hospital data.** They cover the SUS only and count only hospitalizations where dementia was the main diagnosis.
- **Illustrative scenario.** The 10% reduction is **not based on evidence** about any intervention.

## How to run it

```bash
pip install -r requirements.txt
python src/prepare_data.py
cd notebooks
jupyter notebook analysis.ipynb
```

## Repository structure

```
├── data/raw/          Original public files (IBGE, Ministry of Health, DATASUS)
├── data/processed/    Tidy tables created by src/prepare_data.py
├── notebooks/         The full analysis, step by step
├── reports/figures/   Charts
├── sql/               SQL queries, read and run by the notebook
└── src/               Data preparation script
```

## Tools

Python · pandas · SQL (SQLite) · matplotlib · seaborn · Jupyter

## Sources

The full list of sources is at the end of the notebook. The main ones are:

- Ministério da Saúde (2024). Relatório Nacional sobre a Demência. https://bvsms.saude.gov.br/bvs/publicacoes/relatorio_nacional_demencia_brasil.pdf
- Aliberti MJR, et al. (2025). Mapping the numbers of dementia in Brazil: a Delphi consensus study. *Int J Geriatr Psychiatry* 40(2):e70055.
- IBGE (2024). Projeções da População do Brasil e Unidades da Federação, Revisão 2024.
- Suemoto CK, et al. (2025). The potential for dementia prevention in Brazil. *Lancet Regional Health – Americas* 49:101209.
