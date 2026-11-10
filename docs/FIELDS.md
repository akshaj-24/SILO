# SILO Score — PUMF Field Documentation

**Dataset:** 2021 Census Hierarchical PUMF (StatCan 98M0001X)  
**Records:** 361,915  
**Fields:** 90 of 90 (ordered by subjective human relevance to identifying a person (core demographics, location, income, family, origin, occupation and education first; housing, commuting and administrative fields last); ties broken by weighted Shannon entropy)

## Field index (most → least identifying)

| Rank | Field | Label | Topic | Categories | Entropy (bits) |
|-----:|-------|-------|-------|-----------:|---------------:|
| 1 | `AGEGRP` | Age | General | 14 | 3.733 |
| 2 | `GENDER` | Gender of person (binary) | General | 3 | 1.124 |
| 3 | `MARSTH` | Marital status (de facto) | General | 5 | 1.848 |
| 4 | `PR` | Province or territory of current residence (2021) | General | 11 | 2.491 |
| 5 | `EFDECILE` | Income: National economic family after-tax income decile for all persons | Income | 11 | 3.324 |
| 6 | `CFSTAT` | Household living arrangements of person | General | 9 | 2.695 |
| 7 | `CFSTRUCT` | Census family structure | General | 5 | 1.908 |
| 8 | `CMA` | Census metropolitan area or census agglomeration of current residence (2021) | General | 6 | 1.899 |
| 9 | `VISMIN` | Visible minority | General | 3 | 0.990 |
| 10 | `ETHDER` | Ethnic or cultural origin: Aggregated responses | Ethnic or cultural origin | 9 | 2.684 |
| 11 | `RELIG` | Religion: Aggregated responses | Religion | 10 | 2.330 |
| 12 | `IMMSTAT` | Immigration: Immigrant status | Immigration | 4 | 1.067 |
| 13 | `NOC21` | Labour: Broad Occupational Category (based on the National Occupational Classification [NOC] 2021 version 1.0) | Labour | 12 | 2.720 |
| 14 | `ABOID` | Indigenous: Indigenous identity - Detailed | Indigenous | 6 | 0.352 |
| 15 | `HDGREE` | Education: Highest certificate, diploma or degree | Education | 10 | 3.068 |
| 16 | `POB` | Place of birth of person | General | 6 | 1.421 |
| 17 | `CITIZEN` | Citizenship: Citizenship status and type – Summary | Citizenship | 4 | 1.177 |
| 18 | `NAICS` | Labour: Industry sectors (based on the North American Industry Classification System [NAICS] Canada 2017 version 3.0) | Labour | 13 | 2.898 |
| 19 | `LFACT` | Labour: Labour force status - Detailed | Labour | 15 | 2.430 |
| 20 | `CIP2021` | Education: Major field of study, primary groupings (based on CIP Canada 2021) | Education | 14 | 3.061 |
| 21 | `GENSTAT` | Generation status: Detailed | Generation status | 5 | 1.764 |
| 22 | `FOL` | Language: First official language spoken | Language | 5 | 0.984 |
| 23 | `KOL` | Language: Knowledge of official languages | Language | 5 | 1.352 |
| 24 | `REGIND` | Indigenous: Registered or Treaty Indian status | Indigenous | 2 | 0.155 |
| 25 | `BFNMEMB` | Indigenous: Membership in a First Nation or Indian band | Indigenous | 2 | 0.148 |
| 26 | `AGEIMM` | Immigration: Age at Immigration | Immigration | 14 | 1.627 |
| 27 | `YRIM` | Immigration: Year of immigration | Immigration | 9 | 1.523 |
| 28 | `COW` | Labour: Class of worker | Labour | 6 | 1.558 |
| 29 | `CITOTH` | Citizenship: Other country of citizenship | Citizenship | 6 | 1.196 |
| 30 | `POBPAR1` | Place of birth of parent 1 | General | 6 | 1.680 |
| 31 | `POBPAR2` | Place of birth of parent 2 | General | 6 | 1.863 |
| 32 | `SSGRAD` | Education: Secondary (high) school diploma or equivalency certificate | Education | 11 | 3.070 |
| 33 | `ATTSCH` | Education: School attendance | Education | 4 | 1.472 |
| 34 | `PR5` | Mobility 5: Province or territory of residence 5 years ago (2016) | Mobility 5 | 12 | 2.714 |
| 35 | `MTNNO` | Language: Mother Tongue – First write-in component | Language | 11 | 1.617 |
| 36 | `MTNEN` | Language: Mother tongue – English component | Language | 2 | 0.979 |
| 37 | `MTNFR` | Language: Mother tongue – French component | Language | 2 | 0.738 |
| 38 | `PR1` | Mobility 1: Province or territory of residence 1 year ago (2020) | Mobility 1 | 12 | 2.627 |
| 39 | `NOL` | Language: Knowledge of non-official languages - First write-in component | Language | 12 | 1.819 |
| 40 | `WRKACT` | Labour: Work activity during the reference year | Labour | 13 | 2.904 |
| 41 | `MOB5` | Mobility 5: Mobility Status - Place of residence 5 years ago (2016) | Mobility 5 | 7 | 1.968 |
| 42 | `MOB1` | Mobility 1: Mobility Status - Place of residence 1 year ago (2020) | Mobility 1 | 7 | 0.884 |
| 43 | `HRSWRK` | Labour: Hours worked for pay or in self-employment | Labour | 12 | 2.609 |
| 44 | `WKSWRK` | Labour: Weeks worked during the reference year | Labour | 8 | 2.213 |
| 45 | `FPTWK` | Labour: Full-time or part-time weeks worked in 2020 | Labour | 3 | 1.395 |
| 46 | `JOBPERM` | Labour: Job permanency | Labour | 5 | 1.810 |
| 47 | `LOCSTUD` | Education: Location of study | Education | 14 | 2.419 |
| 48 | `LSTWRK` | Labour: When last worked for pay or in self-employment | Labour | 5 | 1.882 |
| 49 | `LOC_ST_RES` | Education: Location of study compared with province or territory of residence - Summary | Education | 5 | 1.613 |
| 50 | `LOLIMA` | Income: Low-income status based on LIM-AT | Income | 3 | 0.505 |
| 51 | `LOLIMB` | Income: Low-income status based on LIM-BT | Income | 3 | 0.592 |
| 52 | `LICO_AT` | Income: Low-income status based on LICO-AT | Income | 4 | 0.329 |
| 53 | `LICO_BT` | Income: Low-income status based on LICO-BT | Income | 4 | 0.426 |
| 54 | `LOMBM_2018` | Income: Low-income status based on 2018-base MBM | Income | 3 | 0.417 |
| 55 | `STIR_GRP` | Shelter-cost-to-income ratio, groups | General | 3 | 0.699 |
| 56 | `HCORENEED_IND` | Housing core need indicator | General | 3 | 0.607 |
| 57 | `POWST` | Commuting: Place of work status | Commuting | 9 | 2.145 |
| 58 | `PWPR` | Commuting: Place of work province | Commuting | 13 | 2.110 |
| 59 | `MODE` | Commuting: Main mode of commuting | Commuting | 8 | 1.389 |
| 60 | `DIST` | Commuting: Distance (straight-line) from home to work | Commuting | 9 | 1.719 |
| 61 | `PWDUR` | Commuting: Commuting duration | Commuting | 7 | 1.792 |
| 62 | `PWLEAVE` | Commuting: Time leaving for work | Commuting | 7 | 1.828 |
| 63 | `PWOCC` | Commuting: Commuting vehicle occupancy | Commuting | 4 | 1.030 |
| 64 | `HLMOSTNO` | Language: Language spoken most often at home - First write-in component | Language | 11 | 1.292 |
| 65 | `HLMOSTEN` | Language: Language spoken most often at home - English component | Language | 2 | 0.907 |
| 66 | `HLMOSTFR` | Language: Language spoken most often at home - French component | Language | 2 | 0.728 |
| 67 | `LWMOSTFR` | Language: Language used most often at work - French component | Language | 3 | 1.407 |
| 68 | `LWMOSTEN` | Language: Language used most often at work - English component | Language | 3 | 1.407 |
| 69 | `LWMOSTNO` | Language: Language used most often at work - First write-in component | Language | 3 | 1.074 |
| 70 | `HLREGNO` | Language: Other language(s) spoken regularly at home - First write-in component | Language | 2 | 0.396 |
| 71 | `HLREGEN` | Language: Other language(s) spoken regularly at home - English component | Language | 2 | 0.343 |
| 72 | `HLREGFR` | Language: Other language(s) spoken regularly at home - French component | Language | 2 | 0.153 |
| 73 | `LWREGEN` | Language: Other language(s) used regularly at work - English component | Language | 3 | 1.138 |
| 74 | `LWREGFR` | Language: Other language(s) used regularly at work - French component | Language | 3 | 1.098 |
| 75 | `LWREGNO` | Language: Other language(s) used regularly at work - First write-in component | Language | 3 | 1.070 |
| 76 | `LI_ELIG_OML_U18` | Language: Eligibility for instruction in the minority official language | Language | 3 | 0.868 |
| 77 | `DTYPE` | Structural type of dwelling | General | 4 | 1.360 |
| 78 | `TENUR` | Tenure | General | 3 | 0.862 |
| 79 | `BUILT` | Period of construction | General | 12 | 3.400 |
| 80 | `ROOM` | Rooms | General | 11 | 3.226 |
| 81 | `BEDRM` | Bedrooms | General | 7 | 2.189 |
| 82 | `PRESMORTG` | Mortgage, presence of | General | 4 | 1.516 |
| 83 | `REPAIR` | Dwelling condition | General | 3 | 1.126 |
| 84 | `SUBSIDY` | Subsidized housing | General | 4 | 1.018 |
| 85 | `CONDO` | Condominium status | General | 3 | 0.534 |
| 86 | `NOS` | Housing suitability | General | 2 | 0.455 |
| 87 | `HHMAINP` | Person responsible for household payments | General | 3 | 1.295 |
| 88 | `PRIHM` | Primary household maintainer | General | 2 | 0.979 |
| 89 | `CF_RP` | Census family reference person | General | 3 | 1.456 |
| 90 | `EF_RP` | Economic family reference person | General | 3 | 1.411 |

