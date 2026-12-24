CLAIM_TYPES = {

    "vehicle": {
        "name": "Vehicle Accident",
        "icon": "🚗",
        "description": "Accident, collision, vehicle damage or theft.",

        "questions": [
            {
                "key": "date",
                "question": "When did the accident happen?",
                "type": "date",
                "placeholder": ""
            },
            {
                "key": "time",
                "question": "Approximately what time did the accident happen?",
                "type": "time",
                "placeholder": ""
            },
            {
                "key": "location",
                "question": "Where did the accident happen?",
                "type": "text",
                "placeholder": "Example: Chennai, Tamil Nadu"
            },
            {
                "key": "injury",
                "question": "Was anyone injured in the accident?",
                "type": "choice",
                "placeholder": ""
            },
            {
                "key": "description",
                "question": "Please describe what happened.",
                "type": "textarea",
                "placeholder": "Example: Another car hit my vehicle from behind at a traffic signal."
            }
        ]
    },


    "property": {
        "name": "Property Damage",
        "icon": "🏠",
        "description": "Damage to your house, apartment or other insured property.",

        "questions": [
            {
                "key": "date",
                "question": "When did the property damage happen?",
                "type": "date",
                "placeholder": ""
            },
            {
                "key": "time",
                "question": "Approximately what time did the damage happen?",
                "type": "time",
                "placeholder": ""
            },
            {
                "key": "location",
                "question": "Where is the damaged property located?",
                "type": "text",
                "placeholder": "Example: Chennai, Tamil Nadu"
            },
            {
                "key": "property_type",
                "question": "What type of property was damaged?",
                "type": "text",
                "placeholder": "Example: House, apartment, shop"
            },
            {
                "key": "cause",
                "question": "What caused the damage?",
                "type": "text",
                "placeholder": "Example: Water leakage, fire, storm"
            },
            {
                "key": "damage",
                "question": "What part of the property was damaged?",
                "type": "textarea",
                "placeholder": "Example: Bedroom wall and ceiling"
            },
            {
                "key": "estimated_loss",
                "question": "What is the estimated damage or loss?",
                "type": "text",
                "placeholder": "Example: Approximately ₹50,000"
            },
            {
                "key": "description",
                "question": "Please describe what happened.",
                "type": "textarea",
                "placeholder": "Describe the property damage."
            }
        ]
    },


    "medical": {
        "name": "Medical Claim",
        "icon": "🏥",
        "description": "Medical expenses and hospital-related claims.",

        "questions": [
            {
                "key": "date",
                "question": "When did the medical treatment happen?",
                "type": "date",
                "placeholder": ""
            },
            {
                "key": "hospital",
                "question": "What hospital or clinic provided the treatment?",
                "type": "text",
                "placeholder": "Example: Apollo Hospital"
            },
            {
                "key": "location",
                "question": "Where was the treatment provided?",
                "type": "text",
                "placeholder": "Example: Chennai, Tamil Nadu"
            },
            {
                "key": "treatment",
                "question": "What type of treatment was received?",
                "type": "text",
                "placeholder": "Example: Emergency treatment"
            },
            {
                "key": "hospitalization",
                "question": "Was hospitalization required?",
                "type": "choice",
                "placeholder": ""
            },
            {
                "key": "expenses",
                "question": "What were the approximate medical expenses?",
                "type": "text",
                "placeholder": "Example: ₹25,000"
            },
            {
                "key": "description",
                "question": "Please describe the medical claim.",
                "type": "textarea",
                "placeholder": "Briefly describe the treatment or medical expense."
            }
        ]
    },


    "other": {
        "name": "Other Claim",
        "icon": "📦",
        "description": "Other insurance claim types.",

        "questions": [
            {
                "key": "date",
                "question": "When did the incident happen?",
                "type": "date",
                "placeholder": ""
            },
            {
                "key": "time",
                "question": "Approximately what time did it happen?",
                "type": "time",
                "placeholder": ""
            },
            {
                "key": "location",
                "question": "Where did the incident happen?",
                "type": "text",
                "placeholder": "Example: Chennai, Tamil Nadu"
            },
            {
                "key": "affected",
                "question": "What was affected or damaged?",
                "type": "text",
                "placeholder": "Example: Personal belongings"
            },
            {
                "key": "estimated_loss",
                "question": "What is the estimated loss?",
                "type": "text",
                "placeholder": "Example: ₹20,000"
            },
            {
                "key": "description",
                "question": "Please describe what happened.",
                "type": "textarea",
                "placeholder": "Describe the incident and loss."
            }
        ]
    }

}
