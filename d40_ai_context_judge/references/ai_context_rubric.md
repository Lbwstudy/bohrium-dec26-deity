# Contextual AI-Feature Judgment Rubric (ai-53cb5f80)

## Core Principle: Form Trigger != Editorial Defect
Deterministic scripts only flag surface forms. Editorial judgment requires verifying **discourse function** in the surrounding manuscript context.

## Decision Matrix (Binary Only: `应修改` vs `应保留`)
| Feature Category | Judge `应保留` When... | Judge `应修改` When... |
|-|-|-|
| Parallel / Numbered Lists | Enumerating experimental steps, inclusion criteria, or parallel hypotheses | Mechanically padding a single simple point into artificial 3-part symmetry |
| Contrastive Framing | Contrasting actual baseline vs proposed method or positive vs negative controls | Fabricating dramatic rhetorical contrast (`不仅是X，更是Y`) without data difference |
| Hedging / Qualifiers | Bounding sample size, generalizability, statistical uncertainty, or negative results | Stacked empty disclaimers (`在一定程度上或许可能略微`) adding zero precision |
| Emphasis / Transitions | Signposting a genuine turning point or methodological constraint | Hollow throat-clearing (`值得注意的是`, `it is worth noting`, `delve into`, `groundbreaking`) |
| Author-Locked / Quoted Text | Always `应保留` regardless of surface phrasing | Never `应修改` |

## Anti-Over-Editing Checklist (Prevent Severe False Positives)
1. Does removing/flagging this harm a definition, causal condition, or limitation scope? -> `应保留`.
2. Does the candidate report a negative or null result (`no significant difference`)? -> `应保留`.
3. Did we accidentally write a rewritten paragraph? -> DELETE rewrite; keep only `handling_direction`.

## Binary Decision Calibration (T = 0.4*R + 0.2*V + 0.4*S)
- Output ONLY `"应修改"` or `"应保留"` per candidate anchor; never rewrite source text or expand candidate scope.
- **应保留**: Enumerated method steps, explicit definition clauses, or evidence-bounded comparative statements.
- **应修改**: Empty transitional filler or ungrounded intensifiers lacking evidentiary backing.
