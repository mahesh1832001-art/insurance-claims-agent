# Autonomous Insurance Claims Processing Agent

## Overview

This project is a lightweight intelligent insurance claims processing system that analyzes FNOL (First Notice of Loss) documents and routes claims based on predefined business rules.

The system extracts claim-related information from PDF/TXT documents, validates mandatory fields, detects suspicious claims, and generates structured JSON output.

---

# Features

- PDF and TXT FNOL document support
- Automated field extraction
- Missing field validation
- Rule-based claim routing
- Fraud keyword detection
- Structured JSON output generation

---

# Tech Stack

- Python
- pdfplumber
- Regex
- JSON

---

# Routing Rules

| Condition | Recommended Route |
|---|---|
| Estimated damage < 25,000 | Fast-track |
| Any mandatory field missing | Manual Review |
| Fraud keywords detected | Investigation Flag |
| Claim type = injury | Specialist Queue |
| Otherwise | Standard Processing |

---

# Input File

Place the FNOL document inside the `data/` folder.

Example:

```bash
data/sample_claim.txt
```

or

```bash
data/sample_claim.pdf
```

Update the file path inside `app.py`:

```python
FILE_PATH = "data/sample_claim.txt"
```

---

# Run Project

```bash
python app.py
```

---

# Output

Generated output file:

```bash
output/result.json
```

---

# Sample Input

```txt
POLICY NUMBER: POL123456

NAME OF INSURED: John Doe

DATE OF LOSS: 05/20/2026

LOCATION OF LOSS: Chennai

DESCRIPTION OF ACCIDENT: Minor vehicle collision near signal.

ESTIMATE AMOUNT: 12000

CLAIM TYPE: vehicle
```

---

# Sample Output

```json
{
    "extractedFields": {
        "policyInformation": {
            "policy_number": "POL123456",
            "policyholder_name": "John Doe",
            "effective_dates": null
        },
        "incidentInformation": {
            "date": "05/20/2026",
            "time": null,
            "location": "Chennai",
            "description": "Minor vehicle collision near signal."
        },
        "involvedParties": {
            "claimant": null,
            "third_parties": null,
            "contact_details": null
        },
        "assetDetails": {
            "asset_type": null,
            "asset_id": null,
            "estimated_damage": "12000"
        },
        "otherMandatoryFields": {
            "claim_type": "vehicle",
            "attachments": null,
            "initial_estimate": null
        }
    },
    "missingFields": [
        "effective_dates",
        "time",
        "claimant"
    ],
    "recommendedRoute": "Manual Review",
    "reasoning": "Mandatory fields are missing."
}
```

---

# Future Improvements

- OCR support for scanned PDFs
- FastAPI integration
- NLP-based extraction
- Docker support
- Unit testing