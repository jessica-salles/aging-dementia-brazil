-- Estimated number of people aged 60+ with dementia in Brazil, by year.
-- Method: population in each 5-year age group x prevalence of dementia in that age group (2019),
-- summed over states and age groups. Prevalence at each age is assumed to stay at 2019 levels.
-- Tables: population (state, region, age_group, year, population), prevalence (age_group, prevalence_pct)
SELECT p.year,
       SUM(p.population)                                         AS population_60plus,
       SUM(p.population * pr.prevalence_pct / 100.0)             AS people_with_dementia,
       SUM(CASE WHEN p.age_group IN ('80-84', '85-89', '90+')
                THEN p.population * pr.prevalence_pct / 100.0
                ELSE 0 END)                                      AS of_which_80plus
FROM population AS p
JOIN prevalence AS pr ON pr.age_group = p.age_group
GROUP BY p.year
ORDER BY p.year;
