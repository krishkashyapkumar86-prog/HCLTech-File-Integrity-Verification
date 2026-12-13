# File Integrity Verification System
## HCLTech Cyber Analyst Course - Mini Project

### 1. Project overview
This project checks whether files have changed after a trusted baseline was created. It calculates a SHA-256 cryptographic hash for every file in a selected folder and stores the results in a JSON baseline. During verification, it compares current hashes with the saved hashes and reports unchanged, modified, missing, and newly added files.

### 2. Cybersecurity relevance
File integrity monitoring helps analysts detect unauthorized or accidental changes to important files. It is useful for monitoring configuration files, logs, scripts, and security-related documents. A hash mismatch is an alert for investigation; it does not by itself prove malicious activity.

### 3. Technology used
- Python 3.9 or later
- SHA-256 via Python `hashlib`
- JSON for baseline storage
- `argparse`, `pathlib`, `logging` and other Python standard-library modules

No third-party packages are required.

### 4. Folder structure
```text
HCL_File_Integrity_Verification_Project/
├── src/file_integrity.py
├── sample_data/
│   ├── employee_policy.txt
│   ├── network_notes.txt
│   └── asset_inventory.csv
├── screenshots/
├── reports/
├── baseline.json
├── integrity.log
├── requirements.txt
└── README.md
```

### 5. How to run
Open a terminal in the project folder.

**Create a trusted baseline**
```bash
python src/file_integrity.py baseline
```

**Verify file integrity**
```bash
python src/file_integrity.py verify
```

**Test detection of a modification**
1. Open `sample_data/employee_policy.txt` and add a line such as `Test change`.
2. Run `python src/file_integrity.py verify`.
3. The report should list `employee_policy.txt` under `MODIFIED`.
4. Restore the sample file if you want to return to the original state. Recreate the baseline only after confirming the files are trusted.

**Monitor a different folder**
```bash
python src/file_integrity.py baseline --target "C:/path/to/folder" --baseline-file baseline.json
python src/file_integrity.py verify --target "C:/path/to/folder" --baseline-file baseline.json
```

### 6. How it works
1. The baseline command recursively reads each file in the target folder.
2. SHA-256 computes a fixed-length 256-bit digest from the file contents.
3. The file path, hash and file size are stored in `baseline.json`.
4. The verify command recalculates hashes and compares them with the baseline.
5. It reports modified, missing, added and unchanged files.
6. Events are written to `integrity.log`.

### 7. Expected output
- `PASS - No integrity changes detected` when all files match the baseline.
- `WARNING - Integrity changes detected` when a file is modified, removed or added.

### 8. Important security notes / limitations
- Keep the baseline in a protected, separate location. An attacker who can change both files and the baseline may hide tampering.
- Use a trusted, read-only or access-controlled baseline backup in real deployments.
- SHA-256 detects content changes but does not identify who made a change or whether it was authorized.
- This is an educational local-folder demonstration, not an enterprise endpoint monitoring product.
- Do not run it against folders or systems without permission.

### 9. Project conclusion
The project demonstrates a core security monitoring concept using cryptographic hashing. It provides a simple way to identify file changes and gives a beginner Cyber Analyst practical experience with integrity monitoring, logs, JSON data and Python automation.

### 10. Viva questions
1. What is file integrity? It is the assurance that a file has not been changed unexpectedly.
2. What is hashing? Hashing converts input data into a fixed-length digest.
3. Why SHA-256? It is a widely used cryptographic hash function with a 256-bit output.
4. Is hashing encryption? No. Hashing is one-way; encryption is designed to be reversible with a key.
5. What is a baseline? A trusted record of the original file hashes.
6. What does a hash mismatch mean? The file contents differ from the baseline and should be investigated.
7. Can two different files have the same hash? A collision is theoretically possible, but SHA-256 is designed to make finding one computationally infeasible.
8. Why protect the baseline? If an attacker changes the baseline too, unauthorized changes may go undetected.
