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

Use the [exercise](tabletop.md) to test the decision. Update [measures](metrics.csv) afterward. Record the source and date before presenting a number. Keep real service details and evidence in your approved private workspace.

## Validate the example

From the repository root, use Python 3.10 or later. The checker runs offline with the standard library.

```sh
python3 check.py
python3 -m unittest
```

The sample prints `2 active risks | 3 milestones | 2 measures`. A failed check exits with a nonzero status.

Keep the supplied column names and fill every field. Write `Unknown` in a narrative field when evidence is missing. Each risk ID must be unique. Use `Open`, `In progress` or `Closed` for status. Every open or in-progress risk needs a roadmap action on days 1–90. Each action must reference a known risk. Give each measure distinct numerator and denominator descriptions.

These checks cover the CSV structure and references. They cannot verify evidence, confirm a recovery or establish compliance. The tests expect the supplied sample values, so keep an unchanged copy for testing.

## Reference shelf

- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework) for describing outcomes and assigning governance responsibilities.
- [CIS Controls](https://www.cisecurity.org/controls) for translating a selected outcome into implementation tasks.
- [NIST Computer Security Resource Center](https://csrc.nist.gov/publications) for checking publication versions when documenting decisions.

## License

[MIT License](LICENSE)
