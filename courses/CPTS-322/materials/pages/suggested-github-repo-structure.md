# Suggested GitHub Repo Structure

## Suggested GitHub Repository Structure for your project

<div>

All code, reports, Minutes of meetings, slides, and demo videos must be uploaded to the GitHub repository.

------------------------------------------------------------------------

## Suggested GitHub Repository Structure

    Project_Name/
    │
    ├── README.md                      # What, why, how, demo, team, setup
    ├── CONTRIBUTING.md                 # How we work: branches, PRs, code style
    ├── .gitignore                      # OS/IDE/build artifacts ignored
    ├── LICENSE                         # If applicable
    │
    ├── docs/                           # All non-code artifacts
    │   ├── MoM/                        # Minutes of Meeting (dated files)
    │   │   ├── MoM_2025-08-26.md
    │   │   └── TEMPLATE_MoM.md
    │   ├── Reports/                    # Requirements/Design/Final
    │   │   ├── 01_Requirements.md
    │   │   ├── 02_Design.md
    │   │   ├── 03_TestPlan.md
    │   │   └── 04_FinalReport.md
    │   ├── PresentationsVideos/        # Sprint reviews (slides + demo video links)
    │   │   ├── Sprint1.pptx
    │   │   └── Sprint1_Video.mp4 (YouTube link also acceptable)
    │   └── ProjectManagement/          # Timeline, risks, meeting schedule
    │       ├── Timeline.md
    │       ├── RiskRegister.md
    │       └── Stakeholders.md
    │
    ├── resources/                      # Learning references
    │   ├── ResearchPapers/
    │   ├── Links.md
    │   └── Tutorials.md
    │
    ├── code/                           # Main project code
    │   ├── backend/
    │   │   ├── src/
    │   │   ├── tests/
    │   │   └── README.md
    │   ├── frontend/
    │   │   ├── src/
    │   │   ├── tests/
    │   │   └── README.md
    │   ├── scripts/                    # Utilities, data loaders
    │   └── README.md
    │
    ├── tests/                          # End-to-end/integration tests
    │   └── README.md
    │
    ├── data/                           # Sample/mock data (if allowed)
    │   ├── raw/                        # Unmodified
    │   ├── processed/                  # Cleaned/transformed
    │   └── README.md                   # Document source, privacy, usage
    │
    └── .github/
        └── ISSUE_TEMPLATE/
            ├── bug_report.md
            └── feature_request.md

</div>
