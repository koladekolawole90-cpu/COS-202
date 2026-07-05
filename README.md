# COS202 — Friday to Monday Assignment (01/07/2026)

Two Python 3 console programs, no external dependencies.

| # | File | What it does |
|---|------|--------------|
| 1 | `mc_calculator.py` | Mathematical Calculator (MC): `+ - / \ * ^ % C OFF` |
| 2 | `ppc_calculator.py` | Personal Pocket CGPA Calculator (PPC): computes semester GPA from course scores using `if/elif` selection statements |

Requires only Python 3.6+ (standard library `os` module, nothing to `pip install`).

---

## 1. Push this to your own GitHub repo

If you already have the `COS202` repo created on GitHub, run this from inside this folder:

```bash
cd cos202
git init
git add .
git commit -m "Solutions 1 & 2: MC calculator and PPC CGPA calculator"
git branch -M main
git remote add origin https://github.com/koladekolawole90-cpu/COS202.git
git push -u origin main
```

If the repo doesn't exist yet, create it first at github.com/new (name it `COS202`, no README/gitignore so it's empty), then run the block above.

---

## 2. Clone and run on WSL (Ubuntu)

On a fresh clone (e.g. to prove it works end-to-end for your screenshots):

```bash
cd ~
git clone https://github.com/koladekolawole90-cpu/COS202.git
cd COS202
python3 --version        # confirm Python 3 is present
python3 mc_calculator.py
python3 ppc_calculator.py
```

If `python3` isn't found on WSL:

```bash
sudo apt update
sudo apt install -y python3
```

---

## 3. Screenshot checklist (for the manual/documentation)

For each program, capture:

1. The startup menu screen.
2. A completed operation showing the result (e.g. MC: `12 + 8` → `20`; PPC: a 2–3 course GPA computation with the results table and classification).
3. An error path handled gracefully (e.g. MC: divide by zero; PPC: invalid score like `150`).
4. The `OFF` exit message.

Save screenshots into a `screenshots/` folder in the repo, e.g.:

```bash
mkdir screenshots
# move/save your .png files here
git add screenshots/
git commit -m "Add screenshots"
git push
```

---

## 4. Notes on the code (for your report)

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
