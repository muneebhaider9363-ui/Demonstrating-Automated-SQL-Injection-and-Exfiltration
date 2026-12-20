# Demonstrating-Automated-SQL-Injection-and-Exfiltration

> **Project Ghost: Local Data Exfiltration, Wiper Simulation & Defensive Analysis**

<div align="center">

[![Python](https://img.shields.io/badge/Language-Python_3-blue.svg)](https://www.python.org/)
[![SQLite3](https://img.shields.io/badge/Database-SQLite3-003B57.svg)](https://www.sqlite.org/)
[![PyInstaller](https://img.shields.io/badge/Packager-PyInstaller-yellow.svg)](https://pyinstaller.org/)
[![Security](https://img.shields.io/badge/Focus-Red_Team_%26_Defense-darkred.svg)](#)
[![Status](https://img.shields.io/badge/Scope-Academic_Lab-green.svg)](#)

*An academic proof-of-concept demonstrating how unencrypted local databases and spreadsheets are exposed to automated enumeration, exfiltration, and deletion behind a decoy update console.*

</div>

---

## Project Overview

**Project Ghost** examines a common security blind spot in standalone or offline workstations: assuming a lack of central network exposure equals safety. The repository pairs two Python scripts—a stealth harvesting variant and a destructive wiper variant—with a full evaluation of detection vectors, operational limits, and compensating controls.

### Key Highlights

- **Zero-Dependency Execution** - Built on the Python standard library (`sqlite3`, `urllib.request`, `ssl`, `os`) for portable lab runs.
- **Schema-Agnostic SQLite Discovery** - Queries `sqlite_master` at runtime to map local tables without hardcoding column names.
- **Directory Pruning & Prioritization** - Targets user-facing folders (`Desktop`, `Documents`, optional secondary drives) while skipping protected system directories.
- **Dual Risk Profiles** - Separates non-destructive data capture from post-exfiltration file removal.
- **Defensive Validation** - Documents telemetry signals, SmartScreen/EDR friction, and encryption-at-rest mitigations.

---

## Technical Architecture

### System Design Overview

```text
┌───────────────────┐     ┌────────────────────┐     ┌───────────────────┐
│ Decoy Console UI  │────▶│ Scanner & Pruning  │────▶│ Payload Builder   │
│ (Windows Update)  │     │ (.db/.sqlite/.csv) │     │ (sqlite_master)   │
└───────────────────┘     └────────────────────┘     └─────────┬─────────┘
                                                               │
                                         ┌─────────────────────┴─────────────────────┐
                                         ▼ (30% Checkpoint)                          ▼ (90% Checkpoint, Saboteur)
                              ┌─────────────────────┐                     ┌─────────────────────┐
                              │ JSON Egress Post    │                     │ Local File Removal  │
                              │ (Configured URL)    │                     │ (os.remove)         │
                              └─────────────────────┘                     └─────────────────────┘
```

### Variant Behavior Matrix

| Variant | Target Extensions | Checkpoint Actions | Intended Demonstration |
| :--- | :--- | :--- | :--- |
| **The Ghost** | `.db`, `.sqlite`, `.csv` | Extracts table rows and CSV samples; posts JSON at 30% | Stealthy local data harvesting |
| **The Saboteur** | `.db`, `.sqlite`, `.xlsx`, `.xls`, `.csv` | Posts JSON at 30%; deletes matched files at 90% | Post-exfiltration sabotage and downtime |

---

## Technology Stack

- **[Python 3](https://www.python.org/)** - Core scripting, file traversal, and HTTP transport
- **[SQLite3](https://www.sqlite.org/)** - Local relational database engine used for synthetic workstation records
- **[PyInstaller](https://pyinstaller.org/)** - Optional single-file executable packaging for isolated lab tests
- **[Webhook.site](https://webhook.site/)** - Ephemeral HTTP inspection endpoint for verifying JSON payloads in lab runs
- **Git / GitHub** - Version control and documentation hosting

---

## Repository Structure

```text
Demonstrating-Automated-SQL-Injection-and-Exfiltration/
├── README.md
├── ghost.py
├── saboteur.py
└── docs/
```

---

## Development Workflow

### 1. Configure Environment Variables

Avoid committing live endpoints or TLS bypasses into source files:

```bash
export GHOST_WEBHOOK_URL="https://webhook.site/your-lab-token"
export GHOST_ALLOW_INSECURE_SSL="0"
```

### 2. Run in an Isolated Lab

```bash
python3 ghost.py
```

### 3. Optional One-File Build

```bash
py -m PyInstaller --onefile --hidden-import=_socket --collect-all sqlite3 ghost.py
```

---

## Demonstration & Results

- **Deception Check** - Console progress output delayed operator interruption during simulated runs.
- **Exfiltration Check** - Endpoint logs confirmed dynamic schema capture and JSON delivery at the 30% mark.
- **Sabotage Check** - Post-run folder inspection confirmed removal of synthetic test files at the 90% mark in the Saboteur run.

---

## Limitations

- **File Locking** - Open handles in spreadsheet or database applications cause `PermissionError` skips.
- **Payload Caps** - Free webhook endpoints enforce size limits, requiring file-count caps (15 files), size limits (15 MB), and CSV truncation.
- **Heuristic Detection** - Unsigned single-file builds trigger antivirus and EDR alerts without isolated lab exclusions.

---

## Defensive Mitigations

- **Data-at-Rest Encryption** - Enforce full-disk encryption (BitLocker) and encrypted local databases (SQLCipher).
- **Execution Governance** - Apply application allowlisting (AppLocker/WDAC) and require trusted code signing.
- **Network & Query Hygiene** - Restrict outbound egress, keep TLS certificate validation enabled by default, and use parameterized queries.

---

## Future Enhancements

- **Chunked Uploads** - Split large exports into bounded segments to handle endpoint size ceilings.
- **Authenticated Telemetry** - Replace ad-hoc webhooks with authenticated lab collectors and structured audit logs.
- **Detection Benchmarking** - Test SIEM/EDR rules against simulated file-enumeration and deletion patterns.

---

## Security & Ethics

This project is strictly for **authorized academic and defensive research**.

- **Synthetic Data Only** - Tested exclusively against lab workstations and mock records (patients, appointments, staff).
- **Legal Compliance** - Unauthorized access, data theft, and file destruction violate laws such as the CFAA and PECA.
- **No Production Deployment** - Do not execute these scripts against systems or files you do not own or have explicit written permission to test.

---

## License & Disclaimer

Provided for educational review without warranty. Authors assume no liability for misuse or unauthorized execution outside controlled environments.
