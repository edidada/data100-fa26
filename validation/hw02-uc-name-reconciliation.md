# UC source-name reconciliation

The official 2025 Berkeley CSV downloaded in run 48920580980 uses 32 school labels absent from the provided translator. The original CSV and translator are retained unchanged. `hw/hw02/data/uc-school-name-aliases.csv` records the explicit current and course labels, city/county, original UC Calculation1 key, and all three reported counts. Only Q4f uses the aliases; Q4a/b keep current official labels.

Each pair has the same city, county, and application/admit/enrollment counts as the original `lec/lec02/data/pivoted-ucb-data.csv`. The labels were manually compared, rather than automatically joining on counts: counts alone are ambiguous where privacy suppression leaves blanks. Blank counts remain missing. This is a documented correspondence inferred from the course snapshot and official export, not a claim that a stable UC ID was present in the older lecture CSV. The UC source key is retained to make future checking possible.

Primary sources consulted for the less obvious names:

- https://arroyohs.lausd.org/ identifies Arroyo as a campus containing ArTES and Social Justice Humanitas and links the former CCLA website; it does not collapse those independent schools into one.
- https://www.scusd.edu/dbpp/~board/hs-pathwaysacademies/post/arthur-a-benjamin-health-professions identifies Arthur A. Benjamin Health Professions High School.
- https://shermanoaksces.lausd.org/ identifies SOCES as Sherman Oaks Center for Enriched Studies.
- https://www.cityofangelsschool.org/apps/pages/index.jsp?pREC_ID=903173&type=d&uREC_ID=252582 identifies City of Angels as an independent-study school.
- https://www.cde.ca.gov/sdprofile/details.aspx?cds=19647330124503 identifies Diego Rivera Green Design STEAM Academy.
- https://sd.cde.ca.gov/schooldirectory/details?cdscode=19647330127795 identifies Contreras Learning Center-School of Social Justice.

The provided translator's pre-existing errors are preserved for the assignment analysis (including the Girls/Boys mismatch discussed in Q4e). The alias table reconciles UC labels; it does not claim to repair the translator's CDE identities. The original 1232-row public test is unchanged. A passing row count alone cannot establish that every translator mapping is correct.