## Field code tables

### 1. AGEGRP — Age

*Topic: General · Categories: 14 · Entropy: 3.733 bits*

| Code | Description |
|-----:|-------------|
| 1 | 0 to 9 years |
| 2 | 10 to 14 years |
| 3 | 15 to 19 years |
| 4 | 20 to 24 years |
| 5 | 25 to 29 years |
| 6 | 30 to 34 years |
| 7 | 35 to 39 years |
| 8 | 40 to 44 years |
| 9 | 45 to 49 years |
| 10 | 50 to 54 years |
| 11 | 55 to 64 years |
| 12 | 65 to 74 years |
| 13 | 75 years and over |
| 88 | Not available |

### 2. GENDER — Gender of person (binary)

*Topic: General · Categories: 3 · Entropy: 1.124 bits*

| Code | Description |
|-----:|-------------|
| 1 | Woman+ |
| 2 | Man+ |
| 8 | Not available |

### 3. MARSTH — Marital status (de facto)

*Topic: General · Categories: 5 · Entropy: 1.848 bits*

| Code | Description |
|-----:|-------------|
| 1 | Never married (not living common law) |
| 2 | Married |
| 3 | Living common law |
| 4 | Separated, divorced or widowed (not living common law) |
| 8 | Not available |

### 4. PR — Province or territory of current residence (2021)

*Topic: General · Categories: 11 · Entropy: 2.491 bits*

| Code | Description |
|-----:|-------------|
| 10 | Newfoundland and Labrador |
| 11 | Prince Edward Island |
| 12 | Nova Scotia |
| 13 | New Brunswick |
| 24 | Quebec |
| 35 | Ontario |
| 46 | Manitoba |
| 47 | Saskatchewan |
| 48 | Alberta |
| 59 | British Columbia |
| 70 | Northern Canada |

### 5. EFDECILE — Income: National economic family after-tax income decile for all persons

*Topic: Income · Reference guide: *Income Reference Guide* · Categories: 11 · Entropy: 3.324 bits*

| Code | Description |
|-----:|-------------|
| 1 | In bottom decile |
| 2 | In second decile |
| 3 | In third decile |
| 4 | In fourth decile |
| 5 | In fifth decile |
| 6 | In sixth decile |
| 7 | In seventh decile |
| 8 | In eighth decile |
| 9 | In ninth decile |
| 10 | In top decile |
| 88 | Not available |

### 6. CFSTAT — Household living arrangements of person

