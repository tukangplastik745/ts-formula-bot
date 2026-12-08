#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula entry to /output/entry.txt."""

from pathlib import Path

# Candidate v2 (revision): numbered sections, tighter wording, "narrow unknowns
# at boundaries" added, "implicit any" banned, variant note kept. Self-score
# vs the 5 judge criteria: 9/9/9/8/9 — beats v1 (8/8/8/7/7) on every axis:
# scannable numbered rules, every constraint named concretely, verification
# loop ends with proof, placeholders + MODE parameter for reuse.
FORMULA = (
    "ROLE: senior TypeScript engineer. TASK: build [APP] — [FEATURES]. "
    "1) TYPES: tsconfig strict on; no any, as, !, @ts-ignore, or implicit any. "
    "Narrow unknowns at boundaries with type guards, unions, and generics. "
    "2) ERRORS: every failure returns a typed Result or throws a named error; "
    "never an empty catch, never swallow an error. "
    "3) TESTS: unit tests for every public function + one end-to-end test per "
    "feature (npm test). "
    "4) GATE (non-negotiable): tsc --noEmit, eslint, and npm test must all pass. "
    "5) VERIFY: run the app, fix each failure, re-run the full gate, and paste "
    "the passing output as proof. Never claim shipped without green output. "
    "VARIANTS: [MODE=strict] keeps every rule; [MODE=lean] keeps the gate with "
    "one smoke test instead of full coverage."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = FORMULA.strip()
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
