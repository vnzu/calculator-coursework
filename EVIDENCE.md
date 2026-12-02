# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: `5d608625c47eb7bee9a80ffb29dc36c6edb3cd84`
- Reused lab files, tests and examples: `.git/`, `.github/`, `.pytest_cache/`, `__pycache__/`, `data/`, `.gitignore`, `batch_calculator.py`, `batch_runner.py`, `calculator.py`, `check.sh`, `DOCKERFILE`, `exam.uraz`, `HANDOVER.md`, `math_exam.py`, `requirements-dev.txt`, `run.sh`, `test_calculator.py`
- Feature branch and PR:
  - Feature branch: `coursework`
  - PR: https://github.com/vnzu/calculator-coursework/pull/2, `evidence/pr-initial.png`
- Self-review: [what you checked in the diff and the outcome]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test:
  - Requirement: `R1`
  - Retained test: `test_batch_calculator.py::test_add`
- Expected result and actual failure: `("OK", 10, "")` should be returned but instead `NotImplementedError` is raised. At this point `process_calculation` has not been implemented
- Before/fix commits:
  - Before: `078835431510084b338d6d2952b4bd042c3e8a06`
    - Note: `test_batch_calculator.py::test_add` had to be corrected (in commit `078835431510084b338d6d2952b4bd042c3e8a06` containing only the corrected test) from checking that the result was the string `"10"` to the float/integer `10` as I was in the process of writing `process_calculation`. The newly corrected test was run before `process_calculation` was finished with the draft of `process_calculation` commented out (with `NotImplementedError` still being raised) but was not committed. The test wasn't changed again before commit `4b7710c9759fbb3587450fc487c83e0d291451ee`
  - Fix: `4b7710c9759fbb3587450fc487c83e0d291451ee`
- Failing/passing local runs:
  - Failing run: `evidence/local-before.txt`
  - Passing run: `evidence/local-after.txt`
- Failing/passing CI runs:
  - Failing CI run:
    - URL: https://github.com/vnzu/calculator-coursework/actions/runs/46747371688
    - Commit: `078835431510084b338d6d2952b4bd042c3e8a06`
    - Saved file: `evidence/ci-before.png`
  - Passing CI run:
    - URL: https://github.com/vnzu/calculator-coursework/actions/runs/46753797864
    - Commit: `4b7710c9759fbb3587450fc487c83e0d291451ee`
    - Saved file: `evidence/ci-after.png`
- CI diagnosis:
  - Event: `push`
  - Runner: `ubuntu-latest`
  - Job: `tests`
  - Failed step: `Run the tests`
  - Log message: 
    - NotImplementedError: Complete process_calculation for the coursework
    - batch_calculator.py:21: NotImplementedError
- Cause and implementation fix: The CI run failed because `process_calculation` was not implemented and raised `NotImplementedError`. I fixed this by implementing `batch_calculator.py::process_calculation` using the original calculator functions. The retained test was not changed between the before and fix commit

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
