# DevOps
[![Continuous Integration Ubuntu (Tests)](https://github.com/yangeiwastaken/DevOps/actions/workflows/testubuntu.yml/badge.svg)](https://github.com/yangeiwastaken/DevOps/actions/workflows/testubuntu.yml)

[![Continuous Integration Windows(Tests)](https://github.com/yangeiwastaken/DevOps/actions/workflows/testwindows.yml/badge.svg)](https://github.com/yangeiwastaken/DevOps/actions/workflows/testwindows.yml)

[![Continuous Integration MAC (Tests)](https://github.com/yangeiwastaken/DevOps/actions/workflows/testmac.yml/badge.svg)](https://github.com/yangeiwastaken/DevOps/actions/workflows/testmac.yml)

DevOps stuffs

2/12
copy devop syshealth.py from test

3/12
added discord webhook notification function for syshealth
created project: DOSAK (Dev Ops Swiss Army Knife)
features planned (for now):
health- check cpu, ram and disk usage, check open port and process (DONE)
yaml parser done 
api monitor
log grep

4/12
I JUST BUILD MY FIRST DOCKER IMAGE
I JUST BUILD A CI/CD PIPELINE

6/12
Implemented DevSecOps into the pipeline, currently trying to troubleshoot why container security test (Trivy) failed (FIXED)

Why Trivy scanning failed for previous commits?

Reasons: PIP included SBOM file and has the old version metadata and the Trivy trusted it even though the image already installed the clean version of setuptools, making it a false positive

FIX: just delete the bom.cdx.json file in the pip vendor folder

7/12 
implement caching and os matrix for my test.yml pipeline, with the status badge on this readme

8/12
tried to implement a reusable test logic for 3 of the os, implement utf 8 encoding to prevent windows fail

UTF 8 encoding did really fix the windows pipeline fail

added dependabot, and added ruff, pytest cov, and concurrency control
 
precommit is in this repo, remember to run "pre-commit install" per repo clone

