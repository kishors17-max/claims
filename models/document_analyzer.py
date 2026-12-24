import re


# ============================================================
# CLEAN VALUE
# ============================================================

def clean_value(value):

    if value is None:
        return None

    value = str(value).strip()

    if not value:
        return None

    return value


# ============================================================
# EXTRACT LABELED VALUE
# ============================================================

def extract_value(
    text,
    labels
):

    for label in labels:

        pattern = (
            r"^\s*"
            + re.escape(label)
            + r"\s*:\s*(.+)$"
        )

        match = re.search(
            pattern,
            text,
            re.IGNORECASE |
            re.MULTILINE
        )

        if match:

            return clean_value(
                match.group(1)
            )


    return None


# ============================================================
# ANALYZE DOCUMENT
# ============================================================

def analyze_document(
    text
):

    if not text:

        return {

            "raw_text": "",

            "accident_date": None,
            "accident_time": None,

            "incident_date": None,
            "incident_time": None,

            "location": None,
            "property_location": None,

            "injury": None,

            "description": None,

            "property_type": None,

            "cause": None,
            "cause_of_damage": None,

            "damaged_area": None,

            "estimated_loss": None,

            "hospital": None,

            "medical_reason": None,

            "medical_expenses": None,

            "reason": None,
            "condition": None,

            "amount": None,

            "raw_text": text
        }


    # ========================================================
    # VEHICLE
    # ========================================================

    accident_date = extract_value(
        text,
        [
            "Accident Date"
        ]
    )


    accident_time = extract_value(
        text,
        [
            "Accident Time"
        ]
    )


    # ========================================================
    # GENERAL INCIDENT
    # ========================================================

    incident_date = extract_value(
        text,
        [
            "Incident Date",
            "Property Incident Date",
            "Damage Date",
            "Date"
        ]
    )


    incident_time = extract_value(
        text,
        [
            "Incident Time",
            "Property Incident Time",
            "Damage Time",
            "Time"
        ]
    )


    # ========================================================
    # LOCATION
    # ========================================================

    location = extract_value(
        text,
        [
            "Location",
            "Incident Location"
        ]
    )


    property_location = extract_value(
        text,
        [
            "Property Location"
        ]
    )


    # ========================================================
    # INJURY
    # ========================================================

    injury = extract_value(
        text,
        [
            "Injuries",
            "Injury"
        ]
    )


    # ========================================================
    # DESCRIPTION
    # ========================================================

    description = extract_value(
        text,
        [
            "Incident Description",
            "Description"
        ]
    )


    # ========================================================
    # PROPERTY
    # ========================================================

    property_type = extract_value(
        text,
        [
            "Property Type"
        ]
    )


    cause = extract_value(
        text,
        [
            "Cause of Damage",
            "Cause",
            "Damage Cause"
        ]
    )


    cause_of_damage = extract_value(
        text,
        [
            "Cause of Damage",
            "Damage Cause"
        ]
    )


    damaged_area = extract_value(
        text,
        [
            "Damaged Area",
            "Damage Area",
            "Affected Area"
        ]
    )


    estimated_loss = extract_value(
        text,
        [
            "Estimated Loss",
            "Estimated Damage",
            "Loss Amount",
            "Estimated Amount"
        ]
    )


    # ========================================================
    # MEDICAL
    # ========================================================

    hospital = extract_value(
        text,
        [
            "Hospital",
            "Hospital Name"
        ]
    )


    medical_reason = extract_value(
        text,
        [
            "Medical Reason",
            "Reason",
            "Medical Condition",
            "Condition"
        ]
    )


    medical_expenses = extract_value(
        text,
        [
            "Medical Expenses",
            "Medical Cost",
            "Treatment Cost"
        ]
    )


    reason = extract_value(
        text,
        [
            "Reason"
        ]
    )


    condition = extract_value(
        text,
        [
            "Condition",
            "Medical Condition"
        ]
    )


    amount = extract_value(
        text,
        [
            "Amount",
            "Claim Amount"
        ]
    )


    # ========================================================
    # RETURN
    # ========================================================

    result = {

        # Vehicle
        "accident_date":
            accident_date,

        "accident_time":
            accident_time,


        # General
        "incident_date":
            incident_date,

        "incident_time":
            incident_time,


        # Location
        "location":
            location,

        "property_location":
            property_location,


        # Injury
        "injury":
            injury,


        # Description
        "description":
            description,


        # Property
        "property_type":
            property_type,

        "cause":
            cause,

        "cause_of_damage":
            cause_of_damage,

        "damaged_area":
            damaged_area,

        "estimated_loss":
            estimated_loss,


        # Medical
        "hospital":
            hospital,

        "medical_reason":
            medical_reason,

        "medical_expenses":
            medical_expenses,


        # Other
        "reason":
            reason,

        "condition":
            condition,

        "amount":
            amount,


        # Original text
        "raw_text":
            text
    }


    print("")
    print("=" * 60)
    print("DOCUMENT ANALYSIS")
    print("=" * 60)

    print(result)

    print("=" * 60)


    return result
