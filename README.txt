# Demonstrating Automated SQL Injection and Exfiltration (Project Ghost)

Academic information-security project evaluating how unencrypted local databases and spreadsheets can be enumerated, exfiltrated, or wiped under a decoy update interface, along with detection vectors and defensive controls.

## Overview

Project Ghost simulates an offline or standalone workstation scenario where local files lack encryption at rest and user trust is leveraged by a console progress bar. The repository separates non-destructive extraction from destructive deletion so both risk profiles can be observed and defended against.

## Repository Contents

- **Ghost variant:** Scans prioritized user folders for SQLite databases and CSV files, reads table metadata (`sqlite_master`), and sends JSON payloads to a configured endpoint at the 30% checkpoint.
- **Saboteur variant:** Extends scanning to spreadsheet formats, sends payloads at 30%, and removes matched local files at the 90% checkpoint to demonstrate wiper impact.
- **Project report:** Full documentation covering background, methodology, limitations, legal/ethical considerations, and future work.

## Scope, Legal, and Ethical Boundaries

- **Authorized lab use only:** Tested exclusively against isolated lab workstations and synthetic records.
- **Compliance:** Unauthorized access, data theft, and destructive wiping violate laws such as the Computer Fraud and Abuse Act (CFAA) and Pakistan's Prevention of Electronic Crimes Act (PECA).
- **Responsible disclosure:** Findings focus on defensive controls rather than operational deployment.

## Methodology and Results

- **Environment:** Simulated reception workstation containing synthetic patient, appointment, and staff tables.
- **Verification:** Confirmed payload arrival at the configured endpoint and verified post-run file state in the test folder.
- **Controls tested:** Observed behavior against Windows SmartScreen, restricted folder policies, and endpoint defenses.

## Limitations

- **File locking:** Active handles in office or database tools cause skipped files.
- **Payload limits:** Free webhook endpoints restrict request sizes, motivating caps and truncation.
- **Heuristic blocking:** Unsigned single-file builds trigger antivirus and EDR detections without lab exclusions.

## Defensive Mitigations

- **Data-at-rest encryption:** Full-disk encryption (BitLocker) and encrypted databases (SQLCipher).
- **Execution controls:** Application allowlisting (AppLocker/WDAC) and signed binaries.
- **Network and query hygiene:** Egress restrictions, TLS certificate validation, and parameterized queries.

## Future Work

- Chunked transfers for large exports.
- Authenticated lab collectors and structured audit logging.
- Detection-rule benchmarking against simulated file I/O patterns.

