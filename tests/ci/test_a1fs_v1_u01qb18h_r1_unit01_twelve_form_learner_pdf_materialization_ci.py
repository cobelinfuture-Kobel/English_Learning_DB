from __future__ import annotations

import json
from pathlib import Path

import pytest

from product.a1fs_v1_2_1 import (
    u01qb18h_r1_unit01_twelve_form_learner_pdf_materialization as r1,
)


def _student_form(ordinal: int) -> dict:
    scenes = []
    activities = []
    q = 0
    for scene_number in range(1, 5):
        ref = f"TEST-SCENE-{ordinal:02d}-{scene_number:02d}"
        scenes.append(
            {
                "scene_number": scene_number,
                "scene_ref_id": ref,
                "situation_family": "TEST_FAMILY",
                "setting": f"SCHOOL_LIBRARY_{scene_number}",
            }
        )
        rows = (
            (
                "READING",
                "select_one",
                ["a", "an", "the"],
                (
                    "Scene: School Library | Scene words: book, apple | "
                    "Relationship: in | I can see a book. Target phrase: ___ book."
                ),
                "Choose the correct article for the target phrase.",
            ),
            (
                "READING",
                "select_one",
                ["a small bag", "an small bag"],
                "Scene: School Library | Target phrase: ___ small bag.",
                "Choose the correct noun phrase.",
            ),
            (
                "WRITING",
                "ordered_tokens",
                [],
                (
                    "Scene: School Library | Example: a small book | "
                    "Words: bag | blue | a | Task focus: word order"
                ),
                "Put the target phrase in the correct order.",
            ),
            (
                "WRITING",
                "short_text",
                [],
                (
                    "Scene: School Library | use: a/an | noun: apple | "
                    "Task focus: phrase construction"
                ),
                "Write the complete noun phrase from the cues.",
            ),
            (
                "SPEAKING",
                "practice_only",
                [],
                (
                    "Scene: School Library | Scene words: apple, bag | "
                    "Relationship: near | Example: This is a bag. | "
                    "Your turn: This is ___ ______. | Word: apple | "
                    "Task focus: scene description"
                ),
                "Complete the sentence frame, then say it aloud.",
            ),
        )
        for skill, mode, options, stimulus, prompt in rows:
            q += 1
            activities.append(
                {
                    "question_number": f"Q{q:02d}",
                    "skill": skill,
                    "scene_ref_id": ref,
                    "setting": f"SCHOOL_LIBRARY_{scene_number}",
                    "stimulus": stimulus,
                    "prompt": prompt,
                    "options": options,
                    "response_mode": mode,
                    "capture_enabled": skill != "SPEAKING",
                    "practice_only": skill == "SPEAKING",
                }
            )
    return {
        "unit_id": "UNIT01",
        "form_id": f"U01-FORM-{ordinal:02d}",
        "form_ordinal": ordinal,
        "learner_mode": "FRESH_SEQUENTIAL_REPLAY",
        "learner_id": "PRIVATE_TEST_LEARNER_SHOULD_NEVER_RENDER",
        "scene_count": 4,
        "learner_visible_activity_count": 20,
        "skill_counts": {"READING": 8, "WRITING": 8, "SPEAKING": 4},
        "scenes": scenes,
        "activities": activities,
    }


def _forms() -> list[dict]:
    return [
        {
            "form_ordinal": ordinal,
            "form_id": f"U01-FORM-{ordinal:02d}",
            "student_form": _student_form(ordinal),
        }
        for ordinal in range(1, 13)
    ]


def test_renderer_projects_learner_text_without_engineering_scene_metadata():
    rendered = r1.render_form_html(_student_form(1))
    assert "Unit 01" in rendered
    assert "Form 01" in rendered
    assert "School Library 1" in rendered
    assert "PRIVATE_TEST_LEARNER_SHOULD_NEVER_RENDER" not in rendered
    assert "TEST-SCENE-01-01" not in rendered
    assert "scene_ref_id" not in rendered
    assert "learner_id" not in rendered
    assert "Scene words:" not in rendered
    assert "Relationship:" not in rendered
    assert "Task focus:" not in rendered
    assert "noun:" not in rendered
    assert "SCHOOL_LIBRARY" not in rendered
    assert "School Library" in rendered


