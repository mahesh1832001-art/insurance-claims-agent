import re

def extract_fields(text):

    extracted_data = {

        "policyInformation": {
            "policy_number": None,
            "policyholder_name": None,
            "effective_dates": None
        },

        "incidentInformation": {
            "date": None,
            "time": None,
            "location": None,
            "description": None
        },

        "involvedParties": {
            "claimant": None,
            "third_parties": None,
            "contact_details": None
        },

        "assetDetails": {
            "asset_type": None,
            "asset_id": None,
            "estimated_damage": None
        },

        "otherMandatoryFields": {
            "claim_type": None,
            "attachments": None,
            "initial_estimate": None
        }
    }

    policy_match = re.search(
        r'POLICY NUMBER[:\s]+([A-Z0-9-]+)',
        text,
        re.IGNORECASE
    )

    if policy_match:
        extracted_data["policyInformation"]["policy_number"] = policy_match.group(1)

    name_match = re.search(
        r'NAME OF INSURED.*?([A-Z][a-z]+\s[A-Z][a-z]+)',
        text,
        re.IGNORECASE
    )

    if name_match:
        extracted_data["policyInformation"]["policyholder_name"] = name_match.group(1)

    date_match = re.search(
        r'DATE OF LOSS.*?(\d{2}/\d{2}/\d{4})',
        text,
        re.IGNORECASE
    )

    if date_match:
        extracted_data["incidentInformation"]["date"] = date_match.group(1)

    location_match = re.search(
        r'LOCATION OF LOSS(.*)',
        text,
        re.IGNORECASE
    )

    if location_match:
        extracted_data["incidentInformation"]["location"] = location_match.group(1).strip()

    description_match = re.search(
        r'DESCRIPTION OF ACCIDENT(.*)',
        text,
        re.IGNORECASE
    )

    if description_match:
        extracted_data["incidentInformation"]["description"] = description_match.group(1).strip()

    damage_match = re.search(
        r'ESTIMATE AMOUNT[:\s]+\$?([\d,]+)',
        text,
        re.IGNORECASE
    )

    if damage_match:
        extracted_data["assetDetails"]["estimated_damage"] = damage_match.group(1)

    claim_type_match = re.search(
        r'(injury|vehicle|property)',
        text,
        re.IGNORECASE
    )

    if claim_type_match:
        extracted_data["otherMandatoryFields"]["claim_type"] = claim_type_match.group(1)

    return extracted_data