*Topic: General · Categories: 9 · Entropy: 2.695 bits*

| Code | Description |
|-----:|-------------|
| 1 | Married spouse or common-law partner without children |
| 2 | Married spouse or common-law partner with children |
| 3 | Parent in a one-parent family |
| 4 | Child of a couple |
| 5 | Child of a parent in a one-parent family |
| 6 | Person living alone |
| 7 | Person not in a census family, living with non-relatives only |
| 8 | Person not in a census family, living with relatives |
| 88 | Not available |

### 7. CFSTRUCT — Census family structure

*Topic: General · Categories: 5 · Entropy: 1.908 bits*

| Code | Description |
|-----:|-------------|
| 1 | Couple without children |
| 2 | Couple with children |
| 3 | One-parent family |
| 8 | Not available |
| 9 | Not applicable |

### 8. CMA — Census metropolitan area or census agglomeration of current residence (2021)

*Topic: General · Categories: 6 · Entropy: 1.899 bits*

| Code | Description |
|-----:|-------------|
| 462 | Montréal |
| 535 | Toronto |
| 825 | Calgary |
| 835 | Edmonton |
| 933 | Vancouver |
| 999 | Other census metropolitan areas, census agglomerations and other geographies |

### 9. VISMIN — Visible minority

*Topic: General · Categories: 3 · Entropy: 0.990 bits*

| Code | Description |
|-----:|-------------|
| 0 | Not a visible minority |
| 1 | Visible minority |
| 8 | Not available |

### 10. ETHDER — Ethnic or cultural origin: Aggregated responses

*Topic: Ethnic or cultural origin · Reference guide: *Ethnic or Cultural Origin Reference Guide* · Categories: 9 · Entropy: 2.684 bits*

| Code | Description |
|-----:|-------------|
| 1 | North American Indigenous origins |
| 2 | Other North American origins |
| 3 | British Isles origins |
| 4 | French origins |
| 5 | Other European origins |
| 6 | Asian origins |
| 7 | Other single origins |
| 8 | Multiple ethnic or cultural origins |
| 88 | Not available |

### 11. RELIG — Religion: Aggregated responses

*Topic: Religion · Reference guide: *Religion Reference Guide* · Categories: 10 · Entropy: 2.330 bits*

| Code | Description |
|-----:|-------------|
| 1 | Buddhist |
| 2 | Catholic |
| 3 | Other Christian |
| 4 | Hindu |
| 5 | Jewish |
| 6 | Muslim |
| 7 | Sikh |
| 8 | Other religions and spiritual traditions |
| 9 | No religion and secular perspectives |
| 88 | Not available |

### 12. IMMSTAT — Immigration: Immigrant status

*Topic: Immigration · Reference guide: *Place of Birth, Generation Status, Citizenship and Immigration Reference Guide* · Categories: 4 · Entropy: 1.067 bits*

| Code | Description |
|-----:|-------------|
| 1 | Non-immigrants |
| 2 | Immigrants |
| 3 | Non-permanent residents |
| 8 | Not available |

### 13. NOC21 — Labour: Broad Occupational Category (based on the National Occupational Classification [NOC] 2021 version 1.0)

*Topic: Labour · Reference guide: *Labour Reference Guide* · Categories: 12 · Entropy: 2.720 bits*

| Code | Description |
|-----:|-------------|
| 1 | 0 Legislative and senior management occupations |
| 2 | 1 Business, finance and administration occupations |
| 3 | 2 Natural and applied sciences and related occupations |
| 4 | 3 Health occupations |
| 5 | 4 Occupations in education, law and social, community and government services |
| 6 | 5 Occupations in art, culture, recreation and sport |
| 7 | 6 Sales and service occupations |
| 8 | 7 Trades, transport and equipment operators and related occupations |
| 9 | 8 Natural resources, agriculture and related production occupations |
| 10 | 9 Occupations in manufacturing and utilities |
| 88 | Not available |
| 99 | Not Applicable |

### 14. ABOID — Indigenous: Indigenous identity - Detailed

*Topic: Indigenous · Reference guide: *Indigenous Peoples Reference Guide* · Categories: 6 · Entropy: 0.352 bits*

| Code | Description |
|-----:|-------------|
| 1 | First Nations (North American Indian) |
| 2 | Métis |
| 3 | Inuk(Inuit) |
| 4 | Multiple Indigenous responses |
| 5 | Indigenous responses not included elsewhere |
| 6 | Non-Indigenous identity |

### 15. HDGREE — Education: Highest certificate, diploma or degree

*Topic: Education · Reference guide: *Education Reference Guide* · Categories: 10 · Entropy: 3.068 bits*

| Code | Description |
|-----:|-------------|
| 1 | No certificate, diploma or degree |
| 2 | High (secondary) school diploma or equivalency certificate |
| 3 | Non-apprenticeship trades certificate or diploma |
| 4 | Apprenticeship certificate |
| 5 | College, CEGEP or other non-university certificate or diploma |
| 6 | University certificate or diploma below bachelor level |
| 7 | Bachelor's degree |
| 8 | University certificate, diploma or degree above bachelor level |
| 88 | Not available |
| 99 | Not applicable |

### 16. POB — Place of birth of person

*Topic: General · Categories: 6 · Entropy: 1.421 bits*

| Code | Description |
|-----:|-------------|
| 1 | Canada |
| 2 | United States of America |
| 3 | Europe |
| 4 | Asia |
| 5 | Other |
| 8 | Not available |

### 17. CITIZEN — Citizenship: Citizenship status and type – Summary

*Topic: Citizenship · Reference guide: *Place of Birth, Generation Status, Citizenship and Immigration Reference Guide* · Categories: 4 · Entropy: 1.177 bits*

| Code | Description |
|-----:|-------------|
| 1 | Canadian citizens by birth |
| 2 | Canadian citizens by naturalization |
| 3 | Not a Canadian citizen |
| 8 | Not available |

### 18. NAICS — Labour: Industry sectors (based on the North American Industry Classification System [NAICS] Canada 2017 version 3.0)

*Topic: Labour · Reference guide: *Labour Reference Guide* · Categories: 13 · Entropy: 2.898 bits*

| Code | Description |
|-----:|-------------|
| 1 | Agriculture and other resource based industries |
| 2 | Construction |
| 3 | Manufacturing |
| 4 | Wholesale trade |
| 5 | Retail trade |
| 6 | Finance and real estate |
| 7 | Health care and social assistance |
| 8 | Educational services |
| 9 | Business services |
| 10 | Public administration |
| 11 | Other services |
| 88 | Not available |
| 99 | Not applicable |

