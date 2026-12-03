# Multi-Branch Campus Pharmacy Inventory, Dispensing and Reporting System

**Course:** CSC2105 – Object-Oriented Programming Using Python
**Institution:** Uganda Christian University (Faculty of Engineering, Design and Technology)
**Programme:** BSc Data Science, Year 2 Semester 1 – Advent 2026 project-based examination
**Repository:** <https://github.com/mordzkc/OOPExamProject.git>

A desktop application for a campus pharmacy with more than one dispensing point (for example
*Main Campus* and a *Satellite Clinic*). It models medicines, per-branch stock, multi-line
prescriptions and dispensing as an object-oriented Python system, stores everything in SQLite and
offers a `tkinter` interface for day-to-day work.

> **Privacy.** Every patient (`PT-0001`…), prescriber (`DR-1001`…) and staff (`ST-01`) identifier in
> this repository is **fictional**. No real patient or prescriber data is stored anywhere.

---

## 1. What the system does

| Capability | Where it lives |
|---|---|
| Register medicines (unique code, positive price, reorder level ≥ 0, category) | *Medicines* tab |
| Register branches | **+ Branch** button in the top bar |
| Receive stock per branch (never negative, capacity-checked) | *Stock* tab |
| Create multi-line prescriptions (fictional patient id, optional prescriber code) | *Prescriptions* tab |
| Dispense atomically (all lines + status change in one SQLite transaction) | *Prescriptions* tab |
| Cancel a pending prescription | *Prescriptions* tab |
| Low-stock report (quantity ≤ reorder level) with `LOW` / `CRITICAL` severity and suggested order | *Low Stock* tab |

### Domain rules enforced

* Medicine code is unique; unit price must be a positive number; reorder level is a whole number ≥ 0.
* Stock is held **per branch**; quantity can never go below zero or above the branch capacity (default 1000).
* **Controlled** and **narcotic** medicines may only be dispensed when the prescriber code is on the
  simulated allow-list (table `prescribers`). A non-empty string is not enough. Per-line caps: 30 (controlled), 10 (narcotic).
* Dispensing is **atomic**: if any line fails (e.g. oversell) everything rolls back and the prescription stays `pending`.
* Prescription status moves only `pending → dispensed` or `pending → cancelled`. A dispensed or cancelled prescription can never be dispensed again.

### Object-oriented design in one paragraph

`Medicine` is an abstract base class with validated properties. `OrdinaryMedicine`,
`ControlledMedicine` and `NarcoticMedicine` (a subclass of `ControlledMedicine`) **override**
`validate_dispense()`. `DispensingService` calls that single method for every prescription line and
never asks what type the medicine is – this is **polymorphism**. State that carries a rule
(`StockItem.quantity`, `Prescription.status`, `Medicine.unit_price`) is private and reachable only through
properties and guarded methods (**encapsulation**).

---

## 2. Repository structure

```text
OOPExamProject/
├── README.md                          <- this file
├── .gitignore                         (ignores *.db and __pycache__)
├── Milestone_1/                       Design package (no code)
│   ├── MileStone_1_DesignPackage.pdf  requirements, UML, invariants, schema outline, screen list
│   ├── Campus_Pharmacy_UML_fixed.drawio
│   ├── WorkFlowDiagram.drawio         dispensing workflow
│   └── requirements_list.txt          FR-01…FR-17, NFR-01…NFR-08
└── Milestone_2_3/                     Implementation, GUI and tests  <- run everything from here
    ├── main.py                        application entry point (tkinter)
    ├── demo_m2.py                     console demo of the rules (Milestone 2 live check)
    ├── requirements.txt               dependency list (standard library only)
    ├── pharmacy/
    │   ├── config.py                  DB path, capacity, per-line caps, patient-id pattern
    │   ├── bootstrap.py               build_services(db): wires repositories and services
    │   ├── domain/                    business rules - imports no tkinter, no SQL
    │   │   ├── medicine.py            Medicine (ABC) + Ordinary / Controlled / Narcotic
    │   │   ├── stock.py               StockItem (never negative, capacity-checked)
    │   │   ├── prescription.py        Prescription, PrescriptionLine, PrescriptionStatus
    │   │   ├── allowlist.py           PrescriberAllowList
    │   │   ├── lowstock.py            severity + suggested reorder
    │   │   ├── services.py            Medicine / Branch / Stock / Prescription / Dispensing services
    │   │   ├── branch.py  exceptions.py  audit.py  transfer.py
    │   ├── persistence/
    │   │   ├── schema.sql             CREATE TABLE statements (with CHECK constraints)
    │   │   ├── seed.sql               fictional sample data (safe to run twice)
    │   │   ├── database.py            connection + transaction() context manager
    │   │   ├── repositories.py        row <-> object mapping
    │   │   └── init_db.py             command-line database creator
    │   └── ui/
    │       ├── app.py                 MainWindow: top bar, notebook, status strip
    │       ├── theme.py               centralised ttk "clam" theme and card helper
    │       ├── medicine_frame.py  stock_frame.py  prescription_frame.py  lowstock_frame.py
    │       └── validators.py          text -> value conversion for Entry widgets
    └── tests/                         unittest suite (domain, persistence, GUI)
```

