MANDATORY_FIELDS = [
    # Policy Information
    "policy_number",
    "policyholder_name",
    "effective_dates",
    # Incident Information
    "date",
    "time",
    "location",
    "description",
    # Involved Parties
    "claimant",
    "third_parties",
    "contact_details",
    # Asset Details
    "asset_type",
    "asset_id",
    "estimated_damage",
    # Other Mandatory Fields
    "claim_type",
    "attachments",
    "initial_estimate",
]

FRAUD_KEYWORDS = ["fraud", "staged", "inconsistent", "fake"]
