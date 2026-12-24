import os
import uuid

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session
)

from werkzeug.utils import secure_filename


# ============================================================
# IMPORT CLAIM TYPES
# ============================================================

from models.claim_types import CLAIM_TYPES


# ============================================================
# IMPORT AI / DOCUMENT MODULES
# ============================================================

try:
    from models.summarizer import generate_summary
except Exception:
    generate_summary = None


try:
    from models.document_reader import extract_document_text
except Exception:
    extract_document_text = None


try:
    from models.document_analyzer import analyze_document
except Exception:
    analyze_document = None


try:
    from models.document_relevance import check_document_relevance
except Exception:
    check_document_relevance = None


try:
    from models.claim_verifier import verify_claim
except Exception:
    verify_claim = None


# ============================================================
# FLASK APP
# ============================================================

app = Flask(__name__)

app.secret_key = "ClaimEase-AI-Secret-Key-2026"


# ============================================================
# PATHS
# ============================================================

BASE_DIR = r"D:\ClaimEase-AI"

UPLOAD_FOLDER = os.path.join(
    BASE_DIR,
    "uploads"
)

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

app.config["MAX_CONTENT_LENGTH"] = (
    25 * 1024 * 1024
)


# ============================================================
# ALLOWED FILES
# ============================================================

ALLOWED_EXTENSIONS = {
    ".pdf",
    ".txt",
    ".png",
    ".jpg",
    ".jpeg"
}


def allowed_file(filename):

    extension = os.path.splitext(
        filename
    )[1].lower()

    return extension in ALLOWED_EXTENSIONS


# ============================================================
# HOME
# ============================================================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# ============================================================
# CLAIM TYPE SELECTION
# ============================================================

@app.route("/claim")
def claim():

    return render_template(
        "claim.html",
        claim_types=CLAIM_TYPES
    )


# ============================================================
# INTAKE
# ============================================================

@app.route(
    "/intake",
    methods=["GET", "POST"]
)
def intake():

    # --------------------------------------------------------
    # CLAIM TYPE
    # --------------------------------------------------------

    claim_type = request.args.get(
        "type"
    )

    if not claim_type:

        claim_type = session.get(
            "claim_type",
            "vehicle"
        )

    if claim_type not in CLAIM_TYPES:

        claim_type = "vehicle"

    session["claim_type"] = claim_type


    # --------------------------------------------------------
    # CLAIM CONFIGURATION
    # --------------------------------------------------------

    claim_config = CLAIM_TYPES[
        claim_type
    ]

    questions = claim_config[
        "questions"
    ]


    # --------------------------------------------------------
    # CREATE CLAIM SESSION
    # --------------------------------------------------------

    if "claim" not in session:

        session["claim"] = {}


    claim = session[
        "claim"
    ]


    # Save claim type

    claim[
        "claim_type"
    ] = claim_config[
        "name"
    ]


    # --------------------------------------------------------
    # POST - SAVE ANSWER
    # --------------------------------------------------------

    if request.method == "POST":

        answer = request.form.get(
            "answer",
            ""
        ).strip()


        step_value = request.form.get(
            "step",
            "0"
        )


        try:

            step = int(
                step_value
            )

        except ValueError:

            step = 0


        print("")
        print("=" * 60)
        print("CLAIMEASE AI INTAKE")
        print("CLAIM TYPE:", claim_type)
        print("STEP:", step)
        print("ANSWER:", answer)
        print("=" * 60)


        # ----------------------------------------------------
        # EMPTY ANSWER
        # ----------------------------------------------------

        if not answer:

            return redirect(
                url_for(
                    "intake",
                    type=claim_type,
                    step=step
                )
            )


        # ----------------------------------------------------
        # SAVE ANSWER
        # ----------------------------------------------------

        if (
            0 <= step
            < len(questions)
        ):

            question = questions[
                step
            ]

            key = question[
                "key"
            ]

            claim[key] = answer


        # ----------------------------------------------------
        # SAVE SESSION
        # ----------------------------------------------------

        session[
            "claim"
        ] = claim

        session.modified = True


        print("")
        print("CURRENT CLAIM:")
        print(
            session["claim"]
        )


        # ----------------------------------------------------
        # FINAL QUESTION
        # ----------------------------------------------------

        if step >= (
            len(questions) - 1
        ):

            return redirect(
                url_for(
                    "evidence"
                )
            )


        # ----------------------------------------------------
        # NEXT QUESTION
        # ----------------------------------------------------

        return redirect(
            url_for(
                "intake",
                type=claim_type,
                step=step + 1
            )
        )


    # ========================================================
    # GET - SHOW QUESTION
    # ========================================================

    step_value = request.args.get(
        "step",
        "0"
    )


    try:

        step = int(
            step_value
        )

    except ValueError:

        step = 0


    # --------------------------------------------------------
    # VALID STEP
    # --------------------------------------------------------

    if step < 0:

        step = 0


    if step >= len(questions):

        step = len(questions) - 1


    question = questions[
        step
    ]


    # --------------------------------------------------------
    # RENDER
    # --------------------------------------------------------

    return render_template(
        "intake.html",

        step=step,

        question=question,

        claim=claim,

        claim_type=claim_type,

        claim_config=claim_config,

        total_steps=len(
            questions
        )
    )