### 19. LFACT — Labour: Labour force status - Detailed

*Topic: Labour · Reference guide: *Labour Reference Guide* · Categories: 15 · Entropy: 2.430 bits*

| Code | Description |
|-----:|-------------|
| 1 | Employed - Worked in reference week  |
| 2 | Employed - Absent in reference week |
| 3 | Unemployed - Temporary layoff - Did not look for work |
| 4 | Unemployed - Temporary layoff - Looked for full-time work |
| 5 | Unemployed - Temporary layoff - Looked for part-time work |
| 6 | Unemployed - New job - Did not look for work |
| 7 | Unemployed - New job - Looked for full-time work |
| 8 | Unemployed - New job - Looked for part-time work |
| 9 | Unemployed - Looked for full-time work |
| 10 | Unemployed - Looked for part-time work |
| 11 | Not in the labour force - Last worked in 2021 |
| 12 | Not in the labour force - Last worked in 2020 |
| 13 | Not in the labour force - Last worked before 2020 |
| 14 | Not in the labour force - Never worked |
| 99 | Not applicable |

### 20. CIP2021 — Education: Major field of study, primary groupings (based on CIP Canada 2021)

*Topic: Education · Reference guide: *Education Reference Guide* · Categories: 14 · Entropy: 3.061 bits*

| Code | Description |
|-----:|-------------|
| 1 | 01 Education |
| 2 | 02 Visual and performing arts, and communications technologies |
| 3 | 03 Humanities |
| 4 | 04 Social and behavioural sciences and law |
| 5 | 05 Business, management and public administration |
| 6 | 06 Physical and life sciences and technologies |
| 7 | 07 Mathematics, computer and information sciences |
| 8 | 08 Architecture, engineering, and related trades |
| 9 | 09 Agriculture, natural resources and conservation |
| 10 | 10 Health and related fields |
| 11 | 11 Personal, protective and transportation services |
| 12 | 12 Other |
| 13 | No postsecondary certificate, diploma or degree |
| 88 | Not available |
| 99 | Not applicable |

### 21. GENSTAT — Generation status: Detailed

*Topic: Generation status · Reference guide: *Place of Birth, Generation Status, Citizenship and Immigration Reference Guide* · Categories: 5 · Entropy: 1.764 bits*

| Code | Description |
|-----:|-------------|
| 1 | First generation |
| 2 | Second generation - All parents born outside Canada |
| 3 | Second generation - One parent born in Canada and one parent born outside Canada |
| 4 | Third generation or more |
| 8 | Not available |

### 22. FOL — Language: First official language spoken

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 5 · Entropy: 0.984 bits*

| Code | Description |
|-----:|-------------|
| 1 | English |
| 2 | French |
| 3 | English and French |
| 4 | Neither English nor French |
| 8 | Not available |

### 23. KOL — Language: Knowledge of official languages

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 5 · Entropy: 1.352 bits*

| Code | Description |
|-----:|-------------|
| 1 | English only |
| 2 | French only |
| 3 | English and French |
| 4 | Neither English nor French |
| 8 | Not available |

### 24. REGIND — Indigenous: Registered or Treaty Indian status

*Topic: Indigenous · Reference guide: *Indigenous Peoples Reference Guide* · Categories: 2 · Entropy: 0.155 bits*

| Code | Description |
|-----:|-------------|
| 0 | Not a Registered or Treaty Indian |
| 1 | Registered or Treaty Indian |

### 25. BFNMEMB — Indigenous: Membership in a First Nation or Indian band

*Topic: Indigenous · Reference guide: *Indigenous Peoples Reference Guide* · Categories: 2 · Entropy: 0.148 bits*

| Code | Description |
|-----:|-------------|
| 0 | Not a member of a First Nation or Indian band |
| 1 | Member of a First Nation or Indian band |

### 26. AGEIMM — Immigration: Age at Immigration

*Topic: Immigration · Reference guide: *Place of Birth, Generation Status, Citizenship and Immigration Reference Guide* · Categories: 14 · Entropy: 1.627 bits*

| Code | Description |
|-----:|-------------|
| 1 | 0 to 9 years |
| 2 | 10 to 14 years |
| 3 | 15 to 19 years |
| 4 | 20 to 24 years |
| 5 | 25 to 29 years |
| 6 | 30 to 34 years |
| 7 | 35 to 39 years |
| 8 | 40 to 44 years |
| 9 | 45 to 49 years |
| 10 | 50 to 54 years |
| 11 | 55 to 64 years |
| 12 | 65 years and over |
| 88 | Not available |
| 99 | Not applicable |

### 27. YRIM — Immigration: Year of immigration

*Topic: Immigration · Reference guide: *Place of Birth, Generation Status, Citizenship and Immigration Reference Guide* · Categories: 9 · Entropy: 1.523 bits*

| Code | Description |
|-----:|-------------|
| 1 | Before 1980 |
| 2 | 1980 to 1990 |
| 3 | 1991 to 2000 |
| 4 | 2001 to 2005 |
| 5 | 2006 to 2010 |
| 6 | 2011 to 2015 |
| 7 | 2016 to 2021 |
| 8 | Not available |
| 9 | Not applicable |

### 28. COW — Labour: Class of worker

*Topic: Labour · Reference guide: *Labour Reference Guide* · Categories: 6 · Entropy: 1.558 bits*

| Code | Description |
|-----:|-------------|
| 1 | Employee |
| 2 | Self-employed, without paid help |
| 3 | Self-employed, with paid help |
| 4 | Unpaid family worker |
| 8 | Not available |
| 9 | Not applicable |

### 29. CITOTH — Citizenship: Other country of citizenship

*Topic: Citizenship · Reference guide: *Place of Birth, Generation Status, Citizenship and Immigration Reference Guide* · Categories: 6 · Entropy: 1.196 bits*

| Code | Description |
|-----:|-------------|
| 1 | United States of America |
| 2 | Europe |
| 3 | Asia |
| 4 | Other single and multiple citizenships other than Canadian |
| 5 | No other country of citizenship |
| 8 | Not available |

### 30. POBPAR1 — Place of birth of parent 1

*Topic: General · Categories: 6 · Entropy: 1.680 bits*

