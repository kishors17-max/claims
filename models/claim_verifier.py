import re


# ============================================================
# NORMALIZE
# ============================================================

def normalize(value):

    if value is None:
        return ""

    value = str(value).strip().lower()

    value = re.sub(
        r"\s+",
        " ",
        value
    )

    return value


# ============================================================
# GET VALUE USING MULTIPLE POSSIBLE KEYS
# ============================================================

def get_value(data, *keys):

    for key in keys:

        value = data.get(key)

        if value is not None:

            if str(value).strip():

                return value

    return None


# ============================================================
# DESCRIPTION COMPARISON
# ============================================================

def compare_description(
    user_value,
    document_value
):

    user = normalize(
        user_value
    )

    document = normalize(
        document_value
    )


    if not document:

        return {
            "status": "not_detected",
            "user": user_value or "Not provided",
            "document": "Not detected"
        }


    if not user:

        return {
            "status": "missing_user",
            "user": "Not provided",
            "document": document_value
        }


    # Exact match
    if user == document:

        return {
            "status": "match",
            "user": user_value,
            "document": document_value
        }


    # If either description contains the other
    if user in document or document in user:

        return {
            "status": "match",
            "user": user_value,
            "document": document_value
        }


    # Compare important words
    user_words = set(
        re.findall(
            r"\b[a-z0-9]+\b",
            user
        )
    )

    document_words = set(
        re.findall(
            r"\b[a-z0-9]+\b",
            document
        )
    )


    if user_words and document_words:

        common = (
            user_words
            & document_words
        )

        similarity = (
            len(common)
            / max(
                len(user_words),
                1
            )
        )

        if similarity >= 0.50:

            return {
                "status": "match",
                "user": user_value,
                "document": document_value
            }


    return {
        "status": "mismatch",
        "user": user_value,
        "document": document_value
    }


# ============================================================
# NORMAL FIELD COMPARISON
# ============================================================

def compare_field(
    user_value,
    document_value
):

    user = normalize(
        user_value
    )

    document = normalize(
        document_value
    )


    if not document:

        return {
            "status": "not_detected",
            "user": user_value or "Not provided",
            "document": "Not detected"
        }


    if not user:

        return {
            "status": "missing_user",
            "user": "Not provided",
            "document": document_value
        }


    if user == document:

        return {
            "status": "match",
            "user": user_value,
            "document": document_value
        }


    return {
        "status": "mismatch",
        "user": user_value,
        "document": document_value
    }


# ============================================================
# BUILD FIELDS FOR EACH CLAIM TYPE
# ============================================================

def get_fields(
    user_claim,
    document_data
):

    claim_type = normalize(
        user_claim.get(
            "claim_type",
            ""
        )
    )


    # ========================================================
    # VEHICLE
    # ========================================================

    if (
        "vehicle" in claim_type
        or "accident" in claim_type
    ):

        return {

            "Accident Date": (
                get_value(
                    user_claim,
                    "date",
                    "accident_date"
                ),

                get_value(
                    document_data,
                    "accident_date",
                    "date"
                )
            ),

            "Accident Time": (
                get_value(
                    user_claim,
                    "time",
                    "accident_time"
                ),

                get_value(
                    document_data,
                    "accident_time",
                    "time"
                )
            ),

            "Location": (
                get_value(
                    user_claim,
                    "location"
                ),

                get_value(
                    document_data,
                    "location"
                )
            ),

            "Injuries": (
                get_value(
                    user_claim,
                    "injury",
                    "injuries"
                ),

                get_value(
                    document_data,
                    "injury",
                    "injuries"
                )
            )
        }


    # ========================================================
    # PROPERTY
    # ========================================================

    if "property" in claim_type:

        return {

            "Incident Date": (
                get_value(
                    user_claim,
                    "date",
                    "incident_date",
                    "property_date"
                ),

                get_value(
                    document_data,
                    "incident_date",
                    "property_date",
                    "date"
                )
            ),

            "Incident Time": (
                get_value(
                    user_claim,
                    "time",
                    "incident_time",
                    "property_time"
                ),

                get_value(
                    document_data,
                    "incident_time",
                    "property_time",
                    "time"
                )
            ),

            "Property Location": (
                get_value(
                    user_claim,
                    "location",
                    "property_location"
                ),

                get_value(
                    document_data,
                    "property_location",
                    "location"
                )
            ),

            "Property Type": (
                get_value(
                    user_claim,
                    "property_type",
                    "type"
                ),

                get_value(
                    document_data,
                    "property_type",
                    "type"
                )
            ),

            "Cause of Damage": (
                get_value(
                    user_claim,
                    "cause",
                    "cause_of_damage",
                    "damage_cause"
                ),

                get_value(
                    document_data,
                    "cause",
                    "cause_of_damage",
                    "damage_cause"
                )
            ),

            "Damaged Area": (
                get_value(
                    user_claim,
                    "damaged_area",
                    "damage_area"
                ),

                get_value(
                    document_data,
                    "damaged_area",
                    "damage_area"
                )
            ),

            "Estimated Loss": (
                get_value(
                    user_claim,
                    "estimated_loss",
                    "loss",
                    "amount"
                ),

                get_value(
                    document_data,
                    "estimated_loss",
                    "loss",
                    "amount"
                )
            )
        }


    # ========================================================
    # MEDICAL
    # ========================================================

    if "medical" in claim_type:

        return {

            "Treatment Date": (
                get_value(
                    user_claim,
                    "date",
                    "treatment_date"
                ),

                get_value(
                    document_data,
                    "treatment_date",
                    "date"
                )
            ),

            "Treatment Time": (
                get_value(
                    user_claim,
                    "time",
                    "treatment_time"
                ),

                get_value(
                    document_data,
                    "treatment_time",
                    "time"
                )
            ),

            "Hospital": (
                get_value(
                    user_claim,
                    "hospital"
                ),

                get_value(
                    document_data,
                    "hospital"
                )
            ),

            "Medical Reason": (
                get_value(
                    user_claim,
                    "medical_reason",
                    "reason",
                    "condition"
                ),

                get_value(
                    document_data,
                    "medical_reason",
                    "reason",
                    "condition"
                )
            ),

            "Medical Expenses": (
                get_value(
                    user_claim,
                    "medical_expenses",
                    "expenses",
                    "amount"
                ),

                get_value(
                    document_data,
                    "medical_expenses",
                    "expenses",
                    "amount"
                )
            )
        }


    # ========================================================
    # OTHER
    # ========================================================

    return {

        "Incident Date": (
            get_value(
                user_claim,
                "date",
                "incident_date"
            ),

            get_value(
                document_data,
                "incident_date",
                "date"
            )
        ),

        "Incident Time": (
            get_value(
                user_claim,
                "time",
                "incident_time"
            ),

            get_value(
                document_data,
                "incident_time",
                "time"
            )
        ),

        "Location": (
            get_value(
                user_claim,
                "location"
            ),

            get_value(
                document_data,
                "location"
            )
        )
    }


# ============================================================
# VERIFY CLAIM
# ============================================================

def verify_claim(
    user_claim,
    document_data
):

    fields = get_fields(
        user_claim,
        document_data
    )


    results = []


    # --------------------------------------------------------
    # NORMAL FIELDS
    # --------------------------------------------------------

    for field, values in fields.items():

        user_value, document_value = values

        comparison = compare_field(
            user_value,
            document_value
        )

        comparison["field"] = field

        results.append(
            comparison
        )


    # --------------------------------------------------------
    # DESCRIPTION
    # --------------------------------------------------------

    user_description = get_value(
        user_claim,
        "description",
        "incident_description"
    )


    document_description = get_value(
        document_data,
        "description",
        "incident_description"
    )


    description_result = compare_description(
        user_description,
        document_description
    )


    description_result[
        "field"
    ] = "Description"


    results.append(
        description_result
    )


    # --------------------------------------------------------
    # COUNTS
    # --------------------------------------------------------

    mismatch_count = sum(

        1

        for result in results

        if result[
            "status"
        ] == "mismatch"
    )


    match_count = sum(

        1

        for result in results

        if result[
            "status"
        ] == "match"
    )


    detected_count = sum(

        1

        for result in results

        if result[
            "status"
        ] != "not_detected"
    )


    # --------------------------------------------------------
    # STATUS
    # --------------------------------------------------------

    if mismatch_count > 0:

        overall_status = (
            "mismatch"
        )

    elif (
        detected_count > 0
        and match_count == detected_count
    ):

        overall_status = (
            "verified"
        )

    else:

        overall_status = (
            "partial"
        )


    return {

        "overall_status":
            overall_status,

        "match_count":
            match_count,

        "mismatch_count":
            mismatch_count,

        "results":
            results
    }