# ============================================================
# EVIDENCE UPLOAD
# ============================================================

@app.route(
    "/evidence",
    methods=["GET", "POST"]
)
def evidence():

    # --------------------------------------------------------
    # POST
    # --------------------------------------------------------

    if request.method == "POST":

        files = request.files.getlist(
            "evidence"
        )


        uploaded_files = []


        # ----------------------------------------------------
        # PROCESS FILES
        # ----------------------------------------------------

        for file in files:

            if (
                file
                and file.filename
            ):

                original_name = (
                    secure_filename(
                        file.filename
                    )
                )


                if not allowed_file(
                    original_name
                ):

                    print(
                        "SKIPPED FILE:",
                        original_name
                    )

                    continue


                extension = os.path.splitext(
                    original_name
                )[1].lower()


                filename = (
                    str(
                        uuid.uuid4()
                    )
                    + extension
                )


                filepath = os.path.join(
                    app.config[
                        "UPLOAD_FOLDER"
                    ],
                    filename
                )


                file.save(
                    filepath
                )


                uploaded_files.append({

                    "original_name":
                        original_name,

                    "path":
                        filepath

                })


                print("")
                print("=" * 50)
                print("FILE UPLOADED")
                print(
                    "NAME:",
                    original_name
                )
                print(
                    "PATH:",
                    filepath
                )
                print("=" * 50)


        # ----------------------------------------------------
        # SAVE FILES
        # ----------------------------------------------------

        session[
            "uploaded_files"
        ] = uploaded_files

        session.modified = True


        return redirect(
            url_for(
                "review"
            )
        )


    # --------------------------------------------------------
    # GET
    # --------------------------------------------------------

    return render_template(
        "evidence.html"
    )


# ============================================================
# DOCUMENT PROCESSING
# ============================================================

