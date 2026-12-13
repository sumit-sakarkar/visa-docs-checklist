<p align="center">
  <img src="assets/banner.svg" alt="visa-docs-checklist: US visa and green card document checklists and deadline calculator, a Claude Agent Skill" width="100%">
</p>

<h1 align="center">visa-docs-checklist: US Visa &amp; Green Card Document Checklists and Deadline Calculator (Claude Skill)</h1>

<p align="center">
  <b>A Claude Code / Claude Agent Skill that turns your immigration situation into a document checklist and a dated timeline: H-1B transfer, extension and layoff grace period, F-1 OPT and STEM OPT, cap-gap, PERM and I-140, EB-2 NIW, I-485, I-751, I-90 and N-400. It includes a zero-dependency deadline calculator with calendar (.ics) export.</b>
</p>

<p align="center">
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-22c55e"></a>
  <img alt="Python 3.8+" src="https://img.shields.io/badge/python-3.8%2B-3776ab">
  <img alt="Zero dependencies" src="https://img.shields.io/badge/dependencies-0-f97316">
  <img alt="Claude Agent Skill" src="https://img.shields.io/badge/Claude-Agent%20Skill-d97757">
  <img alt="skill-lint low risk" src="https://img.shields.io/badge/skill--lint-low%20risk-34d399">
  <img alt="Not legal advice" src="https://img.shields.io/badge/not-legal%20advice-ef4444">
</p>

<p align="center">
  <a href="#-quick-start">Quick start</a> ·
  <a href="#-what-it-covers">What it covers</a> ·
  <a href="#-guides">Guides</a> ·
  <a href="#-example-conversation">Example</a> ·
  <a href="#-deadline-calculator">Deadline calculator</a> ·
  <a href="#%EF%B8%8F-guardrails">Guardrails</a> ·
  <a href="#-faq">FAQ</a>
</p>

<p align="center">
  🛠️ Want a skill for your own task? Try the free <a href="https://sumit-sakarkar.github.io/claude-skill-builder/"><b>Claude Skill Builder</b></a>: turn a prompt into a security-checked Claude skill. More skills: <a href="https://sumit-sakarkar.github.io/">sumit-sakarkar.github.io</a>
</p>


---

> **Not legal advice.** This skill gives general information and checklists. Immigration outcomes depend on facts it can't see. Always confirm with an immigration attorney, your employer's counsel or your school's DSO before you file or travel.

## Why this exists

Most immigration trouble isn't about complex law. It's about **a missed date or a missing document**: a 60-day grace period counted from the wrong day, a STEM OPT application filed after the EAD expired, a PERM certification that lapsed before the I-140 was filed. When I searched public Claude skill collections, I found no skill that covers immigration at all.

Ask Claude *"I got laid off on H-1B, what now?"* or *"my OPT ends in May, what do I need?"* and this skill:

1. Works out which process you're in, and which dates matter.
2. **Computes the windows and deadlines with a script**, not mental math, and flags anything overdue or due within 30 days.
3. Builds a tick-box **document checklist** that says who provides each item (you, your employer, your school).
4. Lists the questions to take to your attorney or DSO, and the official pages to check for current fees.

## 🚀 Quick start

```bash
git clone https://github.com/sumit-sakarkar/visa-docs-checklist ~/.claude/skill-quarantine/visa-docs-checklist
# optional but recommended: vet it first with https://github.com/sumit-sakarkar/skill-lint
mkdir -p ~/.claude/skills && cp -R ~/.claude/skill-quarantine/visa-docs-checklist ~/.claude/skills/
```

Then ask Claude about your situation. The skill loads automatically.

## 🗂️ What it covers

| Area | Processes | Checklist file |
|---|---|---|
| **Work visas** | H-1B cap registration and petition, H-1B transfer (portability), extension, amendment, layoff and 60-day grace period, O-1A / O-1B | [`references/employment-visas.md`](references/employment-visas.md) |
| **Students** | F-1 post-completion OPT, STEM OPT extension (I-983), unemployment days, cap-gap | [`references/student-visas.md`](references/student-visas.md) |
| **Green cards** | PERM → I-140 → I-485, EB-2 NIW, EB-1A, family I-130, I-751 removal of conditions, I-90 renewal | [`references/green-card.md`](references/green-card.md) |
| **Citizenship** | N-400 naturalization (5-year and 3-year marriage route) | [`references/green-card.md`](references/green-card.md) |
| **Travel** | Visa stamping documents (DS-160), travel while I-485 or H-1B is pending, advance parole, I-94 checks | [`references/travel-and-stamping.md`](references/travel-and-stamping.md) |

## 📚 Guides

Standalone, plain-English answers to the most-searched US immigration timing questions. Each one has a short answer first, a worked date example, a checklist and official sources.

| Guide | Answers |
|---|---|
| [H-1B layoff: the 60-day grace period](docs/h1b-layoff-60-day-grace-period.md) | When the grace period starts and ends, your four options, and what to collect now |
| [H-1B transfer document checklist](docs/h1b-transfer-document-checklist.md) | What you and your new employer need, and when you can start work |
| [OPT and STEM OPT application timeline](docs/opt-and-stem-opt-application-timeline.md) | Filing windows, I-983, E-Verify, unemployment days, cap-gap |
| [Green card checklist: PERM, I-140, I-485](docs/green-card-document-checklist-perm-i140-i485.md) | Documents for each stage, the 180-day I-140 deadline, AC21 job changes, NIW and EB-1A |
| [N-400: when can I file?](docs/n400-early-filing-90-day-rule.md) | The 90-day early filing date, trips abroad, the citizenship document checklist |

## 💬 Example conversation