def test_renderer_suppresses_obvious_target_phrase_answer_demonstration():
    student = _student_form(1)
    rendered = r1.render_form_html(student)
    assert "I can see a book." not in rendered
    assert "Target phrase: ___ book." in rendered


def test_renderer_humanizes_phrase_construction_cues():
    rendered = r1.render_form_html(_student_form(1))
    assert "Use a or an." in rendered
    assert "Word: apple" in rendered
    assert "use: a/an" not in rendered


def test_word_order_tokens_survive_when_r4_options_are_empty():
    student = _student_form(1)
    ordered = student["activities"][2]
    assert ordered["response_mode"] == "ordered_tokens"
    assert ordered["options"] == []
    rendered = r1.render_form_html(student)
    assert '<span class="token">bag</span>' in rendered
    assert '<span class="token">blue</span>' in rendered
    assert '<span class="token">a</span>' in rendered
    assert "Words: bag" not in rendered
    assert "Example: a small book" in rendered


def test_renderer_no_longer_forces_one_page_per_scene():
    rendered = r1.render_form_html(_student_form(1))
    compact = rendered.replace(" ", "")
    assert ".scene-section{margin:007px;break-before:auto;break-inside:auto}" in compact
    assert "break-before:page" not in compact
    assert "min-height:33mm" not in compact


def test_renderer_escapes_learner_visible_text():
    student = _student_form(1)
    student["activities"][0]["prompt"] = '<script>alert("x")</script>'
    rendered = r1.render_form_html(student)
    assert "<script>alert" not in rendered
    assert "&lt;script&gt;alert" in rendered


def test_renderer_fails_closed_on_private_answer_key():
    student = _student_form(1)
    student["activities"][0]["correct_answer"] = "a"
    with pytest.raises(Exception, match="ANSWER_OR_PRIVATE_KEY_EXPORTED"):
        r1.render_form_html(student)


def test_renderer_fails_closed_on_unknown_response_mode():
    student = _student_form(1)
    student["activities"][0]["response_mode"] = "mystery_mode"
    with pytest.raises(r1.TwelveFormPdfMaterializationError, match="RESPONSE_MODE_INVALID"):
        r1.render_form_html(student)


