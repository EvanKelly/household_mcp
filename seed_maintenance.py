"""One-time script to seed household maintenance tasks from JSON."""
import sqlite3
import uuid
from datetime import datetime, timezone

DB_PATH = "/Users/evankelly/task_tracker/household_mcp/household.db"

def tid():
    return str(uuid.uuid4())[:8]

def now():
    return datetime.now(timezone.utc).isoformat()

# (title, cadence_value, cadence_unit, notes, next_due)
TASKS = [
    # Washing Machine
    ("Clean washing machine drum (cleaner cycle)",  1, "months", None, None),
    ("Wipe washing machine door gasket",            1, "months", None, None),
    ("Clean washing machine detergent drawer",      1, "months", None, None),
    ("Check washing machine hoses for cracks",     12, "months", None, None),

    # Dryer
    ("Vacuum dryer duct/vent hose",                 1, "months", None, None),
    ("Professional dryer vent cleaning",           12, "months", None, None),
    ("Check dryer exterior vent cap for blockage", 12, "months", None, None),

    # Refrigerator
    ("Vacuum refrigerator condenser coils",         6, "months", None, None),
    ("Replace refrigerator water filter",           6, "months", None, None),
    ("Clean refrigerator door gaskets",             3, "months", None, None),
    ("Check and level refrigerator",               12, "months", None, None),

    # HVAC
    ("Replace HVAC air filter",                     5, "months", None, None),
    ("Professional HVAC tune-up",                   6, "months", None, None),
    ("Clean HVAC vents and registers",              3, "months", None, None),
    ("Check HVAC refrigerant lines and thermostat",12, "months", None, None),

    # Water Softener
    ("Check and refill water softener salt",        1, "months", None, None),
    ("Check water softener for salt bridges",       1, "months", None, None),
    ("Clean water softener brine tank",            12, "months", None, None),
    ("Test water hardness",                        12, "months", None, None),

    # Gas Stove
    ("Clean gas stove burner grates and caps",      1, "months", None, None),
    ("Wipe gas stove drip pans and surface",        1, "months", None, None),
    ("Check gas stove burner ignitors",             1, "months", None, None),
    ("Inspect gas stove connections",              12, "months", None, None),

    # Electric Oven
    ("Run oven self-clean cycle",                   3, "months", None, None),
    ("Clean oven door gasket",                      3, "months", None, None),
    ("Check oven heating element",                 12, "months", None, None),

    # Hardwood Floors
    ("Sweep/dust mop hardwood floors",              1, "weeks",  None, None),
    ("Damp mop hardwood floors",                    1, "months", None, None),
    ("Inspect hardwood floors for scratches/gaps",  3, "months", None, None),

    # Garage Doors
    ("Lubricate garage door springs, rollers, hinges", 6, "months", None, None),
    ("Test garage door auto-reverse safety",        1, "months", None, None),
    ("Check and tighten garage door hardware",      3, "months", None, None),
    ("Inspect garage door weatherstripping",       12, "months", None, None),

    # Lawn Mower (spring next year — season prep already past for 2026)
    ("Change lawn mower oil and air filter",       12, "months", "Start of mowing season", "2027-04-01"),
    ("Sharpen/replace lawn mower blade",           12, "months", "Start of mowing season", "2027-04-01"),
    ("Replace lawn mower spark plug",              12, "months", "Start of mowing season", "2027-04-01"),
    ("Drain lawn mower fuel before winter",        12, "months", None, "2026-11-01"),

    # Lawn
    ("Fertilize lawn",                              6, "months", "Spring and fall", "2026-09-01"),
    ("Aerate lawn",                                12, "months", None, "2026-10-01"),
    ("Overseed thin lawn areas",                   12, "months", None, "2026-10-01"),

    # Gas Fireplace
    ("Professional gas fireplace cleaning/inspection", 12, "months", None, "2026-09-01"),
    ("Check gas fireplace pilot light and ignition",    3, "months", None, None),
    ("Inspect gas fireplace venting and connections",  12, "months", None, None),

    # Fellow Ode Coffee Grinder
    ("Fellow Ode full burr cleaning",               1, "months", "~every 3-5 lbs of coffee", None),
    ("Wipe Fellow Ode hopper and chute",            1, "weeks",  None, None),

    # Traeger
    ("Vacuum Traeger interior",                     1, "months", None, None),
    ("Season Traeger grates",                       3, "months", None, None),

    # Weber Gas Grill
    ("Clean Weber grease trap",                     1, "months", None, None),
    ("Check Weber burners for clogs",               1, "months", None, None),
    ("Weber full deep clean",                      12, "months", None, None),

    # Composter
    ("Turn compost tumbler",                        3, "days",   "Aim for 2-3x per week", None),
    ("Check compost moisture level",                1, "weeks",  None, None),

    # In-Ground Sprinklers
    ("Inspect sprinkler heads for clogs/damage",   12, "months", None, "2027-04-01"),
    ("Test each sprinkler zone and adjust aim",    12, "months", None, "2027-04-01"),
    ("Winterize sprinklers / blow out lines",      12, "months", None, "2026-10-01"),
    ("Check sprinkler backflow preventer",         12, "months", None, "2027-04-01"),
]

conn = sqlite3.connect(DB_PATH)
created = now()
for title, cv, cu, notes, next_due in TASKS:
    conn.execute(
        "INSERT INTO tasks (id, title, cadence_value, cadence_unit, notes, sort_order, next_due, created_at) "
        "VALUES (?, ?, ?, ?, ?, 0, ?, ?)",
        (tid(), title, cv, cu, notes, next_due, created),
    )
conn.commit()
conn.close()
print(f"Inserted {len(TASKS)} tasks.")
