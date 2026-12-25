#!/usr/bin/env bash
# One command builds the aligned courseware from the single source (course_data.py, content_t1..t6.py,
# data_labs.py, mock_data.py): the deck (.pptx + .pdf), the Lesson Plan and Learner Guide (.docx + .pdf,
# with page-numbered Tables of Contents), the LG Markdown mirror, the six lab folders and the prompts page.
# The assessment papers are NOT rebuilt here (build_assessment_course.py; never change the questions unasked).
# The FG and AP are built by the wsq-fg-ap skill from ../fgap/course_md.py.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
PY="${PY:-/usr/local/bin/python3}"; SOFFICE="${SOFFICE:-soffice}"
REPO="$(cd "$HERE/../../../.." && pwd)"; CW="$REPO/courseware"
SHORT="$($PY -c "import sys; sys.path.insert(0, '$HERE'); import course_data as C; print(C.SHORT_TITLE)")"
VER="$($PY -c "import sys; sys.path.insert(0, '$HERE'); import course_data as C; print(C.VERSION)")"
PPT="$CW/$SHORT-$VER.pptx"; LP="$CW/LP-$SHORT.docx"; LG="$CW/LG-$SHORT.docx"

echo "==> Deck"
"$PY" "$HERE/build_slides.py"
"$SOFFICE" --headless --convert-to pdf --outdir "$CW" "$PPT" >/dev/null 2>&1
echo "==> Slide images for the Learner Guide figures"
rm -rf "$HERE/_render"; mkdir -p "$HERE/_render"
pdftoppm -r 110 -png "$CW/$SHORT-$VER.pdf" "$HERE/_render/s"
echo "==> Lesson Plan, Learner Guide, labs"
"$PY" "$HERE/build_lesson_plan.py"
"$PY" "$HERE/build_learner_guide.py"
"$PY" "$HERE/build_labs.py"
echo "==> PDFs (pass 1), page-numbered TOC, PDFs (pass 2)"
for f in "$LP" "$LG"; do "$SOFFICE" --headless --convert-to pdf --outdir "$CW" "$f" >/dev/null 2>&1; done
"$PY" "$HERE/inject_toc.py" "$LP" "${LP%.docx}.pdf" 2
"$PY" "$HERE/inject_toc.py" "$LG" "${LG%.docx}.pdf" 2
for f in "$LP" "$LG"; do "$SOFFICE" --headless --convert-to pdf --outdir "$CW" "$f" >/dev/null 2>&1; done
"$PY" "$HOME/.claude/skills/wsq-courseware/scripts/toc_settle.py" "$LP" "$LG"
echo "==> Gates"
"$PY" "$HOME/.claude/skills/wsq-courseware/scripts/front_matter_check.py" "$CW" || true
"$PY" "$HOME/.claude/skills/tertiary-ppt-design/ensure_transitions.py" "$PPT" --check || true
( cd "$REPO" && rm -f labs.zip && zip -qr labs.zip labs prompts -x '*.DS_Store' )
echo "==> Done"; ls -1 "$CW"/*.pptx "$CW"/*.docx "$CW"/*.pdf
