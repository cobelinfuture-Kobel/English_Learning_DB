from __future__ import annotations

from product.a1fs_v1_2_1 import u05far3_learner_facing_practice_materialization_contract as far3


REPORT = far3.build_report()


def test_u05_far3_preserves_full_far2_denominator():
    assert REPORT["status"] == far3.STATUS
    assert REPORT["practice_slot_denominator"] == 1632
    assert REPORT["core_grammar_slot_count"] == 480
    assert REPORT["ket_adapted_slot_count"] == 672
    assert REPORT["dictation_slot_count"] == 480
    assert REPORT["reader_study_slot_count"] == 360


def test_u05_far3_contracts_all_fourteen_ket_families():
    assert REPORT["ket_family_contract_count"] == 14
    assert REPORT["audio_required_family_count"] == 5
    assert REPORT["visual_required_family_count"] == 3


def test_u05_far3_requires_gpt56_authorship_and_review_without_materializing_content():
    assert REPORT["required_gpt56_review_field_count"] == 6
    assert REPORT["learner_facing_items_materialized"] is False
    assert REPORT["python_learner_facing_authoring_allowed"] is False


def test_u05_far3_guards_against_artifact_proliferation():
    assert REPORT["final_learner_facing_authority_file_cap"] == 3


def test_u05_far3_stops_before_actual_learner_facing_materialization():
    assert REPORT["next_short_step"] == far3.NEXT_SHORT_STEP

def test_u05_productive96_operator_grant_is_bounded():
    assert REPORT["productive96_successor_author_model"] == "GPT-6.2"
    assert REPORT["productive96_successor_authorized_slot_count"] == 96
    assert REPORT["productive96_automatic_admission"] is False


def _review_fixture():
    legacy = {key: "PASS" for key in far3.EXPECTED_REVIEW_FIELDS - {"author_model"}}
    row = {
        "author_model": "GPT-6.2",
        "practice_id": "U05-FAR7-KET-0241",
        "source_slot_id": "U05-FAR2-KET-0241",
        "task_family": "SHORT_COMMUNICATIVE_EMAIL",
        "learner_facing_content": {"prompt": "synthetic fixture"},
        "response_contract": {"type": "FREE_TEXT"},
        "answer_binding_or_rubric": {"fixture": True},
        "legacy_review_history": {"author_model": "GPT-5.6 Sol", **legacy},
        **{key: "SUPERSEDED" for key in legacy},
    }
    row["successor_review"] = {
        "authorization_id": far3.PRODUCTIVE96_AUTHORIZATION_ID,
        "reviewer_model": "GPT-6.2",
        "reviews": {key: "PASS" for key in far3.PRODUCTIVE96_REVIEW_DIMENSIONS},
        "evidence_refs": ["synthetic-test-fixture-only"],
        "content_sha256": far3.productive96_content_digest(row),
    }
    return row


def test_u05_productive96_successor_review_accepts_only_bound_current_content():
    contract = far3._load(far3.FAR3_PATH)
    assert far3.validate_ket_authored_review(_review_fixture(), contract) == "GPT-6.2"


def test_u05_productive96_successor_review_rejects_adversarial_cases():
    import pytest
    contract = far3._load(far3.FAR3_PATH)
    for defect in ("stale", "outside", "slot", "family", "model", "pending", "missing_review",
                   "legacy_pass", "missing_history", "missing_evidence", "wrong_reviewer"):
        row = _review_fixture()
        if defect == "stale":
            row["learner_facing_content"]["prompt"] = "changed"
        elif defect == "outside":
            row["practice_id"] = "U05-FAR7-KET-0240"
        elif defect == "slot":
            row["source_slot_id"] = "U05-FAR2-KET-0242"
        elif defect == "family":
            row["task_family"] = "PERSONAL_INTERVIEW"
        elif defect == "model":
            row["author_model"] = "Other model"
        elif defect == "pending":
            row["successor_review"]["reviews"]["semantic"] = "PENDING"
        elif defect == "missing_review":
            row.pop("successor_review")
        elif defect == "legacy_pass":
            row["gpt56_semantic_review"] = "PASS"
        elif defect == "missing_history":
            row.pop("legacy_review_history")
        elif defect == "missing_evidence":
            row["successor_review"]["evidence_refs"] = []
        else:
            row["successor_review"]["reviewer_model"] = "GPT-5.6 Sol"
        with pytest.raises(far3.U05FAR3Error):
            far3.validate_ket_authored_review(row, contract)


def test_u05_productive96_grant_cannot_auto_admit_or_expand():
    import copy
    import pytest
    contract = far3._load(far3.FAR3_PATH)
    for key in ("python_authoring_allowed", "automatic_admission_allowed", "scope_expansion_allowed"):
        modified = copy.deepcopy(contract)
        modified["productive96_successor_authorship"][key] = True
        with pytest.raises(far3.U05FAR3Error):
            far3.validate_productive96_authorization(modified)
