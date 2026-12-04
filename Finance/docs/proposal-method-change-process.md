# Proposal: how the method is changed — 4 Dec 2026

**Status: proposal, nothing applied.** No skill, `CLAUDE.md`, `docs/iaf-reference-notes.md` or settings file has been changed. Every item below waits for the user's decision on its exact wording.

**Question (user, 4 Dec 2026):** skills are changed on the fly. Review the skills, propose a solution, and evaluate how it changes the process and the results. The lesson to stop: skills being changed on the fly, which happened again while the rule against it was being written.

## 1. The problem

The skills are the rulebook. The threads that use them also rewrite them, during a run and in reaction to the case at hand, often minutes after a dispute. Three things follow:

- **A change is fitted to one case.** It is made to fix the result in front of us, without testing it on the other analyses or against theory.
- **The rulebook drifts.** Documents are built on different versions of the method, so verdicts move because the method moved, not because a company or a market did.
- **The thinking is skipped.** In a dispute the thread first defends its numbers ("the arithmetic is correct"), then gives in and produces a burst of proposals and rule changes. Neither step asks the only useful question: which assumption is wrong, and how do we know?

**The same pattern on 4 Dec, in this session.** The user listed what should change. The thread turned the list straight into rule text in three files (`CLAUDE.md`, `iaf-valuation`, `update-chain`) without agreeing the wording, while writing the rule meant to stop exactly that. The user stopped it; all three files were put back to the last commit.

## 2. What the review found (git history and rule text, read-only)

**How often the method changes**

| Measure | Figure |
|---|---|
| Commits that touched a skill (`SKILL.md`) since 1 Oct 2026 | 43 |
| Of which in the two weeks 16–29 Nov | 21 |
| `iaf-valuation` revisions since 4 Oct | 14; the revision counter reached 2026-10-04.13 on one day |
| Skill changes committed together with a document run | 7 of 43 |
| Documents today built on an older revision of their skill | 23 (update check, 4 Dec) |

**Where the changes come from**

| # | Cause | Where | Example |
|---|---|---|---|
| R1 | The rules tell a thread to change a skill at once | `CLAUDE.md` line 74: "When asked to save or change a skill, do it without asking first" | Every request in passing becomes a rule in the same turn |
| R2 | User input is to update "the skill or document accordingly" | `CLAUDE.md` line 78 | A remark in a discussion becomes method: "what happened to forward looking" (27 Nov) became the pending-deal rule, written into `iaf-valuation` in the same commit as the SED run |
| R3 | No place to put a doubt | — | The only outlet for a suspected weakness is to act on it: a rule change or a proposal list |
| R4 | No stance for a disputed result | — | The Vår discussions of 3 Dec: arithmetic defended for two hours, then a switch to accepting it was all wrong and a screen of proposals |
| R5 | The git rule expects skill changes inside runs | `CLAUDE.md`, git "When": "commit the files that run changed (… and any skill or script it changed)" | Skill changes bundled into document commits (7 of 43) |
| R6 | The method can also change inside one document | No rule against it | Vår v1.3 switched its decision exit from asset NAV to Oslo P/E × FCF inside the document after the dispute |
| R7 | Text rules are not enforced | — | 4 Dec: rules written to three files in the same thread that should have forbidden it |

**The path that already works.** HY 2026-11-29.3: a review document made proposals, the user approved them, and only then was the skill changed. The proposal makes that the only path.

## 3. Proposed solution

Seven items. Items 1–4 change `CLAUDE.md`, item 5 changes the `update-chain` brief, item 6 adds one file, item 7 is a permission setting. The `iaf-valuation` skill and the market skills get no new wording: `CLAUDE.md` governs them all, and every subagent reads it first.

### Item 1 — `CLAUDE.md` line 74 (replace)

Now:
```
- When asked to save or change a skill, do it without asking first.
```
Proposed:
```
- **Skills change only in a change step the user approves (user, 4 Dec 2026).** When the user asks
  for a change to a skill, CLAUDE.md or `docs/iaf-reference-notes.md`, show the exact new wording as
  before/after text in the chat first. Write it only after the user approves that wording, then bump
  the revision, read it back, and commit it on its own.
```

### Item 2 — `CLAUDE.md` line 78 (replace the end)

Now:
```
  critically, extract what is sensible, and update the skill or document accordingly.
```
Proposed:
```
  critically, extract what is sensible, and update the document accordingly. A point about the
  method goes to `docs/method-issues.md`; it never changes a skill.
```

### Item 3 — `CLAUDE.md`, new block after line 78

