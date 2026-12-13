# Project Report: File Integrity Verification System

**Course:** HCLTech Cyber Analyst  
**Project domain:** Cybersecurity / Security Monitoring  
**Language:** Python  
**Algorithm:** SHA-256

## Abstract
The File Integrity Verification System is a Python-based utility that identifies unexpected changes in files. It creates a baseline containing SHA-256 hashes and later compares the current file hashes with the stored values. It identifies modified, missing and newly added files.

## Objectives
- Understand cryptographic hashing and file integrity monitoring.
- Create and store a trusted file-hash baseline.
- Detect changes through automated hash comparison.
- Generate readable verification output and an activity log.

## Methodology
The system recursively scans a selected folder, calculates SHA-256 for each file, and stores the results in JSON. Verification repeats the scan and compares each current digest with the saved baseline. The program categorizes files as unchanged, modified, missing or added.

## Result
The demonstration successfully creates a baseline and reports the integrity status. A controlled edit to a sample file is detected as a modification.

## Conclusion
This project introduces a practical security analyst workflow for monitoring file integrity. It is suitable as a learning demonstration and can be extended with scheduled scans, alerts, protected remote baselines and a graphical dashboard.