| Code | Description |
|-----:|-------------|
| 1 | Canada |
| 2 | United States of America |
| 3 | Europe |
| 4 | Asia |
| 5 | Other |
| 8 | Not available |

### 31. POBPAR2 — Place of birth of parent 2

*Topic: General · Categories: 6 · Entropy: 1.863 bits*

| Code | Description |
|-----:|-------------|
| 1 | Canada |
| 2 | United States of America |
| 3 | Europe |
| 4 | Asia |
| 5 | Other |
| 8 | Not available |

### 32. SSGRAD — Education: Secondary (high) school diploma or equivalency certificate

*Topic: Education · Reference guide: *Education Reference Guide* · Categories: 11 · Entropy: 3.070 bits*

| Code | Description |
|-----:|-------------|
| 1 | No high school diploma or equivalency certificate, no postsecondary certificate, diploma or degree |
| 2 | No high school diploma or equivalency certificate, with apprenticeship or trades certificate or diploma |
| 3 | No high school diploma or equivalency certificate, with college, CEGEP or other non-university certificate or diploma |
| 4 | With high school diploma or equivalency certificate, no postsecondary certificate, diploma or degree |
| 5 | With high school diploma or equivalency certificate, with apprenticeship or trades certificate or diploma |
| 6 | With high school diploma or equivalency certificate, with college, CEGEP or other non-university certificate or diploma |
| 7 | With high school diploma or equivalency certificate, with university certificate or diploma below bachelor level |
| 8 | With high school diploma or equivalency certificate, with bachelor's degree |
| 9 | With high school diploma or equivalency certificate, with university certificate, diploma or degree above bachelor level |
| 88 | Not available |
| 99 | Not applicable |

### 33. ATTSCH — Education: School attendance

*Topic: Education · Reference guide: *Education Reference Guide* · Categories: 4 · Entropy: 1.472 bits*

| Code | Description |
|-----:|-------------|
| 0 | Did not attend school |
| 1 | Attended school |
| 8 | Not available |
| 9 | Not applicable |

### 34. PR5 — Mobility 5: Province or territory of residence 5 years ago (2016)

*Topic: Mobility 5 · Reference guide: *Mobility and Migration Reference Guide* · Categories: 12 · Entropy: 2.714 bits*

| Code | Description |
|-----:|-------------|
| 10 | Newfoundland and Labrador |
| 11 | Prince Edward Island |
| 12 | Nova Scotia |
| 13 | New Brunswick |
| 24 | Quebec |
| 35 | Ontario |
| 46 | Manitoba |
| 47 | Saskatchewan |
| 48 | Alberta |
| 59 | British Columbia |
| 70 | Northern Canada |
| 99 | Not applicable |

### 35. MTNNO — Language: Mother Tongue – First write-in component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 11 · Entropy: 1.617 bits*

| Code | Description |
|-----:|-------------|
| 1 | No non-official language |
| 2 | Chinese languages |
| 3 | Spanish |
| 4 | Italian |
| 5 | German |
| 6 | Arabic |
| 7 | Punjabi (Panjabi) |
| 8 | Tagalog (Pilipino, Filipino) |
| 9 | Portuguese |
| 10 | All other single languages |
| 88 | Not available |

### 36. MTNEN — Language: Mother tongue – English component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 2 · Entropy: 0.979 bits*

| Code | Description |
|-----:|-------------|
| 0 | False - Respondent did not report English as mother tongue |
| 1 | True - Respondent reported English as mother tongue |

### 37. MTNFR — Language: Mother tongue – French component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 2 · Entropy: 0.738 bits*

| Code | Description |
|-----:|-------------|
| 0 | False - Respondent did not report French as mother tongue |
| 1 | True - Respondent reported French as mother tongue |

### 38. PR1 — Mobility 1: Province or territory of residence 1 year ago (2020)

*Topic: Mobility 1 · Reference guide: *Mobility and Migration Reference Guide* · Categories: 12 · Entropy: 2.627 bits*

| Code | Description |
|-----:|-------------|
| 10 | Newfoundland and Labrador |
| 11 | Prince Edward Island |
| 12 | Nova Scotia |
| 13 | New Brunswick |
| 24 | Quebec |
| 35 | Ontario |
| 46 | Manitoba |
| 47 | Saskatchewan |
| 48 | Alberta |
| 59 | British Columbia |
| 70 | Northern Canada |
| 88 | Not available |

### 39. NOL — Language: Knowledge of non-official languages - First write-in component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 12 · Entropy: 1.819 bits*

| Code | Description |
|-----:|-------------|
| 1 | No non-official language |
| 2 | Chinese languages |
| 3 | Spanish |
| 4 | Italian |
| 5 | German |
| 6 | Arabic |
| 7 | Punjabi (Panjabi) |
| 8 | Tagalog (Pilipino, Filipino) |
| 9 | Portuguese |
| 10 | All other single languages |
| 11 | Respondents with multiples non-official languages |
| 88 | Not available |

### 40. WRKACT — Labour: Work activity during the reference year

*Topic: Labour · Reference guide: *Labour Reference Guide* · Categories: 13 · Entropy: 2.904 bits*

| Code | Description |
|-----:|-------------|
| 1 | Worked before 2020 or never worked |
| 2 | Worked in 2021 only |
| 3 | Worked 1 to 13 weeks full time |
| 4 | Worked 1 to 13 weeks part time |
| 5 | Worked 14 to 26 weeks full time |
| 6 | Worked 14 to 26 weeks part time |
| 7 | Worked 27 to 39 weeks full time |
| 8 | Worked 27 to 39 weeks part time |
| 9 | Worked 40 to 48 weeks full time |
| 10 | Worked 40 to 48 weeks part time |
| 11 | Worked 49 to 52 weeks full time |
| 12 | Worked 49 to 52 weeks part time |
| 99 | Not applicable |

### 41. MOB5 — Mobility 5: Mobility Status - Place of residence 5 years ago (2016)

*Topic: Mobility 5 · Reference guide: *Mobility and Migration Reference Guide* · Categories: 7 · Entropy: 1.968 bits*

| Code | Description |
|-----:|-------------|
| 1 | Non-movers |
| 2 | Non-migrants |
| 3 | Different CSD, same census division |
| 4 | Different CD, same province |
| 5 | Interprovincial migrants |
| 6 | External migrants |
| 9 | Not applicable |

### 42. MOB1 — Mobility 1: Mobility Status - Place of residence 1 year ago (2020)

