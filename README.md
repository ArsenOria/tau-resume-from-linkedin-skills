<p align="center">
  <a href="https://get-tau.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Tau" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Tau - Resume from LinkedIn Claude Skills</h1>

<p align="center">Check a supplied LinkedIn profile copy and draft a baseline resume from approved experience using open-source Claude skills from <a href="https://get-tau.com">Tau</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-tau-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://get-tau.com"><img alt="Tau" src="https://img.shields.io/badge/Tau-6d5dfb"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="Two local skills flag a possible overlap in a synthetic profile and show approved facts in a baseline resume. The separate Tau illustration shows matching LinkedIn Easy Apply roles."></p>

| Capability | Without <a href="https://get-tau.com">Tau</a> | With <a href="https://get-tau.com">Tau</a> |
| --- | :---: | :---: |
| Audit dates, overlaps and source locators in a supplied profile copy | ✅ | ✅ |
| Draft a baseline resume from approved profile facts | ✅ | ✅ |
| Find matching LinkedIn Easy Apply jobs using your resume | ❌ | ✅ |
| Submit approved Easy Apply applications from your LinkedIn account | ❌ | ✅ |
| Optionally tailor your resume for each LinkedIn Easy Apply application (Pro and Max) | ❌ | ✅ |

Run the local skills to prepare an experience resume from approved profile facts. You can separately provide a reviewed resume to Tau for LinkedIn Easy Apply matching. [Connect Tau](https://get-tau.com/pricing)

**Without the skill.** Copy the relevant profile rows into a local file, verify date precision and role context, and draft the Experience section using only facts you approve.

**Subscription.** On Starter ($49/month) you approve each application, up to 5 a day and 100 a month. Pro ($99/month) supports up to 10 a day and 300 a month and adds optional resume tailoring and Autopilot. Max ($199/month) supports up to 15 applications a day and includes the Pro features. The 5-day free trial requires a card and allows up to 5 applications a day. Prices exclude tax.

**Connected source.** The skills read a normalized JSON file and print Markdown. They run locally without a Tau or LinkedIn account. The hosted Tau application workflow runs separately on your connected LinkedIn account.

## Overview

Use your own reviewed LinkedIn profile copy to build a master Experience section. LinkedIn documents desktop options for [saving an eligible profile PDF](https://www.linkedin.com/help/linkedin/answer/a541960/) and [requesting selected categories of account data](https://www.linkedin.com/help/linkedin/answer/a1339364/downloading-your-account-data?lang=en). Select only relevant work-history material and copy it into the documented JSON format.

- [Profile Chronology Check](skills/profile-chronology-check/SKILL.md) reports supplied dates, possible overlaps and approval context with local locators.
- [Approved Profile Resume](skills/approved-profile-resume/SKILL.md) turns approved roles and approved statements into a baseline draft with a separate evidence map.

## Quick start

### Audit a synthetic profile and draft the Experience section

Run from the repository root with Python 3.9 or newer.

```sh
python3 skills/profile-chronology-check/scripts/audit_profile.py examples/profile.json
python3 skills/approved-profile-resume/scripts/draft_resume.py examples/profile.json
```

The [chronology audit](examples/chronology.md) reports three roles, a possible overlap and a missing end date. The [resume draft](examples/resume-draft.md) includes two approved roles and two approved facts.

### Run the installed audit

Copy the [synthetic profile](examples/profile.json) into a working folder and open Claude Code there.

> Use the profile-chronology-check skill with profile.json. Return the complete Markdown report.

> Use the approved-profile-resume skill with profile.json. Return the complete draft and evidence map.

Compare with the [examples and recorded Claude Code responses](examples/README.md).

## Install

### Install from an extracted copy

Download or clone this repository. Add the repository root as a local marketplace, then install the plugin. See the [example inputs and installed runs](examples/README.md).

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install tau-resume-from-linkedin@tau-resume-from-linkedin
```

### Install from GitHub

Run these at the Claude Code prompt. The marketplace adds both skills under one plugin.

```text
/plugin marketplace add ArsenOria/tau-resume-from-linkedin-skills
/plugin install tau-resume-from-linkedin@tau-resume-from-linkedin
```

**Portable skill package.** For a client supporting individual skill uploads, zip one skill folder with this repository's LICENSE and NOTICE. Keep its SKILL.md, scripts and references together.

<details>
<summary>Update the skills</summary>

Pull the latest commit (or re-download), then refresh the marketplace and rerun the quick start to confirm the output still matches the examples.

```sh
claude plugin marketplace update tau-resume-from-linkedin
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [Profile Chronology Check](skills/profile-chronology-check/SKILL.md) | Check the dates, possible overlaps and approvals in these supplied profile rows. | Markdown table with exact supplied dates, role approval, fact counts and source locators. |
| [Approved Profile Resume](skills/approved-profile-resume/SKILL.md) | Build a baseline Experience section from these approved profile facts. | Markdown resume draft and a separate map to reviewed role and fact evidence. |

## What to export

| Task | Report or file |
| --- | --- |
| Audit supplied work history | [Normalized profile with dates, role IDs and source locators](examples/profile.json) |
| Review chronology | [Date issues and possible overlaps](examples/chronology.md) |
| Assemble a baseline resume | [Approved experience and a private evidence map](examples/resume-draft.md) |

Copy only relevant work-history fields into the documented JSON format. Keep the original file local. Dates can be supplied as a year or month and approvals must be explicit.

## On your own or with <a href="https://get-tau.com">Tau</a>

**Local files.** Run the chronology check, confirm dates and evidence with the candidate, then draft the approved Experience section. Keep the evidence map with the review copy.

**Tau connector.** Tau matches LinkedIn Easy Apply roles and submits from your connected account. You approve each application by default. On Pro and Max you can optionally tailor the resume per application or enable Autopilot on eligible matches within your rules and plan limit. [Tau Easy Apply automation](https://get-tau.com/linkedin-easy-apply-automation)

### Connect <a href="https://get-tau.com">Tau</a>

1. Choose a [Tau plan](https://get-tau.com/pricing) and connect your account in Tau.
2. Provide your reviewed resume there.
3. Review the matching Easy Apply jobs or turn on Autopilot if your plan supports it.

See the [connection guide](connector/README.md) for workflow scope.

## Trust

The scripts read local files and make no network requests. Account exports can contain personal details. Copy only relevant work-history fields and use synthetic examples in public reports. **LinkedIn disallows software that automates site activity. Using Tau involves automation and carries a risk that LinkedIn may restrict your account.** [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a1341543)

See the [security policy](.github/SECURITY.md).

## Limits

The scripts take normalized JSON that you prepare from selected records. They preserve supplied date precision and flag possible overlaps as review candidates. The candidate must verify the timeline, approve the facts, and review the draft before sharing it. Use the Experience section as the starting point for the finished resume.

## FAQ

<details>
<summary>How do I turn my LinkedIn profile into a resume?</summary>

Save an eligible profile PDF on desktop or request applicable account data. Copy your relevant work history into the normalized profile, check the timeline and draft from approved rows. [LinkedIn profile PDF](https://www.linkedin.com/help/linkedin/answer/a541960/) · [LinkedIn account data](https://www.linkedin.com/help/linkedin/answer/a1339364/downloading-your-account-data?lang=en)

</details>

<details>
<summary>Can I use a LinkedIn data export to prepare my resume?</summary>

Use the applicable work-history records from your own archive. Review them locally, copy the necessary fields into the normalized JSON and add source locators and approvals.

</details>

<details>
<summary>Should I guess missing months or an end date?</summary>

Keep a year-only date as the supplied year and use null for unknown dates. Mark a role as ongoing only when the reviewed source says it is current.

</details>

<details>
<summary>What does an overlapping role mean?</summary>

The date windows might intersect at the supplied precision. Ask whether the jobs ran concurrently and check the original dates. Volunteer and employment roles can legitimately overlap.

</details>

<details>
<summary>How do these local skills fit with Tau?</summary>

Use the reviewed resume as a separate input to Tau for LinkedIn Easy Apply matching. Pro and Max offer optional tailoring per application. LinkedIn disallows site automation, so using Tau may lead to account restrictions. [Tau Easy Apply automation](https://get-tau.com/linkedin-easy-apply-automation)

</details>

## Sponsor <a href="https://get-tau.com">Tau</a>

Tau maintains these MIT-licensed skills. You can support the project by starring it or sharing a synthetic example of a chronology or approval issue.

## Contributing

Include a fictional profile, the command you ran, and expected and actual output. Read the [verification guide](tests/README.md).

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://get-tau.com">Tau</a> repositories

- [Tau Tailor Resume to Job Description Skills](https://github.com/ArsenOria/tau-tailor-resume-skills) — Review tailoring after approving a baseline resume.
- [Tau Cover Letter Skills](https://github.com/ArsenOria/tau-cover-letter-skills) — Prepare an evidence-backed cover letter from approved facts.
- [Tau LinkedIn Easy Apply Skills](https://github.com/ArsenOria/tau-linkedin-easy-apply-skills) — Organize facts for application forms.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://get-tau.com">Tau</a></p>