```
- **Use, don't change, the method (user, 4 Dec 2026).**
  - Every run (analysis, update, news, review, subagent, scheduled) uses the skills, CLAUDE.md and
    `docs/iaf-reference-notes.md` read-only. It never edits them and never proposes edits to them.
  - A document is decided on the method as written. If a run thinks the method fits a case badly,
    it may show the alternative as a labelled sensitivity, never as the decision, and states the
    doubt as a caveat in the document.
  - A suspected method weakness gets one line in `docs/method-issues.md` (date, where seen, what,
    who raised it, why it may be the method rather than an input, status) and is told to the user.
    The run then goes on with its task. It writes no proposals.
  - **Deep analysis, only when the user asks,** as its own task and a static review
    (`docs/review-<topic>.md`, no size budget), built in this order:
    1. the trigger: what was seen, where, the disputed figures, who raised it;
    2. theory first: what established valuation theory and practice say, from cited sources
       outside this workspace, before reading our framework;
    3. the method as written, with its explicit and implicit assumptions;
    4. each assumption behind the disputed result: source, support, and the result if it is wrong;
    5. independent evidence (market, peers, transactions, company data, third-party work); our own
       model reproducing itself is not evidence;
    6. competing explanations, at least the user's, the method's and one more, each tested, with
       the confidence in what survives;
    7. what we do not know;
    8. findings: method weakness, input error or case-specific, and which documents each affects;
    9. options for the user with their consequences. Nothing is applied; a chosen option goes
       through the change step.
- **Assumptions before answers (user, 4 Dec 2026).**
  - A result holds only on its assumptions. Name the few that drive it, how well each is
    supported, and the result if each is wrong. Never claim that everything has been checked.
  - When the user disputes a result, find the assumption that would make the user right and test
    it against evidence outside our model. Re-running our own model or arithmetic shows only that
    it is consistent with itself; it is not an answer.
  - When a result says the market is far wrong, look first for what of ours could be wrong, and
    say it.
  - When an error is found, neither defend nor give in: find its root cause, what it changes and
    what it does not, and what is still unknown, before changing anything.
```

### Item 4 — `CLAUDE.md`, git rule (the "When:" bullet)

Now:
```
    (the document, `docs/update-register.md`, `docs/log/register-log.md`, and any skill or
    script it changed).
```
Proposed:
```
    (the document, `docs/update-register.md`, `docs/log/register-log.md`, and any model script it
    changed; a run changes no skill). A skill change is committed on its own, after the change step.
```

### Item 5 — `update-chain` skill, the Mode B brief (one new item after the "workspace rules" item)

```
   - CLAUDE.md "use, don't change, the method" and "assumptions before answers": name the
     assumptions that drive the result; no edit to, or proposal for, any skill; a suspected method
     weakness goes in the return, and the orchestrating session writes it to docs/method-issues.md;
```
With revision 2026-12-02.2 → 2026-12-04.1 and this change note:
```
Change note 2026-12-04.1 (user, 4 Dec 2026): briefs carry CLAUDE.md's "use, don't change, the
method" and "assumptions before answers". A subagent reports a suspected method weakness in its
return; the orchestrating session logs it in docs/method-issues.md. No method or figure changes.
```

### Item 6 — new file `docs/method-issues.md`

An index like the company overview, not a register document: it triggers no run.
```
# Method issues

Suspected weaknesses in the method (skills, IAF framework), recorded by runs and by the user. A
line here changes nothing: the method changes only through the change step in CLAUDE.md, after a
deep analysis when the user asks for one.

| # | Date | Seen in | What was seen | Raised by | Why it may be the method | Status | Reference |
|---|---|---|---|---|---|---|---|
| 1 | 3 Dec 2026 | var-analysis v1.2–v1.3 | Exit equity NOK 6.6 a share against sustainable FCF NOK 1.9 (28% equity yield) for an investment-grade producer paying > NOK 5 a year; the user holds the dividend sustainable and the return near 30%. v1.3 switched its decision exit to Oslo P/E × FCF inside the document | User | The exit rule for continuing producers on Track B (asset NAV less all claims at face) | Deep analysis asked: `review-iaf-exit-2.md` to be redone from scratch; its proposals C1–C6 not applied | docs/review-iaf-exit-2.md |
```

### Item 7 — `.claude/settings.json`, a technical guard (separate decision; a permissions change)