*Topic: Mobility 1 · Reference guide: *Mobility and Migration Reference Guide* · Categories: 7 · Entropy: 0.884 bits*

| Code | Description |
|-----:|-------------|
| 1 | Non-movers |
| 2 | Non-migrants |
| 3 | Different CSD, same census division |
| 4 | Different CD, same province |
| 5 | Interprovincial migrants |
| 6 | External migrants |
| 8 | Not available |

### 43. HRSWRK — Labour: Hours worked for pay or in self-employment

*Topic: Labour · Reference guide: *Labour Reference Guide* · Categories: 12 · Entropy: 2.609 bits*

| Code | Description |
|-----:|-------------|
| 0 | No hours of work |
| 1 | 1 to 9 hours of work |
| 2 | 10 to 19 hours of work |
| 3 | 20 to 29 hours of work |
| 4 | 30 to 37 hours of work |
| 5 | 38 to 40 hours of work |
| 6 | 41 to 49 hours of work |
| 7 | 50 to 59 hours of work |
| 8 | 60 to 69 hours of work |
| 9 | 70 to 79 hours of work |
| 10 | 80 hours or more of work |
| 99 | Not applicable |

### 44. WKSWRK — Labour: Weeks worked during the reference year

*Topic: Labour · Reference guide: *Labour Reference Guide* · Categories: 8 · Entropy: 2.213 bits*

| Code | Description |
|-----:|-------------|
| 0 | None - worked in 2021 only |
| 1 | 1 to 9 weeks in 2020 |
| 2 | 10 to 19 weeks in 2020 |
| 3 | 20 to 29 weeks in 2020 |
| 4 | 30 to 39 weeks in 2020 |
| 5 | 40 to 48 weeks in 2020 |
| 6 | 49 to 52 weeks in 2020 |
| 9 | Not applicable |

### 45. FPTWK — Labour: Full-time or part-time weeks worked in 2020

*Topic: Labour · Reference guide: *Labour Reference Guide* · Categories: 3 · Entropy: 1.395 bits*

| Code | Description |
|-----:|-------------|
| 1 | Worked mainly full-time weeks in 2020 |
| 2 | Worked mainly part-time weeks in 2020 |
| 9 | Not applicable |

### 46. JOBPERM — Labour: Job permanency

*Topic: Labour · Reference guide: *Labour Reference Guide* · Categories: 5 · Entropy: 1.810 bits*

| Code | Description |
|-----:|-------------|
| 1 | Other employment - unpaid, self employed |
| 2 | Employee - Permanent position |
| 3 | Employee - Fixed term (1 year or more) / Casual, seasonal or short-term position (less than 1 year) |
| 8 | Not available |
| 9 | Not applicable |

### 47. LOCSTUD — Education: Location of study

*Topic: Education · Reference guide: *Education Reference Guide* · Categories: 14 · Entropy: 2.419 bits*

| Code | Description |
|-----:|-------------|
| 1 | Atlantic |
| 2 | Quebec |
| 3 | Ontario |
| 4 | Prairies |
| 5 | British Columbia |
| 6 | Northern Canada |
| 7 | United States of America |
| 8 | Other Americas |
| 9 | Europe |
| 10 | Eastern Asia |
| 11 | Southeast and Southern Asia |
| 12 | Other countries and regions |
| 88 | Not available |
| 99 | Not applicable |

### 48. LSTWRK — Labour: When last worked for pay or in self-employment

*Topic: Labour · Reference guide: *Labour Reference Guide* · Categories: 5 · Entropy: 1.882 bits*

| Code | Description |
|-----:|-------------|
| 1 | Last worked before 2020 |
| 2 | Last worked in 2020 |
| 3 | Last worked in 2021 |
| 4 | Never worked |
| 9 | Not applicable |

### 49. LOC_ST_RES — Education: Location of study compared with province or territory of residence - Summary

*Topic: Education · Reference guide: *Education Reference Guide* · Categories: 5 · Entropy: 1.613 bits*

| Code | Description |
|-----:|-------------|
| 1 | Same as province or territory of residence |
| 2 | Different than province or territory of residence |
| 3 | Outside Canada |
| 8 | Not available |
| 9 | Not applicable |

### 50. LOLIMA — Income: Low-income status based on LIM-AT

*Topic: Income · Reference guide: *Income Reference Guide* · Categories: 3 · Entropy: 0.505 bits*

| Code | Description |
|-----:|-------------|
| 0 | Not in low income |
| 1 | In low income |
| 8 | Not available |

### 51. LOLIMB — Income: Low-income status based on LIM-BT

*Topic: Income · Reference guide: *Income Reference Guide* · Categories: 3 · Entropy: 0.592 bits*

| Code | Description |
|-----:|-------------|
| 0 | Not in low income |
| 1 | In low income |
| 8 | Not available |

### 52. LICO_AT — Income: Low-income status based on LICO-AT

*Topic: Income · Reference guide: *Income Reference Guide* · Categories: 4 · Entropy: 0.329 bits*

| Code | Description |
|-----:|-------------|
| 0 | Not in low income |
| 1 | In low income |
| 8 | Not available |
| 9 | Not applicable |

### 53. LICO_BT — Income: Low-income status based on LICO-BT

*Topic: Income · Reference guide: *Income Reference Guide* · Categories: 4 · Entropy: 0.426 bits*

| Code | Description |
|-----:|-------------|
| 0 | Not in low income |
| 1 | In low income |
| 8 | Not available |
| 9 | Not applicable |

### 54. LOMBM_2018 — Income: Low-income status based on 2018-base MBM

*Topic: Income · Reference guide: *Income Reference Guide* · Categories: 3 · Entropy: 0.417 bits*

| Code | Description |
|-----:|-------------|
| 0 | Not in poverty |
| 1 | In poverty |
| 8 | Not available |

### 55. STIR_GRP — Shelter-cost-to-income ratio, groups

*Topic: General · Categories: 3 · Entropy: 0.699 bits*

| Code | Description |
|-----:|-------------|
| 0 | Less than 30% |
| 1 | 30% or more |
| 9 | Not applicable |

### 56. HCORENEED_IND — Housing core need indicator

*Topic: General · Categories: 3 · Entropy: 0.607 bits*

| Code | Description |
|-----:|-------------|
| 0 | Not in core need |
| 100 | In core need |
| 888 | Not available |

### 57. POWST — Commuting: Place of work status

