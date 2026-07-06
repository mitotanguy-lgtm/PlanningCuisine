from ortools.sat.python import cp_model

from database import get_employees, connect
from rules import DAYS, SHIFTS, EMPLOYEE_RULES, TEAM_RULES, MIN_EMPLOYEES, MAX_EMPLOYEES


def get_week_requests(week=1):
    try:
        conn = connect()
        cur = conn.cursor()
        cur.execute("""
            SELECT employee, day, shift, request_type
            FROM requests
            WHERE week=?
        """, (week,))
        rows = cur.fetchall()
        conn.close()
        return rows
    except:
        return []


def generate_schedule(week=1):

    employees = get_employees()
    model = cp_model.CpModel()

    x = {}

    for e in employees:
        for d in DAYS:
            for s in SHIFTS:
                x[(e, d, s)] = model.NewBoolVar(f"{e}_{d}_{s}")

    # =============================
    # EFFECTIF PAR SERVICE
    # =============================

    for d in DAYS:
        for s in SHIFTS:
            model.Add(sum(x[(e, d, s)] for e in employees) >= MIN_EMPLOYEES)
            model.Add(sum(x[(e, d, s)] for e in employees) <= MAX_EMPLOYEES)

    # =============================
    # VARIABLES DE REPOS
    # =============================

    full_off = {}
    half_off = {}
    work_count = {}

    for e in employees:
        for d in DAYS:
            work_count[(e, d)] = model.NewIntVar(0, 2, f"work_count_{e}_{d}")
            model.Add(work_count[(e, d)] == sum(x[(e, d, s)] for s in SHIFTS))

            full_off[(e, d)] = model.NewBoolVar(f"full_off_{e}_{d}")
            half_off[(e, d)] = model.NewBoolVar(f"half_off_{e}_{d}")

            model.Add(work_count[(e, d)] == 0).OnlyEnforceIf(full_off[(e, d)])
            model.Add(work_count[(e, d)] >= 1).OnlyEnforceIf(full_off[(e, d)].Not())

            model.Add(work_count[(e, d)] == 1).OnlyEnforceIf(half_off[(e, d)])
            model.Add(work_count[(e, d)] != 1).OnlyEnforceIf(half_off[(e, d)].Not())

    # =============================
    # REGLES FIXES EMPLOYES
    # =============================

    for e in employees:
        if e not in EMPLOYEE_RULES:
            continue

        rules = EMPLOYEE_RULES[e]

        for day, shift in rules["forced_off"]:
            if day in DAYS and shift in SHIFTS:
                model.Add(x[(e, day, shift)] == 0)

    # =============================
    # 2 JOURS COMPLETS CONSECUTIFS
    # + DEMI-JOURNEES
    # =============================

    for e in employees:
        if e not in EMPLOYEE_RULES:
            continue

        rules = EMPLOYEE_RULES[e]
        days_off = rules["days_off"]
        half_days_off = rules["half_days_off"]

        # Kevin et Fabien ont déjà leurs repos principaux imposés
        if e not in ["Kevin", "Fabien"]:

            model.Add(sum(full_off[(e, d)] for d in DAYS) == days_off)

            starts = []

            for i in range(len(DAYS) - 1):
                b = model.NewBoolVar(f"consecutive_off_{e}_{i}")

                model.Add(full_off[(e, DAYS[i])] == 1).OnlyEnforceIf(b)
                model.Add(full_off[(e, DAYS[i + 1])] == 1).OnlyEnforceIf(b)

                starts.append(b)

            model.Add(sum(starts) >= 1)

        # Demi-journées
        model.Add(sum(half_off[(e, d)] for d in DAYS) == half_days_off)

    # =============================
    # REGLE ZINO + FABIEN => KEVIN
    # =============================

    if TEAM_RULES.get("zino_fabien_requires_kevin", False):
        if "Zino" in employees and "Fabien" in employees and "Kevin" in employees:
            for d in DAYS:
                for s in SHIFTS:
                    model.Add(
                        x[("Zino", d, s)] + x[("Fabien", d, s)]
                        <= 1 + x[("Kevin", d, s)]
                    )

    # =============================
    # KEVIN OU FABIEN PRESENT
    # =============================

    if "Kevin" in employees and "Fabien" in employees:
        for d in DAYS:
            for s in SHIFTS:
                model.Add(x[("Kevin", d, s)] + x[("Fabien", d, s)] >= 1)

    # =============================
    # DEMANDES HEBDOMADAIRES
    # =============================

    for employee, day, shift, request_type in get_week_requests(week):

        if employee not in employees:
            continue

        if day not in DAYS:
            continue

        if shift not in SHIFTS:
            continue

        if request_type == "OFF":
            model.Add(x[(employee, day, shift)] == 0)

        if request_type == "ON":
            model.Add(x[(employee, day, shift)] == 1)

    # =============================
    # EQUILIBRAGE
    # =============================

    total_services = {}

    for e in employees:
        total_services[e] = model.NewIntVar(0, 14, f"total_{e}")
        model.Add(
            total_services[e] ==
            sum(x[(e, d, s)] for d in DAYS for s in SHIFTS)
        )

    max_services = model.NewIntVar(0, 14, "max_services")
    min_services = model.NewIntVar(0, 14, "min_services")

    model.AddMaxEquality(max_services, [total_services[e] for e in employees])
    model.AddMinEquality(min_services, [total_services[e] for e in employees])

    model.Minimize(max_services - min_services)

    # =============================
    # SOLVER
    # =============================

    solver = cp_model.CpSolver()
    solver.parameters.max_time_in_seconds = 10

    status = solver.Solve(model)

    if status not in [cp_model.OPTIMAL, cp_model.FEASIBLE]:
        return "Aucun planning possible avec ces règles."

    # =============================
    # AFFICHAGE
    # =============================

    result = ""

    for d in DAYS:
        result += f"\n{d}\n"

        for s in SHIFTS:
            service = []

            for e in employees:
                if solver.Value(x[(e, d, s)]) == 1:
                    service.append(e)

            result += f"{s} : {', '.join(service)}\n"

    result += "\n\nSTATISTIQUES\n"

    for e in employees:
        result += f"{e} : {solver.Value(total_services[e])} services\n"

    return result