# Presio Skills

Open, practical AI skills for finding work and presenting your experience clearly.

This repository contains reusable skills for career workflows such as reviewing a resume against a person's own public work, planning a focused job search, preparing for interviews, and asking for referrals respectfully. The skills are designed to work across compatible AI assistants; they are not tied to a single model or to Presio accounts.

## Available skills

| Skill | What it helps with |
| --- | --- |
| [resume-proof-review](skills/resume-proof-review/SKILL.md) | Compare a resume with user-confirmed public profiles and work samples, then give evidence-linked feedback. |
| [resume-job-fit-review](skills/resume-job-fit-review/SKILL.md) | Map a resume to a specific job description and identify evidence-backed strengths and gaps. |
| [job-search-planner](skills/job-search-planner/SKILL.md) | Turn a target role, constraints, and experience into a practical weekly search plan. |
| [company-culture-research](skills/company-culture-research/SKILL.md) | Research an employer's culture against a candidate's priorities with source-linked findings and verification questions. |
| [career-search](skills/career-search/SKILL.md) | Help people run their own career searches, judge results, spot scams, and refine queries. Distinct from career-search-research, which delivers a researched answer. |
| [career-search-research](skills/career-search-research/SKILL.md) | Research career questions with targeted searches and source checks to inform a job-search plan. |
| [job-post-review](skills/job-post-review/SKILL.md) | Check a job listing for clarity, consistency, and verifiable details before the user applies. |
| [referral-request-writer](skills/referral-request-writer/SKILL.md) | Draft specific, respectful referral requests based on a role and the user's real fit. |
| [interview-prep](skills/interview-prep/SKILL.md) | Build evidence-based interview stories and practice questions without inventing achievements. |
| [professional-profile-review](skills/professional-profile-review/SKILL.md) | Improve a user's LinkedIn or portfolio profile for clarity and consistency with their experience. |
| [application-follow-up-writer](skills/application-follow-up-writer/SKILL.md) | Draft polite, context-aware follow-ups after applying or interviewing. |

## Install

Copy a skill folder into the skills directory supported by your AI assistant. For example, in assistants that load project-level Agent Skills, copy the selected folder under the project-level .agents/skills/ directory. Then start a conversation by describing the task and provide the files or links the skill needs.

Each skill is self-contained in its own folder and can be installed independently.

## Principles

- Keep the user in control of what files, accounts, and public profiles are inspected.
- Cite the source for factual findings and distinguish evidence from inference.
- Never claim public evidence proves a person's complete experience or ability.
- Never invent responsibilities, metrics, credentials, or contributions.
- Treat private information and unrelated search results as out of scope.
- Keep Presio references optional and relevant to the user's request.

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for the skill format and review expectations.

## License

MIT. See [LICENSE](LICENSE).
