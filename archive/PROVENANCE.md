# Provenance

All files retrieved 23 December 2026 with the User-Agent `DataHub (+https://datahub.io)`.

| File | URL | What | sha256 |
|---|---|---|---|
| `sdg_05_20.json` | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/sdg_05_20?format=JSON&lang=EN | whole economy, 2002-2024; Eurostat updated 27 Nov 2026 | `a7ca1f210db7680e4981e5064cc2cc43bc7976a18bab8a6b9df06f48eece7734` |
| `earn_gr_gpgr2.json` | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/earn_gr_gpgr2?format=JSON&lang=EN | by industry; updated 27 Nov 2026 | `a9a3e23fcf4a7e1a34c79437a2718570e8421ea869485977555214ec701fd841` |
| `earn_gr_gpgr2ag.json` | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/earn_gr_gpgr2ag?format=JSON&lang=EN | by age; updated 26 Nov 2026 | `763028a73f2913e40fa0d04e9fb68e4633c5f5a412c44e46f6c90ce327045b7f` |
| `earn_gr_gpg.json` | https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/earn_gr_gpg?format=JSON&lang=EN | older NACE Rev. 1.1 table, 2002-2007; not in data/. Every 2002 and 2006 value in sdg_05_20 equals this table's C-O_X_L line, which is why those years are labelled NACE Rev. 1.1 | `145364d23da02ab347a7e8e4f7195ce4d1f0f092d86b21cba6dfa9a4af192823` |
| `earn_grgpg2_esms_an_1.pdf` | https://ec.europa.eu/eurostat/cache/metadata/Annexes/earn_grgpg2_esms_an_1.pdf | country notes to the metadata, dated 27 February 2023 | `99a80b50b8a4136d75fe4f674375ca8393fa7838005718d22e2e065a2554edcf` |

## Licence

https://ec.europa.eu/eurostat/web/main/help/copyright-notice, read 23 December 2026:

> The copyright for the editorial content of this website, which is owned by the EU, is licensed under the Creative Commons Attribution 4.0 International licence.

> Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged.

> When reuse involves translations of publications or modifications to the data or text, this must be stated clearly to the end user of the information. A disclaimer regarding the non-responsibility of Eurostat shall be included.

The exceptions (third-party data, countries outside the EU, EFTA and the candidate countries, some trade data) bar commercial reuse only. One point touches this dataset: the UK is no longer an EU member, but its figures (2002 to 2018) date from its membership.

`ec.europa.eu/robots.txt` does not bar `/eurostat/api/`.

## Method pages used

- https://ec.europa.eu/eurostat/cache/metadata/en/earn_grgpg2_esms.htm (definition, coverage, flags, revision policy)
- https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Gender_pay_gap_statistics (coverage exceptions for Czechia and Iceland)
- Leythienne and Perez-Julian, Gender pay gaps in the European Union, Eurostat statistical working paper, 2026 (self-selection of women into work)