The database file `Milestone_2_3/pharmacy.db` is created on first use and is intentionally git-ignored;
`schema.sql` and `seed.sql` are the source of truth.

---

## 3. Prerequisites

| Requirement | Detail |
|---|---|
| **Python** | **3.10 or newer** (the UI theme uses `str \| None` type syntax) |
| **tkinter** | Bundled with the python.org installers for Windows and macOS. On Linux: `sudo apt install python3-tk` (Debian/Ubuntu) or `sudo dnf install python3-tkinter` (Fedora) |
| **sqlite3** | Part of the Python standard library |
| **Third-party packages** | **None.** Standard library only – `pip install` is not needed |

Check your setup:

```bash
python --version            # 3.10+  (use python3 / py -3 if python is not found)
python -c "import tkinter, sqlite3; print('tkinter and sqlite3 are available')"
```

---

## 4. Step-by-step: database → sample data → GUI → tests

All commands are run from the **`Milestone_2_3`** folder. On macOS/Linux use `python3` if `python` is not defined; on Windows `py -3` also works.

```bash
git clone https://github.com/mordzkc/OOPExamProject.git
cd OOPExamProject/Milestone_2_3
```

### Step 1 – Create the SQLite database (schema only)

```bash
python -m pharmacy.persistence.init_db
```

Runs `pharmacy/persistence/schema.sql` and creates `Milestone_2_3/pharmacy.db`. Safe to repeat
(`CREATE TABLE IF NOT EXISTS`).

### Step 2 – Load the privacy-safe sample data

```bash
python -m pharmacy.persistence.init_db --seed            # create tables + load seed.sql
python -m pharmacy.persistence.init_db --reset --seed    # delete the file first: clean demo state
```

Expected output: `Database ready at …/pharmacy.db (seeded)`.

### Step 3 – Launch the tkinter desktop application

```bash
python main.py
```

`main.py` also creates the schema and loads the seed data automatically **on first run** (when the
`branches` table is empty), so Steps 1–2 are optional for a first launch. Data persists between runs.

### Step 4 – Run the automated test suite (`unittest`)

```bash
python -m unittest -v                                   # everything (50 tests; needs a display for the 13 GUI tests)
```

Without a display (SSH, CI, some containers) run the logic tests and the GUI tests separately:

```bash
# 37 domain + persistence tests – no display needed
python -m unittest -v tests.test_medicine tests.test_dispensing tests.test_persistence \
                      tests.test_stock_and_prescription tests.test_extensions_domain

# 13 GUI tests – on headless Linux use a virtual display
xvfb-run -a python -m unittest -v tests.test_ui
```

Tests use an in-memory database (or a temp file), so they never touch your `pharmacy.db`.

### Optional – console demo of the rules

```bash
python -m pharmacy.persistence.init_db --reset --seed
python demo_m2.py
```

Expected: registrations with price `0` and a duplicate code are rejected; prescription #1 and #2 dispense;
#1 again is rejected (already dispensed); #3 is rejected (prescriber `DR-9999` not on the allow-list);
#4 is rejected (oversell, only 35 in stock). Re-seed with `--reset --seed` afterwards, because the demo changes stock.

---

## 5. Sample (seed) data – all fictional