def process_document(
    filepath
):

    result = {

        "relevant":
            False,

        "relevance_score":
            0,

        "matched_keywords":
            [],

        "relevance_reason":
            "",

        "document_data":
            {},

        "raw_text":
            "",

        "error":
            None
    }


    # --------------------------------------------------------
    # CHECK READER
    # --------------------------------------------------------

    if extract_document_text is None:

        result["error"] = (
            "Document reader is not available."
        )

        return result


    try:

        print("")
        print("=" * 60)
        print("ANALYZING DOCUMENT")
        print(filepath)
        print("=" * 60)


        # ----------------------------------------------------
        # EXTRACT TEXT
        # ----------------------------------------------------

        text = extract_document_text(
            filepath
        )


        result[
            "raw_text"
        ] = text or ""


        print("")
        print(
            "EXTRACTED TEXT LENGTH:",
            len(
                text or ""
            )
        )


        # ----------------------------------------------------
        # RELEVANCE
        # ----------------------------------------------------

        if (
            check_document_relevance
            is not None
        ):

            relevance = (
                check_document_relevance(
                    text
                )
            )


            result[
                "relevant"
            ] = relevance.get(
                "relevant",
                False
            )


            result[
                "relevance_score"
            ] = relevance.get(
                "score",
                0
            )


            result[
                "matched_keywords"
            ] = relevance.get(
                "matched_keywords",
                []
            )


            result[
                "relevance_reason"
            ] = relevance.get(
                "reason",
                ""
            )


        # ----------------------------------------------------
        # DOCUMENT ANALYSIS
        # ----------------------------------------------------

        if (
            analyze_document
            is not None
        ):

            document_data = (
                analyze_document(
                    text
                )
            )

            result[
                "document_data"
            ] = document_data or {}


        print("")
        print(
            "DOCUMENT DATA:"
        )

        print(
            result[
                "document_data"
            ]
        )


    except Exception as error:

        print("")
        print(
            "DOCUMENT ERROR:"
        )

        print(error)


        result[
            "error"
        ] = str(
            error
        )


    return result


# ============================================================
# REVIEW
# ============================================================

@app.route("/review")
def review():

    claim = session.get(
        "claim",
        {}
    )


    uploaded_files = session.get(
        "uploaded_files",
        []
    )


    print("")
    print("=" * 60)
    print("REVIEW PAGE")
    print("=" * 60)


    print(
        "CLAIM:"
    )

    print(
        claim
    )


    print(
        "FILES:"
    )

    print(
        uploaded_files
    )


    return render_template(
        "review.html",

        claim=claim,

        uploaded_files=
            uploaded_files
    )


# ============================================================
# SUBMIT
# ============================================================

