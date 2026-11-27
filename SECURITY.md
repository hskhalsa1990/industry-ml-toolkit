# Security policy
* Report vulnerabilities privately to the maintainer (Harpreet Singh) rather than in a public issue.
* The project reads only local files; it makes no network calls. Model files are `joblib` pickles - **only load models you trained yourself** (pickle can execute code).
* CI runs with read-only permissions (`contents: read`) and pinned major versions of actions.
