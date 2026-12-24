def check_document_relevance(text):
    """
    Check whether uploaded text appears to contain
    insurance/accident claim information.
    """

    if not text:
        return {
            "relevant": False,
            "score": 0,
            "reason": "No readable text was detected."
        }


    text_lower = text.lower()


    # --------------------------------------------------------
    # Insurance / accident keywords
    # --------------------------------------------------------

    keywords = [

        "insurance",
        "insurance claim",
        "claim number",
        "claim id",
        "accident",
        "accident report",
        "vehicle accident",
        "accident date",
        "accident time",
        "incident",
        "incident description",
        "injury",
        "injuries",
        "vehicle damage",
        "property damage",
        "police report",
        "witness",
        "witnesses",
        "policy number",
        "policy",
        "insured",
        "insurance company",
        "damage",
        "collision",
        "crash",
        "traffic accident"

    ]


    matched_keywords = []


    for keyword in keywords:

        if keyword in text_lower:

            matched_keywords.append(
                keyword
            )


    score = len(
        matched_keywords
    )


    # --------------------------------------------------------
    # Determine relevance
    # --------------------------------------------------------

    if score >= 2:

        relevant = True

        reason = (
            "The document contains information "
            "that appears related to an insurance "
            "claim or accident."
        )

    elif score == 1:

        relevant = True

        reason = (
            "The document contains limited "
            "claim-related information. "
            "Please review it carefully."
        )

    else:

        relevant = False

        reason = (
            "The document does not appear to "
            "contain insurance claim information."
        )


    return {

        "relevant":
            relevant,

        "score":
            score,

        "matched_keywords":
            matched_keywords,

        "reason":
            reason

    }
