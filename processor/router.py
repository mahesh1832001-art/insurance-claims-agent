from utils.constants import FRAUD_KEYWORDS


def route_claim(data, missing_fields):

    description = str(
        data["incidentInformation"]["description"]
    ).lower()

    claim_type = str(
        data["otherMandatoryFields"]["claim_type"]
    ).lower()

    estimated_damage = 0

    try:
        estimated_damage = int(
            str(
                data["assetDetails"]["estimated_damage"]
            ).replace(",", "")
        )
    except:
        estimated_damage = 0

    # Fraud Check (Highest Priority)
    for keyword in FRAUD_KEYWORDS:

        if keyword in description:

            return (
                "Investigation Flag",
                f"Suspicious keyword detected: {keyword}"
            )

    # Missing Fields
    if missing_fields:

        return (
            "Manual Review",
            "Mandatory fields are missing."
        )

    # Injury Claims
    if claim_type == "injury":

        return (
            "Specialist Queue",
            "Injury-related claim detected."
        )

    # Fast-track
    if estimated_damage < 25000:

        return (
            "Fast-track",
            "Estimated damage is below 25,000."
        )

    return (
        "Standard Processing",
        "Claim requires normal processing."
    )