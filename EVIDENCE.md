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

- Starting commit:
b12a8644876cc3417899586daa258bd6c9656c0f

- Reused lab files, tests and examples:
calculator.py, test_calculator.py, README.md, check.sh

- Feature branch and PR: name:
feature_branch
URL: https://github.com/Splatraw/calculator/tree/feature_branch
PR file: evidence/Stage_1_evidence_PR.pdf

- Self-review:
New files have been created and pushed to github tests still pass succesfully.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test:
R1, R5
file:test_calculator
function:test_divide_zero

- Expected result and actual failure:
should return "ERROR" for zero division test, Instead code fails due to ZeroDivisionError

- Before/fix commits:
hash: 6f873a0ab0b1a4a577b68a86330e9c8f2403f897,
hash: 474403556aa9278506c83fd962e2c00b467d85b9

- Failing/passing local runs:
command:./check.sh,
fail path:evidence/Issue_zero_divide.png,
passing path:evidence/Fixed_zero_divide.png

- Failing/passing CI runs:
URL: https://github.com/Splatraw/calculator/pull/5,
File: evidence/Stage_2_evidence_PR.pdf

- CI diagnosis:
Triggered by push on github

- Cause and implementation fix:
Added test for Zero division, then fixed code to check for zero division in calculator.py

## 3. Repeatable checks and local hook

- Common check script:
./check.sh

- Prerequisites and hook installation:
Requires python3 with pytest installed.

- Blocked commit attempt:
evidence/hook_failing_commit.txt

- Permitted commit after the fix:
evidence/Hook_successful_commit.png
hash: 904633619b1e31152b65bdff30aa88e9bbbe7b42

- Hook limitations and independent CI checks:
Hooks are not shared with clones due to not being tracked with Git.
Independant CI checks ensures other contributers without a hook cannot commit faulty code.

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs:
python3 batch_runner.py data/normal.csv evidence/results_normal.csv
output:
row,status,result,error_code
1,OK,5,
2,OK,6,
3,OK,-6,
4,OK,3.5,
5,OK,3.75,
6,OK,-3.0,

python3 batch_runner.py data/mixed.csv evidence/results_mixed.csv
output:
row,status,result,error_code
1,OK,5,
2,ERROR,,DIVISION_BY_ZERO
3,OK,20,
4,ERROR,,UNKNOWN_OPERATION
5,ERROR,,INVALID_NUMBER
6,OK,2.5,
7,OK,3.25,
8,ERROR,,INVALID_NUMBER

- Container build/run commands and image tag:
build: docker build -t batch-calculator:v1 .
run: docker run --rm -v "$(pwd)/data:/app/data" -v "$(pwd)/results:/app/results" batch-calculator:v1 data/normal.csv results/normal-results.csv

- Input/output transfer:
Input files are given to the Docker container using bind mounts, allowing access without keyboard input. result directory is mounted between container and computer so files do not need to be copied out of the container into the computer.

- Mixed-run interpretation:
success record: evidence/Docker_succeeded.png
error record: evidence/Docker_errors.png

- Python version and Docker environment:
python 3.12-slim
podman 4.9.3

## 5. Container checks in CI during development

- Checked-out source commit and CI run:
hash:83c320dc3e262b870bc85334c8cc8f2d5d26abbb
evidence/Docker_commit.pdf

- Test gate, image build and smoke-test outcomes:
smoke test: evidence/Smoke_test_pass.png
Adjusted docker file to include pytest and test files. The docker file still works if running with past tests.
build: docker build -t calculator .
run image: docker run --rm --entrypoint pytest calculator -v
Running image with smoke_test: evidence/Smoke_test_Docker_image.png

- Smoke fixture and expected-output check:
The smoke test uses pytest to check the calculator functions can calculate multiple inputs simultaneously. The tests call process_calculation() with different inputs and compare the returned results against the expected outputs.

- Failure handling:
Updated docker file again to include stage which checks if tests are passed before creating image.
evidence: evidence/Docker_testing_before_image_creation.png
Updated .github/workflows/ci.yml to include testing the creation of a docker image, preventing pushing to main (Failing CI) if failed creation.

## 6. Reproduction notes

- Checkout tested during development:
hash: 38a7a74dcdfabeb9e2ad9a3e5e9f8d99e88d4a12

- Documented setup and commands tried:
commands used to build and test the application:
1. Install dependencies: python -m pip install -r requirements-dev.txt
2. Run the Python tests: python3 -m pytest -v
3. Build Docker image: docker build -t calculator .
4. Run inside Docker: docker run --rm calculator
5. Run pytest inside Docker container: docker run --rm --entrypoint pytest calculator -v
README contains setup and execution instructions.

- Outcome and any limitations:
Application succesfully passed tests locally on python and on docker, the automated tests checked the calculator's functions, input validation and errors.

The Docker image successfully built and runs.

The GitHub CI workflow also runs both the Python tests and Docker tests automatically when changes are pushed to the main branch or a pull request is created.

Limitations of this program are as follows. Reproduction depends on having Python, Docker and the required dependencies installed. Docker also requires internet when downloading the image and dependencies for the first build.


The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
