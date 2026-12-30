# awesome-vciso

A field guide for the first security review with a leadership team. Start with one critical service, one decision and a named owner. All examples are fictional.

**Start with the decision** · [Funding request](decision.md) → [Rehearsal result](after-action.md)

IT recovered the service in 218 minutes. Finance could use it after 260. Which timestamp belongs in the executive report?

## Run a 30-minute review

| Minutes | Question | Working file |
|---|---|---|
| 0–5 | Which service cannot miss its next deadline? | [Intake](intake.md) |
| 5–15 | What have we tested and what are we assuming? | [Risk register](risks.csv) |
| 15–25 | Which option will leadership fund? | [Decision memo](decision.md) |
| 25–30 | Who brings evidence next time? | [90-day plan](roadmap.csv) |

Use the [exercise](tabletop.md) to test the decision. Update [measures](metrics.csv) afterward. A blank field means unknown. Record the source and date before presenting a number.

## Reference shelf

- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework) for describing outcomes and assigning governance responsibilities.
- [CIS Controls](https://www.cisecurity.org/controls) for translating a selected outcome into implementation tasks.
- [NIST Computer Security Resource Center](https://csrc.nist.gov/publications) for checking publication versions when documenting decisions.

Run `python3 check.py && python3 -m unittest` to validate template structure and example references. These templates support prioritization and do not establish compliance.