> **You:** I got laid off on H-1B. Last day was March 13, 2027. My I-94 is good until 2028. What now?

> **Claude (with visa-docs-checklist):**
> *General information, not legal advice. Confirm with an immigration attorney before you act.*
>
> **Most urgent:** your grace period ends on **12 May 2027** (60 days after your last day of employment; your I-94 date is later, so it doesn't cut it short). Before then, a new employer must **file** an H-1B transfer, or you file a change of status, or you leave the US.
>
> | Date | Event |
> |---|---|
> | 2027-05-12 | Grace period after job loss ends |
> | 2028-09-30 | I-94 authorized stay ends |
>
> **Collect now:** termination letter showing your last day · final pay stubs · all I-797s · latest I-94 · passport · degree evaluation…
>
> **Ask your attorney:** Have you already used a grace period in this validity period? Is your I-140 old enough to keep your priority date?

## 📅 Deadline calculator

`scripts/visa_deadlines.py` takes a small JSON file of the dates you know and prints a timeline. Each date comes with the rule it's based on, and the rules are cited in [`references/deadline-rules.md`](references/deadline-rules.md).

```bash
python3 scripts/visa_deadlines.py me.json                 # markdown timeline
python3 scripts/visa_deadlines.py me.json --ics dates.ics # import into Google/Apple/Outlook calendar (30-day alarms)
python3 scripts/visa_deadlines.py --fields                # every supported field
```

```json
{"status": "H-1B", "employment_end": "2026-12-05", "i94_expiry": "2028-06-30",
 "passport_expiry": "2027-04-10", "h1b_first_start": "2022-10-01"}
```

| Date | Days | Flag | Event | Rule |
|---|---:|---|---|---|
| 2026-10-10 | -63 | OPEN | Passport has under 6 months left | R-PASSPORT |
| 2027-02-03 | 53 | SOON | Grace period after job loss ends | R-GRACE |
| 2027-10-02 | 294 | | Latest date to file PERM or I-140 for 1-year extensions past 6 years | R-AC21-106 |
| 2028-10-01 | 659 | | H-1B/L 6-year limit reached | R-6YR |

**Rules it computes:** the 60-day grace period (capped at the I-94 date), the 240-day extension rule, the H-1B 6-year limit with recapture, AC21 365-day timing, the OPT and STEM OPT filing windows, the 180-day STEM extension, the OPT unemployment limit (90 or 150 days), cap-gap to April 1, the 180-day PERM validity, I-485 portability at 180 days, EAD renewal, I-90, the I-751 90-day window, N-400 90-day early filing, and passport validity.

The exit code is `1` when something is overdue or due within 30 days, which is handy for a reminder script.

## 🛡️ Guardrails

- Every answer opens with a one-line "not legal advice" note.
- Claude never says "you're in status" or "you're eligible". It states the general rule and what would change it.
- It doesn't quote fees or processing times as fact; it links to the official page.
- It **escalates to an attorney** on red flags: prior overstay, unauthorized work, arrests, visa refusals, removal proceedings, RFEs or NOIDs, the J-1 two-year rule, or gaps in status.
- It refuses to help misrepresent facts.
- It asks only for dates and status types, never A-numbers, receipt numbers, passport numbers or SSNs.

## 🧪 Tests

```bash
python3 tests/run_tests.py
```

20 checks against hand-computed dates, including leap-day N-400 eligibility, the 240-day rule, recapture, a grace period cut short by the I-94 date, past milestones vs missed deadlines, input validation and .ics export. Scanned with [skill-lint](https://github.com/sumit-sakarkar/skill-lint): no BLOCK or FAIL, risk low. The only warning is this README's own install command.

## ❓ FAQ

**How long is the H-1B grace period after a layoff?**
Up to 60 consecutive days after your last day of employment, or until your I-94 end date if that's sooner. It's available once per authorized validity period. The calculator computes the exact date.

**When can I apply for STEM OPT?**
In the 90 days before your current OPT EAD expires, and within 60 days of your DSO's recommendation. If you file on time, you can keep working for up to 180 days while it's pending.

**When can I file my N-400?**
Up to 90 days before you reach 5 years as a permanent resident, or 3 years if you're married to and living with a US citizen.

**What documents do I need for an H-1B transfer?**
Your passport, I-94, all previous I-797 approvals, recent pay stubs and your degree evidence. Your new employer provides the LCA, the I-129 and the fees. See the [full checklist](docs/h1b-transfer-document-checklist.md).

**When must the I-140 be filed after PERM approval?**
Within 180 days, the validity period of the labor certification. See the [green card guide](docs/green-card-document-checklist-perm-i140-i485.md).

**Is this legal advice?**
No. It's a checklist and date tool built from public rules, with sources cited. Use it to prepare for a conversation with your attorney or DSO, not to replace one.

**Does it cover other countries?**
Not yet. It covers the US only. Contributions for other countries' processes are welcome.

## 🤝 Contributing

Rules change. If a date rule, form or checklist item is out of date, open an issue with a link to the official source. New processes are welcome too; please add a test with hand-checked dates.

## 📄 License

MIT. See [LICENSE](LICENSE).

<sub>Keywords: H-1B layoff 60 day grace period, H-1B transfer checklist, STEM OPT timeline, I-983, OPT unemployment days, PERM I-140 180 days, N-400 90 day early filing, H-1B checklist, H-1B transfer documents, H-1B grace period calculator, OPT STEM OPT deadline, cap-gap, green card document checklist, PERM I-140 I-485, EB-2 NIW, N-400 eligibility date, I-751, immigration deadline tracker, Claude skill, Claude Code skill, Agent Skills, AI immigration assistant.</sub>
