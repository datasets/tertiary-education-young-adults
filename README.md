45% of 25 to 34 year olds in the EU had a degree or other tertiary qualification in 2025, almost double the 23% of 2002, and the EU is just short of its target of 45% by 2030. Young women are far ahead: 51% of them had a degree, against 39% of young men. This dataset gives the share of young adults with tertiary education in every EU country and several neighbours, for women and men, from as early as 1992, from Eurostat's Labour Force Survey.

## What stands out

- **Young women out-qualify young men in every country.** In all 35 countries with 2025 figures, more women than men aged 25 to 34 had a degree; in Poland 55% of young women did, against 36% of young men.
- **Ireland, Luxembourg, Lithuania and Cyprus lead**, with 60% to 67% of young adults holding a degree in 2025. Romania (23%) and Italy (31%) are lowest in the EU.
- **12 of the 27 EU countries have already passed the 45% target**, including France (56%) and Spain (53%); Germany is at 41%.

## Data

- `data/tertiary-attainment.csv`: one row per country per year: the share of 25 to 34 year olds with tertiary education, in total and for women and men, with Eurostat's notes on breaks in the series and less reliable figures. It covers the EU, the euro area, the 27 member states, and Iceland, Norway, Switzerland, the United Kingdom (to 2019), Türkiye and Western Balkan countries where Eurostat has figures. Nine of today's EU countries start in 1992, the rest between 1993 and 2002; the EU average starts in 2002.

"Tertiary education" means ISCED 2011 levels 5 to 8: short-cycle tertiary courses, bachelor's, master's and doctoral degrees or their equivalents. The figures come from the EU Labour Force Survey, a household survey. Changes in survey methods and in the education classification break the series in some countries and years (EU-wide in 2014 and 2021); the notes column marks them, so compare across those years with care. The EU target is from the 2021 Council resolution on the European Education Area.

## Source and licence

Eurostat, [Population by educational attainment level, sex and age, main indicators (edat_lfse_03)](https://ec.europa.eu/eurostat/databrowser/view/edat_lfse_03/default/table), via the Eurostat dissemination API. Eurostat data may be reused free of charge with acknowledgement of the source, under CC BY 4.0 ([copyright notice](https://ec.europa.eu/eurostat/web/main/help/copyright-notice)); this package is also CC BY 4.0. Please credit Eurostat.

## Upkeep

Updated annually. A GitHub Actions job checks Eurostat monthly, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. Eurostat adds each year's figures in spring and sometimes revises earlier years.
