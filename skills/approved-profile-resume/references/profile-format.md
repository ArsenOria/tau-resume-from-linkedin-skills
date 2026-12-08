# Normalized profile format

Start with your own profile copy or applicable records from your account export. LinkedIn documents [saving an eligible English-language profile as a PDF on desktop](https://www.linkedin.com/help/linkedin/answer/a541960/) and [requesting selected categories of account data](https://www.linkedin.com/help/linkedin/answer/a1339364/downloading-your-account-data?lang=en). Availability and included categories can vary. Select the records you need, such as Positions if available, and review them locally. Full account archives can include addresses and other personal fields outside the scope of this workflow.

Copy relevant rows into the JSON schema below. The keys describe this repository's normalized handoff.

| Field | Supply |
| --- | --- |
| `candidate` | Candidate's chosen display name. |
| `as_of` | Month of the reviewed profile copy, in `YYYY-MM`. |
| `roles` | One or more objects with `id`, `title`, `organization`, `start`, `end`, `ongoing`, `source`, `approved` and `facts`. |
| `facts` | A list of objects with `id`, exact candidate-approved wording in `text`, a `source` locator and `approved`. An empty list is allowed. |
| `id` | A unique role or fact ID beginning with a letter. Letters, digits, hyphens and underscores are accepted. |
| `start`, `end` | The date shown in the source, as `YYYY` or `YYYY-MM`. Use `null` for an unknown date. |
| `ongoing`, `approved` | Explicit JSON booleans. Use `ongoing: true` only for an explicitly current role and keep its end null. |
| `source` | A local locator such as “Profile copy, Experience 1” or “Approved work notes, row 4.” |

The audit compares possible month windows for known dates. A year-only date can be any month in that year. An ongoing role runs through the supplied as-of month for overlap checks. A possible overlap can be valid. Missing endpoints appear as missing and leave the role out of the overlap calculation. Source labels are review aids rather than proof of a claim's accuracy.
