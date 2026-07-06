# COS202 — Mathematical Calculator & Personal Pocket CGPA Calculator

Assignment: Friday to Monday Assignment (01/07/2026)

Two Python 3 console programs, no external dependencies.

| # | File | What it does |
|---|------|--------------|
| 1 | `mc_calculator.py` | Mathematical Calculator (MC): `+ - / \ * ^ % C OFF` |
| 2 | `ppc_calculator.py` | Personal Pocket CGPA Calculator (PPC): computes semester GPA from course scores using `if/elif` selection statements |

Requires only Python 3.6+ (standard library `os` module, nothing to `pip install`).

---

## How to run

```bash
git clone https://github.com/koladekolawole90-cpu/COS-202.git
cd COS-202
python3 mc_calculator.py
python3 ppc_calculator.py
```

If `python3` isn't found:

```bash
sudo apt update
sudo apt install -y python3
```

---

## Screenshots

See the [`screenshots/`](./screenshots) folder for:
- Startup menu (both programs)
- A completed operation with result
- An error path handled gracefully (divide by zero, out-of-range score)
- The `OFF` exit message

---

## Notes on the code

**MC (`mc_calculator.py`)**
- Menu-driven loop; input validated with `try/except ValueError` so bad input never crashes the program.
- `/` is true division, `\` is floor division, `^` is exponentiation, `%` is modulus.
- Divide-by-zero and modulus-by-zero are caught explicitly and reported instead of crashing.
- `C` clears the last result; `OFF` exits.

**PPC (`ppc_calculator.py`)**
- Uses `if / elif / else` selection statements (as required) in two places:
  - `get_grade_point(score)` — maps a 0–100 score to a letter grade and grade point (5-point scale).
  - `classify_cgpa(gpa)` — maps the computed GPA to a class of degree.
- Loops through however many courses the user enters, collecting units + score per course, then computes:
  `GPA = sum(grade_point * units) / sum(units)`
- Includes an in-app grading-scale reference (`[2]` on the menu) so it's genuinely "pocket" — no need to remember the scale.

Both programs are deliberately simple console tools per the assignment spec (not scientific/complex calculators).