| Table | Rows |
|---|---|
| `branches` | `B01` Main Campus · `B02` Satellite Clinic |
| `medicines` | `PCM500` Paracetamol 500mg (ordinary, 300 UGX, reorder 50) · `AMX250` Amoxicillin 250mg (800, 40) · `ORS001` ORS sachet (500, 30) · `DZP005` Diazepam 5mg (controlled, 1200, 20) · `TRM050` Tramadol 50mg (controlled, 1500, 20) · `MOR010` Morphine 10mg (narcotic, 3000, 10) |
| `stock` B01 | PCM500 200 · AMX250 35 *(low)* · ORS001 100 · DZP005 15 *(low)* · MOR010 4 *(critical)* |
| `stock` B02 | PCM500 40 *(low)* · TRM050 25 |
| `prescribers` (allow-list) | `DR-1001` Dr Test One · `DR-1002` Dr Test Two (`DR-9999` is deliberately **not** listed) |
| `prescriptions` | #1 `PT-0001` ordinary lines · #2 `PT-0002` Diazepam with `DR-1001` · #3 `PT-0003` Diazepam with unlisted `DR-9999` · #4 `PT-0004` Amoxicillin ×100 (more than stock) |

### Quick manual demo script (≈ 3 minutes)

1. **Prescriptions** tab → select **#1** → *Dispense selected* → green status; stock drops (PCM500 190, ORS001 95).
2. Select **#1** again → *Dispense selected* → **red** "already dispensed" (rejection 1).
3. Select **#4** → *Dispense selected* → "Only 35 in stock, 100 requested" and it stays pending (rejection 2: oversell, rolled back).
4. Select **#3** → *Dispense selected* → "Prescriber 'DR-9999' is not authorised…" (rejection 3: controlled medicine).
5. **Medicines** tab → code `BAD1`, price `0` → *Register* → "Unit price must be a positive number" (rejection 4: invalid price).
6. Select **#2** → dispense (authorised prescriber succeeds). Open **Low Stock** to see `CRITICAL` / `LOW` rows and suggested orders.

---

## 6. User-interface notes

* **Top bar:** application title (left); `ACTIVE BRANCH`, `+ Branch` and `STAFF ID` (right). The active branch is visible on every screen.
* **Status strip:** green for successful actions, red for rule rejections (each rejection also opens a dialog).
* **Tables:** numeric columns right-aligned; amber rows for `CONTROLLED`/`LOW`, red rows for `NARCOTIC`/`CRITICAL`.
* **Keyboard:** `Enter` submits the register, receive-stock and add-line forms. The *Medicines* tab has a live filter (code, name, category).
* **Theme:** `pharmacy/ui/theme.py` – `ttk` *clam* theme, off-white canvas `#F8FAFC`, white cards `#FFFFFF`, hairline borders `#E2E8F0`, slate text `#0F172A`, teal accent `#0F766E`.

---

## 7. Current scope and known limitations

* **Implemented:** every Milestone 2–3 requirement (FR-01 to FR-14, NFR-01 to NFR-07 in `Milestone_1/requirements_list.txt`).
* **Designed extensions, not yet wired in:** audit log (FR-15, screen S-06), atomic stock transfer between branches (FR-16, screen S-07) and price history (FR-17). The value classes `AuditEntry` and `StockTransfer` exist and are unit-tested, but there are no database tables, services or screens for them yet.
* Single operator, single computer, single SQLite file; no login or passwords; no billing.
* Stock-per-branch capacity is a single default (1000) rather than a per-medicine setting.

---

## 8. Team and contributions (44 commits, 17 Nov – 2 Dec 2026)

| Member | Git handle | Commits | Main contribution |
|---|---|---|---|
| Mordecai Corey Kwezi | `mordzkc` | 10 | Repository setup, READMEs, package-name standardisation, relationship fixes, `MedicineFrame` constructor fix |
| Grace Mercy Talwana | `gracetalwana` | 10 | Milestone 1 PDF, `bootstrap.py`/`config.py`, `theme.py`, `stock_frame.py`, validators |
| Shanice Daizy Akullu | `Shanice-Daizy` | 9 | Workflow diagram, SQLite schema/seed/repositories, first-run seeding, `MainWindow` and `LowStockFrame` |
| Namugga Daniella | `Namugga Daniella` | 7 | UML diagram, core domain classes and services, `main.py`, UI tests, `PrescriptionFrame` |
| Rowena Nankunda | `Rowena Nankunda` | 7 | Branch/allow-list/audit/exception/low-stock classes, unit tests, `MedicineFrame` and search |
| (local alias) | `mac` | 1 | Folder-name conflict clean-up (`.gitkeep`) |

Full commit evidence is in the final report, Appendix A.

---

## 9. Academic integrity

Group work for CSC2105. External references are cited in the report (IEEE). Any AI assistance used for
wording or debugging is declared in the report's *Declaration of AI assistance*.