*Topic: Commuting · Reference guide: *Commuting Reference Guide* · Categories: 9 · Entropy: 2.145 bits*

| Code | Description |
|-----:|-------------|
| 1 | Worked at home |
| 2 | No fixed workplace |
| 3 | Worked outside Canada |
| 4 | Worked in census subdivision (municipality) of residence |
| 5 | Worked in a different census subdivision (municipality) within the census division (county) of residence |
| 6 | Worked in a different census division (county) |
| 7 | Worked in a different province or territory |
| 8 | Not available |
| 9 | Not applicable |

### 58. PWPR — Commuting: Place of work province

*Topic: Commuting · Reference guide: *Commuting Reference Guide* · Categories: 13 · Entropy: 2.110 bits*

| Code | Description |
|-----:|-------------|
| 10 | Newfoundland and Labrador |
| 11 | Prince Edward Island |
| 12 | Nova Scotia |
| 13 | New Brunswick |
| 24 | Quebec |
| 35 | Ontario |
| 46 | Manitoba |
| 47 | Saskatchewan |
| 48 | Alberta |
| 59 | British Columbia |
| 70 | Northern Canada |
| 88 | Not available |
| 99 | Not applicable |

### 59. MODE — Commuting: Main mode of commuting

*Topic: Commuting · Reference guide: *Commuting Reference Guide* · Categories: 8 · Entropy: 1.389 bits*

| Code | Description |
|-----:|-------------|
| 1 | Bicycle |
| 2 | Car, truck or van - as a driver |
| 3 | Motorcycle, scooter or moped |
| 4 | Other method |
| 5 | Car, truck or van - as a passenger |
| 6 | Public transit |
| 7 | Walked |
| 9 | Not applicable |

### 60. DIST — Commuting: Distance (straight-line) from home to work

*Topic: Commuting · Reference guide: *Commuting Reference Guide* · Categories: 9 · Entropy: 1.719 bits*

| Code | Description |
|-----:|-------------|
| 1 | Less than 5 km |
| 2 | 5 to 9.9 km |
| 3 | 10 to 14.9 km |
| 4 | 15 to 19.9 km |
| 5 | 20 to 24.9 km |
| 6 | 25 to 29.9 km |
| 7 | Greater or equal to 30 km |
| 8 | Not available |
| 9 | Not applicable |

### 61. PWDUR — Commuting: Commuting duration

*Topic: Commuting · Reference guide: *Commuting Reference Guide* · Categories: 7 · Entropy: 1.792 bits*

| Code | Description |
|-----:|-------------|
| 1 | Less than 15 minutes |
| 2 | Between 15 and 29 minutes |
| 3 | Between 30 and 44 minutes |
| 4 | Between 45 and 59 minutes |
| 5 | 60 minutes and over |
| 8 | Not available |
| 9 | Not applicable |

### 62. PWLEAVE — Commuting: Time leaving for work

*Topic: Commuting · Reference guide: *Commuting Reference Guide* · Categories: 7 · Entropy: 1.828 bits*

| Code | Description |
|-----:|-------------|
| 1 | 5:00 a.m. to 5:59 a.m. |
| 2 | 6:00 a.m. to 6:59 a.m. |
| 3 | 7:00 a.m. to 7:59 a.m. |
| 4 | 8:00 a.m. to 8:59 a.m. |
| 5 | 9:00 a.m. to 3:59 p.m. |
| 6 | 4:00 p.m. to 4:59 a.m. |
| 9 | Not applicable |

### 63. PWOCC — Commuting: Commuting vehicle occupancy

*Topic: Commuting · Reference guide: *Commuting Reference Guide* · Categories: 4 · Entropy: 1.030 bits*

| Code | Description |
|-----:|-------------|
| 1 | 1 worker |
| 2 | 2 workers |
| 3 | 3 or more workers |
| 9 | Not applicable |

### 64. HLMOSTNO — Language: Language spoken most often at home - First write-in component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 11 · Entropy: 1.292 bits*

| Code | Description |
|-----:|-------------|
| 1 | No non-official language |
| 2 | Chinese languages |
| 3 | Spanish |
| 4 | Italian |
| 5 | German |
| 6 | Arabic |
| 7 | Punjabi (Panjabi) |
| 8 | Tagalog (Pilipino, Filipino) |
| 9 | Portuguese |
| 10 | All other languages |
| 88 | Not available |

### 65. HLMOSTEN — Language: Language spoken most often at home - English component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 2 · Entropy: 0.907 bits*

| Code | Description |
|-----:|-------------|
| 0 | False - Respondent did not report English as the language spoken most often at home |
| 1 | True - Respondent reported English as the language spoken most often at home |

### 66. HLMOSTFR — Language: Language spoken most often at home - French component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 2 · Entropy: 0.728 bits*

| Code | Description |
|-----:|-------------|
| 0 | False - Respondent did not report French as the language spoken most often at home |
| 1 | True - Respondent reported French as the language spoken most often at home |

### 67. LWMOSTFR — Language: Language used most often at work - French component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 3 · Entropy: 1.407 bits*

| Code | Description |
|-----:|-------------|
| 0 | False - Respondent did not report French as the language used most often at work |
| 1 | True - Respondent reported French as the language used most often at work |
| 9 | Not applicable |

### 68. LWMOSTEN — Language: Language used most often at work - English component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 3 · Entropy: 1.407 bits*

| Code | Description |
|-----:|-------------|
| 0 | False - Respondent did not report English as the language used most often at work |
| 1 | True - Respondent reported English as the language used most often at work |
| 9 | Not applicable |

### 69. LWMOSTNO — Language: Language used most often at work - First write-in component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 3 · Entropy: 1.074 bits*

| Code | Description |
|-----:|-------------|
| 0 | False - Respondent did not report a non-official language as the language used most often at work |
| 1 | True - Respondent reported a non-official language as the language used most often at work |
| 9 | Not applicable |

### 70. HLREGNO — Language: Other language(s) spoken regularly at home - First write-in component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 2 · Entropy: 0.396 bits*

| Code | Description |
|-----:|-------------|
| 0 | False - Respondent did not report a non-official language as the language spoken at home on a regular basis |
| 1 | True - Respondent reported a non-official language as the language spoken at home on a regular basis |

### 71. HLREGEN — Language: Other language(s) spoken regularly at home - English component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 2 · Entropy: 0.343 bits*

