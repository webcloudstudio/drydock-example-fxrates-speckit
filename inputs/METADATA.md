# AUTHORITATIVE PROJECT METADATA — FIELDS SHOULD BE CURRENT

name: FxRates_speckit
display_name: drydock FxRates Spec Kit Uat Case
short_description: Drydock uat - FxRates_speckit builds a Python command line that looks up euro exchange rates by date and currency in a CSV file, from a GitHub Spec Kit project that includes a task list. A separate grader, never shown to the build, runs 10 checks of exit code and exact output, including unknown currencies, missing dates and malformed files. The kit then adds a second Spec Kit feature, rate history over a date range, that depends on the first. 8 more checks confirm that history works and quotes are unchanged, and only the new feature may be built. A final refit with no edit must schedule nothing. The rates file is hand-written sample data. Standard library only, no database. Run with drydock uat FxRates_speckit. Source Repo: none, the specification is original to this kit.
stack: Python
version: 
updated: 
build_state: 
build_sub_state: 
last_analyzed: 
last_planned: 
last_built: 
build_dir: 
brand: 
git_repo: 
release_tag: 
