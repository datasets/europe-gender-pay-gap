Women in Estonia earned on average 19% less per hour than men in 2024, the widest gap in the EU. Across the EU the gap was 11%, down from 16% in 2010, and in Luxembourg women earned slightly more than men.

This is the unadjusted pay gap: the average hourly pay of all women against the average of all men. It does not compare men and women in the same job: part of it comes from men and women working in different jobs and industries.

## What stands out

- **The EU gap has narrowed every year since 2012**, from 16.4% to 11.1% in 2024. Spain's fell from 16% in 2010 to 7%, and Belgium's from 10% to under 1%.
- **Estonia has had the EU's widest gap, or shared it, in every year since 2006 except 2020**, when Latvia's was wider, among countries with a figure. In 2024 it was only just ahead of Czechia. It has still come down from 28% in 2010.
- **In finance the gap is wider than in the economy as a whole in all 29 countries with a figure for 2024.** In Hungary women in finance and insurance earn 40% less per hour than men.
- **In Germany women under 25 earn about the same per hour as men; at 55 to 64 they earn 25% less.** The pattern is not universal: in Poland women aged 55 to 64 earn more than men.

## Data

- `data/gender-pay-gap.csv`: the gap for each country and year, with EU and euro area averages. 2002 and 2006, then every year from 2007.
- `data/gender-pay-gap-by-industry.csv`: the same by industry, from 2007.
- `data/gender-pay-gap-by-age.csv`: the same for six age groups, from 2007.

The gap is a percentage of men's average gross hourly pay. Negative means women earn more.

## Caveats

- **Small firms and government offices are left out.** The figures cover employers with 10 or more staff, excluding public administration and defence. Czechia is an exception and includes both; Iceland covers only some industries.
- **A small gap does not mean equal treatment.** Where fewer women work, those who do tend to be better educated or more skilled, which can push the gap to zero or below, [a Eurostat working paper](https://ec.europa.eu/eurostat/documents/3888793/23258284/KS-01-26-017-EN-N.pdf/be417e16-9f69-2466-3a0d-84249dc7ed69) says.
- **Pay leaves out irregular payments** such as yearly bonuses.
- **Only 2002, 2006, 2010, 2014, 2018 and 2022 are survey years.** The years between are national estimates. Do not read the step from 2006 to 2007 as a real change: Poland's gap doubles in that one year. Latvia's drops from 23% to 16% in 2021 with no explanation from Eurostat.
- **Most 2023 and 2024 figures are provisional.** Eurostat's flags for these, and for estimates, unreliable figures and breaks in a series, are in the `flags` columns.
- **Some years are missing.** Greece has 10 years of data, the UK stops in 2018, and Albania, Montenegro, North Macedonia, Serbia and Türkiye have one or two years.
- **EU and euro area rows are averages, marked `group`.**

## Source and licence

Eurostat, tables [sdg_05_20](https://doi.org/10.2908/SDG_05_20), [earn_gr_gpgr2](https://doi.org/10.2908/EARN_GR_GPGR2) and [earn_gr_gpgr2ag](https://doi.org/10.2908/EARN_GR_GPGR2AG), retrieved 23 December 2026. [Eurostat's reuse policy](https://ec.europa.eu/eurostat/web/main/help/copyright-notice) allows reuse with credit; the licence is CC BY 4.0. Its commercial reuse rule leaves out countries that are not EU or EFTA members or candidates; we kept the UK because its figures, 2002 to 2018, date from when it was a member. We reshaped the tables and added country codes; Eurostat is not responsible for this version.

## Upkeep

Updated annually. Eurostat adds a year each February or March; a job checks every month, rebuilds the files with `python3 scripts/build.py`, tests them and commits any change. The figures quoted here date from December 2026.