| Code | Description |
|-----:|-------------|
| 0 | False - Respondent did not report English as the other language spoken at home on a regular basis |
| 1 | True - Respondent reported English as the other language spoken at home on a regular basis |

### 72. HLREGFR — Language: Other language(s) spoken regularly at home - French component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 2 · Entropy: 0.153 bits*

| Code | Description |
|-----:|-------------|
| 0 | False - Respondent did not report French as the other language spoken at home on a regular basis |
| 1 | True - Respondent reported French as the other language spoken at home on a regular basis |

### 73. LWREGEN — Language: Other language(s) used regularly at work - English component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 3 · Entropy: 1.138 bits*

| Code | Description |
|-----:|-------------|
| 0 | False - Respondent did not report English as the other language used at work on a regular basis |
| 1 | True - Respondent reported English as the other language used at work on a regular basis |
| 9 | Not applicable |

### 74. LWREGFR — Language: Other language(s) used regularly at work - French component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 3 · Entropy: 1.098 bits*

| Code | Description |
|-----:|-------------|
| 0 | False - Respondent did not report French as the other language used at work on a regular basis |
| 1 | True - Respondent reported French as the other language used at work on a regular basis |
| 9 | Not applicable |

### 75. LWREGNO — Language: Other language(s) used regularly at work - First write-in component

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 3 · Entropy: 1.070 bits*

| Code | Description |
|-----:|-------------|
| 0 | False - Respondent did not report a non-official language as the language used on a regular basis at work |
| 1 | True - Respondent reported a non-official language as the language used on a regular basis at work |
| 9 | Not applicable |

### 76. LI_ELIG_OML_U18 — Language: Eligibility for instruction in the minority official language

*Topic: Language · Reference guide: *Languages Reference Guide* · Categories: 3 · Entropy: 0.868 bits*

| Code | Description |
|-----:|-------------|
| 0 | Child not eligible |
| 1 | Eligible child |
| 9 | Not applicable |

### 77. DTYPE — Structural type of dwelling

*Topic: General · Categories: 4 · Entropy: 1.360 bits*

| Code | Description |
|-----:|-------------|
| 1 | Single-detached house |
| 2 | Apartment |
| 3 | Other dwelling |
| 8 | Not available |

### 78. TENUR — Tenure

*Topic: General · Categories: 3 · Entropy: 0.862 bits*

| Code | Description |
|-----:|-------------|
| 1 | Owner |
| 2 | Renter; or Dwelling provided by the local government, First Nation or Indian band |
| 8 | Not available |

### 79. BUILT — Period of construction

*Topic: General · Categories: 12 · Entropy: 3.400 bits*

| Code | Description |
|-----:|-------------|
| 1 | 1945 or before |
| 2 | 1946 to 1960 |
| 3 | 1961 to 1970 |
| 4 | 1971 to 1980 |
| 5 | 1981 to 1990 |
| 6 | 1991 to 1995 |
| 7 | 1996 to 2000 |
| 8 | 2001 to 2005 |
| 9 | 2006 to 2010 |
| 10 | 2011 to 2015 |
| 11 | 2016 to 2021 |
| 88 | Not available |

### 80. ROOM — Rooms

*Topic: General · Categories: 11 · Entropy: 3.226 bits*

| Code | Description |
|-----:|-------------|
| 1 | 1 room |
| 2 | 2 rooms |
| 3 | 3 rooms |
| 4 | 4 rooms |
| 5 | 5 rooms |
| 6 | 6 rooms |
| 7 | 7 rooms |
| 8 | 8 rooms |
| 9 | 9 rooms |
| 10 | 10 rooms |
| 11 | 11 rooms or more |

### 81. BEDRM — Bedrooms

*Topic: General · Categories: 7 · Entropy: 2.189 bits*

| Code | Description |
|-----:|-------------|
| 0 | No bedroom |
| 1 | 1 bedroom |
| 2 | 2 bedrooms |
| 3 | 3 bedrooms |
| 4 | 4 bedrooms |
| 5 | 5 bedrooms or more |
| 8 | Not available |

### 82. PRESMORTG — Mortgage, presence of

*Topic: General · Categories: 4 · Entropy: 1.516 bits*

| Code | Description |
|-----:|-------------|
| 0 | Without mortgage |
| 1 | With mortgage |
| 8 | Not available |
| 9 | Not applicable |

### 83. REPAIR — Dwelling condition

*Topic: General · Categories: 3 · Entropy: 1.126 bits*

| Code | Description |
|-----:|-------------|
| 1 | Regular maintenance needed |
| 2 | Minor repairs are needed |
| 3 | Major repairs needed |

### 84. SUBSIDY — Subsidized housing

*Topic: General · Categories: 4 · Entropy: 1.018 bits*

| Code | Description |
|-----:|-------------|
| 0 | Not subsidized |
| 1 | Subsidized |
| 8 | Not available |
| 9 | Not applicable |

### 85. CONDO — Condominium status

*Topic: General · Categories: 3 · Entropy: 0.534 bits*

| Code | Description |
|-----:|-------------|
| 0 | Not condominium |
| 1 | Condominium |
| 8 | Not available |

### 86. NOS — Housing suitability

*Topic: General · Categories: 2 · Entropy: 0.455 bits*

| Code | Description |
|-----:|-------------|
| 0 | Not suitable |
| 1 | Suitable |

### 87. HHMAINP — Person responsible for household payments

*Topic: General · Categories: 3 · Entropy: 1.295 bits*

| Code | Description |
|-----:|-------------|
| 0 | Person is not responsible for household payments |
| 1 | Person is responsible for household payments |
| 9 | Not applicable |

### 88. PRIHM — Primary household maintainer

*Topic: General · Categories: 2 · Entropy: 0.979 bits*

| Code | Description |
|-----:|-------------|
| 0 | Person is not primary household maintainer |
| 1 | Person is primary household maintainer |

### 89. CF_RP — Census family reference person

*Topic: General · Categories: 3 · Entropy: 1.456 bits*

| Code | Description |
|-----:|-------------|
| 1 | Census family reference person |
| 2 | Other census family member |
| 3 | Person not in a census family |

### 90. EF_RP — Economic family reference person

*Topic: General · Categories: 3 · Entropy: 1.411 bits*

| Code | Description |
|-----:|-------------|
| 1 | Economic family reference person |
| 2 | Economic family member other than the reference person |
| 3 | Person not in an economic family |

