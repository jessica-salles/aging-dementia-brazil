"""
Turn the raw public files into tidy tables ready for analysis.

Inputs (data/raw/)
------------------
- projecoes_2024_tab2_grupo_quinquenal.xlsx   IBGE population projections, revision 2024
- dementia_prevalence_by_age_2019.csv         Dementia prevalence by age group (Ministry of Health, 2024 report)
- internacoes_uf_ano.csv / internacoes_idade_ano.csv   DATASUS hospitalizations for dementia, ages 60+

Outputs (data/processed/)
-------------------------
- population.csv        one row per state, 5-year age group (60+) and year, plus the total population of each state
- hospitalizations.csv  one row per year: dementia hospitalizations of people aged 60+ in the SUS (2015-2025)

Usage
-----
    python src/prepare_data.py
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW, OUT = ROOT / "data" / "raw", ROOT / "data" / "processed"

AGE_GROUPS_60_PLUS = ["60-64", "65-69", "70-74", "75-79", "80-84", "85-89", "90+"]
REGIONS = {1: "North", 2: "Northeast", 3: "Southeast", 4: "South", 5: "Center-West"}
YEARS = range(2015, 2061)


def prepare_population() -> pd.DataFrame:
    pop = pd.read_excel(RAW / "projecoes_2024_tab2_grupo_quinquenal.xlsx", header=5)
    # The year headers after 2000 are formulas in the file, so they are rebuilt: 2000, 2001, ..., 2070
    pop = pop.rename(columns={c: 2000 + i for i, c in enumerate(pop.columns[5:])})
    pop = pop.rename(columns={"GRUPO ETÁRIO": "age_group", "SEXO": "sex", "CÓD.": "state_code", "SIGLA": "state"})
    pop["age_group"] = pop["age_group"].str.strip()

    # Both sexes, the 27 states (codes 11 and above)
    pop = pop[(pop["sex"] == "Ambos") & (pop["state_code"] >= 11)]
    long = pop.melt(id_vars=["state_code", "state", "age_group"], value_vars=list(YEARS),
                    var_name="year", value_name="population")

    # Total population of each state and year (all ages), used for the share of older people
    total = long.groupby(["state_code", "state", "year"], as_index=False)["population"].sum()
    total = total.rename(columns={"population": "total_population"})

    older = long[long["age_group"].isin(AGE_GROUPS_60_PLUS)].merge(total, on=["state_code", "state", "year"])
    older["region"] = (older["state_code"] // 10).map(REGIONS)
    older["year"] = older["year"].astype(int)
    older[["population", "total_population"]] = older[["population", "total_population"]].astype(int)
    return older[["state_code", "state", "region", "age_group", "year", "population", "total_population"]]


def prepare_hospitalizations() -> pd.DataFrame:
    """National dementia hospitalizations (ages 60+) per year, from the TabNet export by state."""
    table = pd.read_csv(RAW / "internacoes_uf_ano.csv", sep=";", na_values="-")
    national = table[table.iloc[:, 0] == "Total"].drop(columns=[table.columns[0], "Total"]).T
    national.columns = ["hospitalizations"]
    national.index = national.index.astype(int)
    # The TabNet period runs from January 2015 to September 2026: keep only complete years
    national = national.loc[2015:2025].rename_axis("year").reset_index()
    national["hospitalizations"] = national["hospitalizations"].astype(int)
    return national


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    population = prepare_population()
    hospitalizations = prepare_hospitalizations()

    # Checks: 27 states, 7 age groups, no missing values
    assert population["state"].nunique() == 27
    assert population["age_group"].nunique() == 7
    assert population.notna().all().all()

    population.to_csv(OUT / "population.csv", index=False)
    hospitalizations.to_csv(OUT / "hospitalizations.csv", index=False)
    print(f"Population: {len(population)} rows | Hospitalizations: {len(hospitalizations)} rows")
