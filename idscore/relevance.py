"""Subjective human-relevance ordering of PUMF quasi-identifiers.

Unlike statistical importance (entropy / cardinality), this captures how
relevant each attribute is to *identifying an actual person* — the kind of
thing that comes up in a normal conversation or a healthcare / administrative
intake.  Core demographics (age, gender, marital status), where someone lives,
income, family makeup, ethnicity / origin / religion, occupation and education
rank high.  Technical housing details (rooms, period of construction, mortgage),
commuting logistics, derived low-income flags and administrative reference-person
flags rank low.

Score range 0-100 (higher = more personally identifying / more likely to be
discussed).  Ties are broken by weighted entropy in :mod:`idscore.build_metadata`.
"""
from __future__ import annotations

RELEVANCE: dict[str, int] = {
    # --- Core demographics (always stated) ---------------------------------
    "AGEGRP": 100,   # age
    "GENDER": 98,    # gender
    "MARSTH": 92,    # marital status
    # --- Where you live ----------------------------------------------------
    "PR": 90,        # province of residence
    "CMA": 84,       # metro area
    # --- Income ------------------------------------------------------------
    "EFDECILE": 88,  # income decile
    # --- Household / family (incl. children) -------------------------------
    "CFSTAT": 86,    # living arrangements (alone, child, parent, ...)
    "CFSTRUCT": 85,  # family structure (couple/with children/one-parent)
    # --- Ethnicity / visible minority / Indigenous identity ----------------
    "VISMIN": 82,
    "ETHDER": 80,    # ethnic or cultural origin
    "RELIG": 78,     # religion
    "ABOID": 74,     # Indigenous identity
    "REGIND": 60,    # registered/treaty Indian
    "BFNMEMB": 58,   # First Nation / band membership
    # --- Immigration / birthplace / citizenship ----------------------------
    "IMMSTAT": 76,   # immigrant status
    "POB": 72,       # place of birth
    "CITIZEN": 70,   # citizenship status
    "GENSTAT": 64,   # generation status
    "AGEIMM": 56,    # age at immigration
    "YRIM": 55,      # year of immigration
    "CITOTH": 52,    # other citizenship
    "POBPAR1": 50,   # parent 1 birthplace
    "POBPAR2": 49,   # parent 2 birthplace
    # --- Occupation / work status ------------------------------------------
    "NOC21": 75,     # occupation
    "NAICS": 68,     # industry
    "LFACT": 66,     # labour force status (employed/unemployed)
    "COW": 54,       # class of worker
    # --- Education ---------------------------------------------------------
    "HDGREE": 73,    # highest degree
    "CIP2021": 65,   # field of study
    "SSGRAD": 48,    # secondary school certificate
    "ATTSCH": 46,    # currently attending school
    "LOCSTUD": 30,   # location of study
    "LOC_ST_RES": 28,
    # --- Language (primary) ------------------------------------------------
    "FOL": 62,       # first official language
    "KOL": 60,       # knowledge of official languages
    "MTNNO": 44,     # mother tongue (non-official)
    "MTNEN": 43,     # mother tongue English
    "MTNFR": 42,     # mother tongue French
    "NOL": 40,       # knowledge of non-official languages
    # --- Mobility / previous residence -------------------------------------
    "PR5": 45,       # province 5 yrs ago
    "PR1": 41,       # province 1 yr ago
    "MOB5": 36,      # moved in last 5 yrs
    "MOB1": 35,      # moved in last yr
    # --- Labour detail (hours/weeks/permanency) ----------------------------
    "WRKACT": 38,
    "HRSWRK": 34,
    "WKSWRK": 33,
    "FPTWK": 32,
    "JOBPERM": 31,
    "LSTWRK": 29,
    # --- Derived low-income / affordability indicators ---------------------
    "LOLIMA": 26,
    "LOLIMB": 25,
    "LICO_AT": 24,
    "LICO_BT": 23,
    "LOMBM_2018": 22,
    "STIR_GRP": 20,
    "HCORENEED_IND": 19,
    # --- Commuting logistics -----------------------------------------------
    "POWST": 18,
    "PWPR": 17,
    "MODE": 16,
    "DIST": 15,
    "PWDUR": 14,
    "PWLEAVE": 13,
    "PWOCC": 12,
    # --- Secondary language component flags (home/work) --------------------
    "HLMOSTNO": 11,
    "HLMOSTEN": 10,
    "HLMOSTFR": 10,
    "HLREGNO": 9,
    "HLREGEN": 9,
    "HLREGFR": 9,
    "LWMOSTEN": 9,
    "LWMOSTFR": 9,
    "LWMOSTNO": 9,
    "LWREGEN": 8,
    "LWREGFR": 8,
    "LWREGNO": 8,
    "LI_ELIG_OML_U18": 8,
    # --- Housing / dwelling characteristics (least personally relevant) ----
    "DTYPE": 7,      # structural type of dwelling
    "TENUR": 7,      # owner/renter
    "BUILT": 6,      # period of construction
    "ROOM": 6,       # number of rooms
    "BEDRM": 6,      # number of bedrooms
    "CONDO": 5,
    "FCOND": 5,      # condo fees
    "REPAIR": 5,     # dwelling condition
    "NOS": 5,        # housing suitability
    "SUBSIDY": 5,    # subsidized housing
    "PRESMORTG": 5,  # mortgage present
    "HHMAINP": 4,    # responsible for household payments
    "PRIHM": 4,      # primary household maintainer
    # --- Administrative reference-person flags -----------------------------
    "CF_RP": 3,
    "EF_RP": 3,
}

DEFAULT_RELEVANCE = 1

ORDERING_DESCRIPTION = (
    "by subjective human relevance to identifying a person "
    "(core demographics, location, income, family, origin, occupation and "
    "education first; housing, commuting and administrative fields last); "
    "ties broken by weighted Shannon entropy"
)


def relevance_of(field: str) -> int:
    return RELEVANCE.get(field, DEFAULT_RELEVANCE)
