from utils.constants import MANDATORY_FIELDS


def validate_fields(data):

    field_mapping = {

        # Policy Information
        "policy_number":
            data["policyInformation"]["policy_number"],

        "policyholder_name":
            data["policyInformation"]["policyholder_name"],

        "effective_dates":
            data["policyInformation"]["effective_dates"],

        # Incident Information
        "date":
            data["incidentInformation"]["date"],

        "time":
            data["incidentInformation"]["time"],

        "location":
            data["incidentInformation"]["location"],

        "description":
            data["incidentInformation"]["description"],

        # Involved Parties
        "claimant":
            data["involvedParties"]["claimant"],

        "third_parties":
            data["involvedParties"]["third_parties"],

        "contact_details":
            data["involvedParties"]["contact_details"],

        # Asset Details
        "asset_type":
            data["assetDetails"]["asset_type"],

        "asset_id":
            data["assetDetails"]["asset_id"],

        "estimated_damage":
            data["assetDetails"]["estimated_damage"],

        # Other Mandatory Fields
        "claim_type":
            data["otherMandatoryFields"]["claim_type"],

        "attachments":
            data["otherMandatoryFields"]["attachments"],

        "initial_estimate":
            data["otherMandatoryFields"]["initial_estimate"]
    }

    missing_fields = []

    for field in MANDATORY_FIELDS:

        value = field_mapping.get(field)

        if value is None or str(value).strip() == "":
            missing_fields.append(field)

    return missing_fields