Every write to these files asks the user first; unattended runs and subagents cannot change them:
```json
"ask": [
  "Edit(/.claude/skills/**)", "Write(/.claude/skills/**)",
  "Edit(/CLAUDE.md)", "Write(/CLAUDE.md)",
  "Edit(/docs/iaf-reference-notes.md)", "Write(/docs/iaf-reference-notes.md)"
]
```
- The exact path syntax is to be confirmed against the Claude Code documentation before writing.
- It does not stop a script run through the shell from writing these files, so items 1–5 still matter.
- The user adds it, or approves it when it is written.

## 4. How it changes the process

| Step | Today | With the proposal |
|---|---|---|
| User makes a remark about the method in a discussion | Often written into a skill in the same turn | Recorded in `method-issues.md`; the discussion goes on |
| User asks for a skill change | Written at once (line 74) | Exact wording shown first; written only after approval; committed on its own |
| A run finds the method fits a case badly | May change the skill or switch the method in the document (Vår v1.3) | Decides on the method as written; shows the alternative as a labelled sensitivity; states the caveat; logs the issue |
| User disputes a result | Arithmetic defended, then capitulation and proposals | The assumption that would make the user right is named and tested against outside evidence |
| Suspected framework weakness | Proposals in the same thread (review-iaf-exit-2: C1–C6) | Deep analysis in its own task when the user asks, theory first, options only |
| Subagents and scheduled runs | Could change skills | Report the issue in the return; with item 7, cannot write skills at all |

**Expected volume.** Skill changes fall from roughly ten a week in late November to a few decided batches a month. More decisions land on the user, by design.

**How four past changes would have gone**

| Case | What happened | Under the proposal |
|---|---|---|
| Pending-deal rule (27 Nov, SED–Ventura) | A user remark became an IAF rule in the SED run's commit | SED decided on the method as written, with the combined company as a labelled sensitivity; the remark logged; the rule written only after the user approved its wording |
| "In plain terms" box (26 Nov) | A user remark about dense reports became a layout rule at once | Same result, one step later: the wording shown and approved first |
| HY spread and loss (29 Nov) | Review, user approval, then the skill change | Unchanged: already the target path |
| Vår exit (3 Dec) | The exit method switched inside the document (v1.3); a review with six proposals written in the same flow | v1.3's P/E exit shown as a sensitivity only, with the caveat; issue logged; deep analysis when the user asks, theory first |

## 5. How it changes the results

- **More stable, comparable verdicts.** A verdict moves because prices, reports or baselines moved, not because a rule moved that week. Fewer documents end up on mixed revisions (23 today).
- **Less outcome-driven method.** A change is tested across the whole book and against theory before it is made, instead of being fitted to the case at hand or to whoever pushed hardest.
- **Disputes end in tested assumptions.** The result of a dispute is a stated assumption, its evidence and a sensitivity, not a new rule.
- **The cost:** a case hit by a real method flaw keeps a questioned verdict until the review is done and decided. The caveat and the sensitivity show the size of the doubt in the meantime. Vår is in that position now.

## 6. Risks and limits of this proposal

| Risk | Why it matters | Mitigation |
|---|---|---|
| Rules alone do not change behaviour | They did not on 4 Dec | Item 7 adds a hard stop for edits; the stance in item 3 has to show in the answers, and the user will see when it does not |
| A known flaw hides behind "sensitivity only" | The decision figure can stay wrong while everyone knows it | The caveat must sit next to the verdict, with the sensitivity's figure. Open question below: whether such a verdict is labelled "under review" |
| `method-issues.md` becomes a dumping ground | Many lines, none resolved | Status per line; the user picks what goes to a deep analysis |
| Slower fixes of real errors | A wrong method stays in use longer | The user can ask for a deep analysis at once; nothing in the proposal delays that |
| The 9-step deep analysis is itself a template | A template can be followed mechanically | Its point is the order: theory and assumptions before our framework, and the user's explanation tested, not rebutted |
| The guard does not cover shell writes | A script could still change a skill | The rule forbids it; a review of commits touching skills shows any breach |

## 7. Decisions for the user

1. Items 1–6: accept, change or drop each, on the exact wording above.
2. Item 7 (the permission guard): yes or no.
3. Whether a verdict with an open method issue is labelled "under review" next to the verdict.
4. Vår in the meantime: leave v1.3 as it stands, or return its decision to the method as written with v1.3's exit as a sensitivity. Nothing is done to Vår until the user decides.
5. `review-iaf-exit-2.md`: redone from scratch, with nothing implemented, as the first deep analysis under the new process once the process is agreed.

## 8. If accepted

One change step: the approved items written, read back and checked; one commit (`rules: …`) on its own; then a push. Item 7 is applied only on its own approval.
