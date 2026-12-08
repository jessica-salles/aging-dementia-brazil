-- Estimated number of people aged 60+ with dementia, by state, in 2025 and 2050.
-- Same method as 01_dementia_estimate_by_year.sql, grouped by state instead of only by year.
-- The same national prevalence is used for every state, so differences between states
-- come only from their age structure.
SELECT p.state,
       p.region,
       SUM(CASE WHEN p.year = 2025 THEN p.population * pr.prevalence_pct / 100.0 ELSE 0 END) AS cases_2025,
       SUM(CASE WHEN p.year = 2050 THEN p.population * pr.prevalence_pct / 100.0 ELSE 0 END) AS cases_2050
FROM population AS p
JOIN prevalence AS pr ON pr.age_group = p.age_group
WHERE p.year IN (2025, 2050)
GROUP BY p.state, p.region;