@app.route("/submit")
def submit():

    claim = session.get(
        "claim",
        {}
    )


    uploaded_files = session.get(
        "uploaded_files",
        []
    )


    print("")
    print("=" * 70)
    print("CLAIMEASE AI - FINAL SUBMISSION")
    print("=" * 70)


    print("")
    print(
        "USER CLAIM:"
    )

    print(
        claim
    )


    # --------------------------------------------------------
    # PREVENT EMPTY CLAIM
    # --------------------------------------------------------

    if not claim:

        return redirect(
            url_for(
                "claim"
            )
        )


    # ========================================================
    # AI SUMMARY
    # ========================================================

    summary = ""


    try:

        print("")
        print(
            "Generating AI summary..."
        )


        if generate_summary:

            summary = generate_summary(
                claim
            )


        if not summary:

            summary = (
                "A claim was submitted "
                "with the information "
                "provided by the user."
            )


        print("")
        print(
            "AI SUMMARY:"
        )

        print(
            summary
        )


    except Exception as error:

        print("")
        print(
            "AI ERROR:"
        )

        print(
            error
        )


        summary = (
            "The claim information "
            "was successfully collected. "
            "AI summarisation could not "
            "be completed."
        )


    # ========================================================
    # MISSING INFORMATION
    # ========================================================

    missing = []


    for key, value in claim.items():

        if key == "claim_type":

            continue


        if (
            value is None
            or str(value).strip() == ""
        ):

            missing.append(
                key
            )


    # ========================================================
    # DOCUMENT ANALYSIS
    # ========================================================

    verification_results = []


    for uploaded in uploaded_files:

        filepath = uploaded.get(
            "path"
        )


        if not filepath:

            continue


        if not os.path.exists(
            filepath
        ):

            continue


        # ----------------------------------------------------
        # PROCESS DOCUMENT
        # ----------------------------------------------------

        document_result = (
            process_document(
                filepath
            )
        )


        # ----------------------------------------------------
        # CLAIM VERIFICATION
        # ----------------------------------------------------

        verification = {

            "overall_status":
                "not_available",

            "match_count":
                0,

            "mismatch_count":
                0,

            "results":
                []
        }


        document_data = (
            document_result.get(
                "document_data",
                {}
            )
        )


        if (
            verify_claim
            and document_data
        ):

            try:

                verification = (
                    verify_claim(
                        claim,
                        document_data
                    )
                )


            except Exception as error:

                print("")
                print(
                    "VERIFICATION ERROR:"
                )

                print(
                    error
                )


        # ----------------------------------------------------
        # FINAL DOCUMENT RESULT
        # ----------------------------------------------------

        verification_results.append({

            "filename":
                uploaded.get(
                    "original_name",
                    "Document"
                ),

            "relevant":
                document_result.get(
                    "relevant",
                    False
                ),

            "relevance_score":
                document_result.get(
                    "relevance_score",
                    0
                ),

            "matched_keywords":
                document_result.get(
                    "matched_keywords",
                    []
                ),

            "relevance_reason":
                document_result.get(
                    "relevance_reason",
                    ""
                ),

            "document_data":
                document_data,

            "verification":
                verification,

            # These make the HTML easier to use
            "overall_status":
                verification.get(
                    "overall_status",
                    "not_available"
                ),

            "results":
                verification.get(
                    "results",
                    []
                ),

            "match_count":
                verification.get(
                    "match_count",
                    0
                ),

            "mismatch_count":
                verification.get(
                    "mismatch_count",
                    0
                )
        })


    # ========================================================
    # FINAL VERIFICATION STATUS
    # ========================================================

    if verification_results:

        statuses = [

            item[
                "overall_status"
            ]

            for item
            in verification_results

        ]


        if "mismatch" in statuses:

            final_status = (
                "mismatch"
            )

        elif "verified" in statuses:

            final_status = (
                "verified"
            )

        elif "partial" in statuses:

            final_status = (
                "partial"
            )

        else:

            final_status = (
                "not_available"
            )

    else:

        final_status = (
            "not_available"
        )


    # ========================================================
    # PRINT FINAL STATUS
    # ========================================================

    print("")
    print("=" * 60)
    print(
        "FINAL VERIFICATION STATUS:"
    )

    print(
        final_status
    )


    total_matches = sum(
        item.get(
            "match_count",
            0
        )
        for item
        in verification_results
    )


    total_mismatches = sum(
        item.get(
            "mismatch_count",
            0
        )
        for item
        in verification_results
    )


    print(
        "MATCHES:",
        total_matches
    )


    print(
        "MISMATCHES:",
        total_mismatches
    )


    print("=" * 60)


    # ========================================================
    # RENDER FINAL PAGE
    # ========================================================

    return render_template(

        "submitted.html",

        claim=claim,

        uploaded_files=
            uploaded_files,

        summary=summary,

        missing=missing,

        verification_results=
            verification_results,

        final_status=
            final_status,

        total_matches=
            total_matches,

        total_mismatches=
            total_mismatches
    )


# ============================================================
# CLEAR / NEW CLAIM
# ============================================================

@app.route("/new-claim")
def new_claim():

    session.pop(
        "claim",
        None
    )

    session.pop(
        "claim_type",
        None
    )

    session.pop(
        "uploaded_files",
        None
    )


    return redirect(
        url_for(
            "claim"
        )
    )


# ============================================================
# ERROR HANDLERS
# ============================================================

@app.errorhandler(413)
def file_too_large(error):

    return (
        "File is too large. "
        "Maximum allowed size is 25 MB.",
        413
    )


# ============================================================
# RUN
# ============================================================

if __name__ == "__main__":

    print("")
    print("=" * 60)
    print("CLAIMEASE AI")
    print("=" * 60)
    print("Project location:")
    print(BASE_DIR)
    print("")
    print("Upload folder:")
    print(UPLOAD_FOLDER)
    print("")
    print("Supported claim types:")

    for key, config in CLAIM_TYPES.items():

        print(
            f"  {key} -> {config['name']}"
        )

    print("=" * 60)
    print("")

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )