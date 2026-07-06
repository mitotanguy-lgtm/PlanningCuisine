# rules.py

DAYS = [
    "Lundi",
    "Mardi",
    "Mercredi",
    "Jeudi",
    "Vendredi",
    "Samedi",
    "Dimanche"
]

SHIFTS = [
    "Midi",
    "Soir"
]

MIN_EMPLOYEES = 4
MAX_EMPLOYEES = 6


# ===================================================
# REGLES FIXES DES EMPLOYES
# ===================================================

EMPLOYEE_RULES = {

    "Kevin": {
        "forced_off": [
            ("Vendredi", "Soir"),
            ("Samedi", "Midi"),
            ("Samedi", "Soir"),
            ("Dimanche", "Midi"),
            ("Dimanche", "Soir"),
        ],
        "days_off": 2,
        "half_days_off": 1
    },

    "Fabien": {
        "forced_off": [
            ("Lundi", "Midi"),
            ("Lundi", "Soir"),
            ("Mardi", "Midi"),
            ("Mardi", "Soir"),
        ],
        "days_off": 2,
        "half_days_off": 1
    },

    "Neb": {
        "forced_off": [],
        "days_off": 2,
        "half_days_off": 0
    },

    "Stephane": {
        "forced_off": [],
        "days_off": 2,
        "half_days_off": 2
    },

    "Jennifer": {
        "forced_off": [],
        "days_off": 2,
        "half_days_off": 1
    },

    "Mattheo": {
        "forced_off": [],
        "days_off": 2,
        "half_days_off": 1
    },

    "Mimi": {
        "forced_off": [],
        "days_off": 2,
        "half_days_off": 1
    },

    "Zino": {
        "forced_off": [],
        "days_off": 2,
        "half_days_off": 1
    }
}


# ===================================================
# REGLES ENTRE EMPLOYES
# ===================================================

TEAM_RULES = {

    # Zino peut travailler avec Fabien
    # uniquement si Kevin est présent
    "zino_fabien_requires_kevin": True,

}


# ===================================================
# OBJECTIF D'EQUILIBRE
# ===================================================

BALANCE_SERVICES = True