def test_headerless_browser_uses_modern_and_legacy_flags(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    chromium = tmp_path / "chrome.exe"
    chromium.write_bytes(b"fake")
    source = tmp_path / "Form01.html"
    source.write_text("<html></html>", encoding="utf-8")
    output = tmp_path / "Form01.pdf"
    seen = {}

    class Result:
        returncode = 0
        stderr = ""

    def fake_run(command, **kwargs):
        seen["command"] = list(command)
        target = next(
            value.split("=", 1)[1]
            for value in command
            if str(value).startswith("--print-to-pdf=")
        )
        Path(target).write_bytes(b"%PDF-1.4\n" + b"x" * 1500)
        return Result()

    monkeypatch.setattr(r1.subprocess, "run", fake_run)
    result = r1._run_pdf_browser_headerless(
        chromium,
        source_html=source,
        output_path=output,
        mode="PDF",
    )
    assert "--no-pdf-header-footer" in seen["command"]
    assert "--print-to-pdf-no-header" in seen["command"]
    assert result["pdf_header_footer_suppression"] == "MODERN_AND_LEGACY_FLAGS"


def _materialize_fixture(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
):
    report_path = tmp_path / "r4.json"
    report_path.write_text(
        json.dumps(
            {
                "task_id": "TEST_R4",
                "validation_status": "TEST_PASS",
                "forms": _forms(),
            }
        ),
        encoding="utf-8",
    )
    output_root = tmp_path / "output"
    fake_chromium = tmp_path / "chrome.exe"
    fake_chromium.write_bytes(b"fake")

    monkeypatch.setattr(r1, "_validate_r4_report", lambda report: report["forms"])

    def fake_browser(_chromium, *, source_html: Path, output_path: Path, mode: str):
        assert mode == "PDF"
        ordinal = source_html.stem
        payload = b"%PDF-1.4\n" + ordinal.encode("ascii") + b"\n" + (b"x" * 1400)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(payload)
        return {
            "mode": "PDF",
            "source_name": source_html.name,
            "output_name": output_path.name,
            "bytes": len(payload),
            "pdf_header_footer_suppression": "TEST",
        }

    result = r1.materialize_twelve_form_pdfs(
        r4_report_path=report_path,
        output_root=output_root,
        chromium_path=fake_chromium,
        browser_runner=fake_browser,
        pdf_page_counter=lambda _path: 4,
    )
    return output_root, result


def test_fullfix_materializes_twelve_pdfs_with_reviewable_manifest(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    output_root, result = _materialize_fixture(tmp_path, monkeypatch)

    assert result["validation_status"] == r1.PASS_STATUS
    assert result["schema_version"] == r1.MANIFEST_SCHEMA_VERSION
    assert result["form_count"] == 12
    assert result["materialized_html_count"] == 12
    assert result["materialized_pdf_count"] == 12
    assert result["machine_preflight_pass_count"] == 12
    assert result["human_visual_review_pass_count"] == 0
    assert result["human_visual_review_fail_count"] == 0
    assert result["human_visual_review_pending_count"] == 12
    assert result["human_pedagogical_review_pass_count"] == 0
    assert result["human_pedagogical_review_fail_count"] == 0
    assert result["human_pedagogical_review_pending_count"] == 12
    assert result["unit01_form01_12_pdf_acceptance"] == (
        "PENDING_HUMAN_VISUAL_PEDAGOGICAL_REVIEW"
    )
    assert result["unit01_product_d0_closeout"] is False
    assert result["questionbank_modified"] is False
    assert result["new_question_items_authored"] == 0
    assert result["scene_authority_modified"] is False
    assert result["production_database_modified"] is False
    assert result["unit02_to_unit24_modified"] is False
    assert result["a2_unlocked"] is False

    pdfs = sorted((output_root / "pdf").glob("Form*.pdf"))
    htmls = sorted((output_root / "html").glob("Form*.html"))
    assert [path.name for path in pdfs] == [f"Form{i:02d}.pdf" for i in range(1, 13)]
    assert [path.name for path in htmls] == [f"Form{i:02d}.html" for i in range(1, 13)]
    assert len({row["pdf_sha256"] for row in result["artifacts"]}) == 12
    assert all(row["human_visual_review"] == "PENDING" for row in result["artifacts"])
    assert all(row["human_pedagogical_review"] == "PENDING" for row in result["artifacts"])
    assert all(row["human_review_defect_codes"] == [] for row in result["artifacts"])
    assert all(row["human_review_evidence_pdf_sha256"] is None for row in result["artifacts"])

    manifest = json.loads((output_root / r1.MANIFEST_NAME).read_text(encoding="utf-8"))
    assert manifest["materialized_pdf_count"] == 12
    assert manifest["unit01_final_pdf_acceptance"] == (
        "PENDING_HUMAN_VISUAL_PEDAGOGICAL_REVIEW"
    )


def test_manifest_records_sha_bound_form01_human_failure(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    output_root, result = _materialize_fixture(tmp_path, monkeypatch)
    form01_sha = result["artifacts"][0]["pdf_sha256"]
    manifest_path = output_root / r1.MANIFEST_NAME

    reviewed = r1.record_human_review(
        manifest_path=manifest_path,
        form_ordinal=1,
        expected_pdf_sha256=form01_sha,
        visual_review="FAIL",
        pedagogical_review="FAIL",
        defect_codes=[
            "LOCAL_FILE_URI_EXPOSED",
            "LEARNER_ENGINEERING_METADATA_EXPOSED",
        ],
        reviewed_at="2026-08-14T15:30:00Z",
    )

    form01 = reviewed["artifacts"][0]
    assert form01["human_visual_review"] == "FAIL"
    assert form01["human_pedagogical_review"] == "FAIL"
    assert form01["human_review_evidence_pdf_sha256"] == form01_sha
    assert form01["human_review_defect_codes"] == [
        "LEARNER_ENGINEERING_METADATA_EXPOSED",
        "LOCAL_FILE_URI_EXPOSED",
    ]
    assert reviewed["human_visual_review_fail_count"] == 1
    assert reviewed["human_visual_review_pending_count"] == 11
    assert reviewed["human_pedagogical_review_fail_count"] == 1
    assert reviewed["unit01_form01_12_pdf_acceptance"] == "FAIL_HUMAN_REVIEW"
    assert reviewed["unit01_final_pdf_acceptance"] == (
        "BLOCKED_FORM_PDF_HUMAN_REVIEW_FAILURE"
    )
    assert reviewed["unit01_product_d0_closeout"] is False


def test_manifest_rejects_stale_pdf_review(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    output_root, _result = _materialize_fixture(tmp_path, monkeypatch)
    with pytest.raises(r1.TwelveFormPdfMaterializationError, match="STALE_HUMAN_REVIEW_PDF_SHA256"):
        r1.record_human_review(
            manifest_path=output_root / r1.MANIFEST_NAME,
            form_ordinal=1,
            expected_pdf_sha256="0" * 64,
            visual_review="PASS",
            pedagogical_review="PASS",
            reviewed_at="2026-08-14T15:30:00Z",
        )


def test_unchanged_materialization_reuses_pdf_and_preserves_human_review(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    output_root, first = _materialize_fixture(tmp_path, monkeypatch)
    form01_sha = first["artifacts"][0]["pdf_sha256"]
    r1.record_human_review(
        manifest_path=output_root / r1.MANIFEST_NAME,
        form_ordinal=1,
        expected_pdf_sha256=form01_sha,
        visual_review="FAIL",
        pedagogical_review="FAIL",
        defect_codes=["OLD_PDF_DEFECT"],
        reviewed_at="2026-08-14T15:30:00Z",
    )

    _, second = _materialize_fixture(tmp_path, monkeypatch)
    form01 = second["artifacts"][0]
    assert form01["human_visual_review"] == "FAIL"
    assert form01["human_pedagogical_review"] == "FAIL"
    assert form01["human_review_defect_codes"] == ["OLD_PDF_DEFECT"]
    assert form01["human_review_evidence_pdf_sha256"] == form01_sha
    assert form01["human_reviewed_at"] == "2026-08-14T15:30:00Z"
    assert form01["render_action"] == "REUSED"


def test_fullfix_rejects_duplicate_pdf_outputs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
):
    report_path = tmp_path / "r4.json"
    report_path.write_text(json.dumps({"forms": _forms()}), encoding="utf-8")
    fake_chromium = tmp_path / "chrome.exe"
    fake_chromium.write_bytes(b"fake")
    monkeypatch.setattr(r1, "_validate_r4_report", lambda report: report["forms"])

    def identical_pdf(_chromium, *, source_html: Path, output_path: Path, mode: str):
        payload = b"%PDF-1.4\n" + (b"same" * 400)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(payload)
        return {
            "mode": mode,
            "source_name": source_html.name,
            "output_name": output_path.name,
        }

    with pytest.raises(r1.TwelveFormPdfMaterializationError, match="PDF_SHA256_NOT_DISTINCT"):
        r1.materialize_twelve_form_pdfs(
            r4_report_path=report_path,
            output_root=tmp_path / "output",
            chromium_path=fake_chromium,
            browser_runner=identical_pdf,
            pdf_page_counter=lambda _path: 1,
        )


def test_canonical23_reviewed_source_positions_and_answer_isolation(monkeypatch):
    import re
    from collections import Counter
    from copy import deepcopy

    reviewed = r1._CANONICAL23_ARTICLE_PROJECTION
    assert len(reviewed) == 23
    assert Counter(key[0] for key in reviewed) == {1: 4, 2: 7, 3: 6, 11: 2, 12: 4}
    assert len({value[0] for value in reviewed.values()}) == 18
    # Simulate the R2R1 context-restoration hook. The final projection must not
    # depend on suppressing it globally, because PF05 still needs its evidence.
    monkeypatch.setattr(r1, "_clean_stimulus", lambda item: item["stimulus"])
    for (ordinal, number, scene), (item_id, source, cue, prompt) in reviewed.items():
        activity = {
            "question_number": number, "scene_ref_id": scene, "skill": "READING",
            "response_mode": "select_one", "options": ["the", "an", "a"],
            "stimulus": source,
            "prompt": "Choose the correct article for the target phrase in this scene.",
        }
        original = deepcopy(activity)
        card = r1._activity_html(activity, int(number[1:]), form_ordinal=ordinal)
        assert r1._safe_text(cue) in card
        assert r1._safe_text(prompt) in card
        assert "first mention" in prompt.casefold()
        assert item_id not in card
        assert cue.count("___") == 1
        target = r1._target_phrase(source)
        assert target
        assert re.search(r"\b(?:a|an)\s+" + re.escape(target) + r"\b", cue, re.I) is None
        assert card.count('class="choice"') == 3
        assert activity == original
        with pytest.raises(r1.TwelveFormPdfMaterializationError, match="CANONICAL23_SOURCE_DRIFT"):
            r1._activity_html(dict(activity, stimulus=source + " changed"), 1, form_ordinal=ordinal)
    assert reviewed[(2, "Q06", "U01-MA-HOME-01")][2] == "First mention: ___ cat."


def test_canonical23_does_not_remove_known_reference_context(monkeypatch):
    original = "I can see a book. The book is on the desk. Target phrase: ___ book."
    monkeypatch.setattr(r1, "_clean_stimulus", lambda item: item["stimulus"])
    activity = {
        "question_number": "Q02", "scene_ref_id": "UNRELATED-SCENE", "skill": "READING",
        "response_mode": "select_one", "options": ["a", "an", "the"],
        "stimulus": original, "prompt": "Choose the article for a known reference.",
    }
    assert r1._canonical23_article_projection(activity, 1) is None
    card = r1._activity_html(activity, 2, form_ordinal=1)
    assert r1._safe_text(original) in card

def test_canonical23_accepted_replay_rejects_wrong_hash_before_render(tmp_path, monkeypatch):
    from product.a1fs_v1_2_1 import (
        u01qb18h_r2r1_unit01_systemic_learner_facing_fullfix as fullfix,
    )

    report = tmp_path / "r4.json"
    report.write_text("{}", encoding="utf-8")

    def unexpected(**kwargs):
        pytest.fail("wrong-hash replay must not reach materializer")

    monkeypatch.setattr(fullfix, "materialize_twelve_form_pdfs", unexpected)
    with pytest.raises(fullfix.SystemicLearnerFacingFullFixError,
                       match="CANONICAL23_ACCEPTED_R4_SHA_MISMATCH"):
        fullfix.materialize_canonical23_accepted_replay(
            r4_report_path=report, output_root=tmp_path / "output",
        )


def test_canonical23_accepted_replay_uses_existing_presentation_chain(tmp_path, monkeypatch):
    import hashlib
    import re
    from product.a1fs_v1_2_1 import (
        u01qb18h_r2r1_unit01_systemic_learner_facing_fullfix as fullfix,
    )

    forms = _forms()
    student = forms[0]["student_form"]
    old_scene = student["scenes"][0]["scene_ref_id"]
    new_scene = "U01-MA-FOOD-01"
    student["scenes"][0]["scene_ref_id"] = new_scene
    for activity in student["activities"]:
        if activity["scene_ref_id"] == old_scene:
            activity["scene_ref_id"] = new_scene
    for index in (0, 1):
        activity = student["activities"][index]
        _, original, _, _ = r1._CANONICAL23_ARTICLE_PROJECTION[
            (1, activity["question_number"], new_scene)
        ]
        activity.update(stimulus=original, options=["a", "an", "the"],
                        prompt="Choose the correct article for the target phrase in this scene.")
    for index, noun, article in ((2, "apple", "an"), (7, "bed", "a"), (12, "cat", "a")):
        student["activities"][index]["stimulus"] = (
            f"Words: {noun} | {article} | Task focus: word order"
        )
        student["activities"][index + 2]["stimulus"] = (
            f"Example: This is {article} {noun}. | Your turn: This is ___ ______. | Word: tree"
        )
    student["activities"][19]["stimulus"] = (
        "Example: This is a dog. | Your turn: This is ___ ______. | Word: park"
    )
    report = tmp_path / "r4.json"
    report.write_text(json.dumps({"forms": forms}), encoding="utf-8")
    digest = hashlib.sha256(report.read_bytes()).hexdigest()
    monkeypatch.setattr(fullfix, "CANONICAL23_ACCEPTED_R4_SHA256", digest)
    monkeypatch.setattr(r1, "_validate_r4_report", lambda value: value["forms"])

    def unexpected_replay(**kwargs):
        pytest.fail("accepted replay mode must not run the selector")

    monkeypatch.setattr(fullfix.r4, "materialize_full_replay", unexpected_replay)
    chrome = tmp_path / "chrome.exe"
    chrome.write_bytes(b"fake")
    output = tmp_path / "output"

    def fake_browser(_chromium, *, source_html, output_path, mode):
        output_path.write_bytes(b"%PDF-1.4\n" + source_html.stem.encode() + b"x" * 1500)
        return {"mode": mode}

    result = fullfix.materialize_canonical23_accepted_replay(
        r4_report_path=report, output_root=output, chromium_path=chrome,
        browser_runner=fake_browser, pdf_page_counter=lambda _: 4,
    )
    assert result["canonical23_presentation_status"] == fullfix.CANONICAL23_REPLAY_PRINT_STATUS
    assert result["actual_r4_replay_executed"] is False
    assert result["materialized_pdf_count"] == 12
    assert hashlib.sha256(report.read_bytes()).hexdigest() == digest
    for ordinal in range(1, 13):
        html = (output / "html" / f"Form{ordinal:02d}.html").read_text(encoding="utf-8")
        assert html.count(".scene-section:last-of-type{break-inside:avoid;page-break-inside:avoid}") == 1
        if ordinal == 1:
            cards = re.findall(r'<article class="activity">.*?</article>', html, re.S)
            assert len(cards) == 20
            assert "I can see ___ apple." in cards[0]
            assert "Choose the article for the first mention." in cards[0]
            for position in (5, 10, 15):
                assert "Example:" not in cards[position - 1]
                assert "Your turn: This is ___ ______." in cards[position - 1]
            assert "Example: This is a dog." in cards[19]
            assert "break-after:avoid-page;page-break-after:avoid" in html
        else:
            assert "Example: This is a bag." in html
    manifest = json.loads((output / r1.MANIFEST_NAME).read_text(encoding="utf-8"))
    assert manifest["actual_r4_replay_executed"] is False
    assert manifest["canonical23_accepted_r4_sha256"] == digest
    assert manifest["human_visual_review_pending_count"] == 12
