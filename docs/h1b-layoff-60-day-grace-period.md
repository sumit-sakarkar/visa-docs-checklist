# H-1B Layoff: How the 60-Day Grace Period Works, Your Options and a Document Checklist

> **Short answer:** after your last day of employment, you generally have **up to 60 consecutive days, or until your I-94 end date if that's sooner**, to have a new employer file an H-1B transfer, change to another status, or leave the US. It's available once per authorized validity period. *General information, not legal advice. Talk to an immigration attorney as soon as you get notice.*

## When does the 60-day clock start?

It starts the day after your **last day of employment**: the last day you're on payroll, not the day you got notice. Severance paid as a lump sum after that date usually doesn't move it, but paid garden leave while still employed can. Ask your employer for a letter stating the exact last day.

**Worked example**

| Fact | Date |
|---|---|
| Last day of employment | 13 March 2027 |
| I-94 end date | 30 September 2028 |
| **Grace period ends** | **12 May 2027** (60 days; the I-94 date is later, so it doesn't cut it short) |

If the I-94 had ended on 30 April 2027, the grace period would end on **30 April 2027** instead.

Compute yours:

```bash
echo '{"status":"H-1B","employment_end":"2027-03-13","i94_expiry":"2028-09-30"}' > me.json
python3 scripts/visa_deadlines.py me.json --ics h1b-grace.ics
```

## Your options inside the grace period

| Option | What has to happen before the grace period ends | Can you work? |
|---|---|---|
| **H-1B transfer** to a new employer | New employer **files** the I-129 petition (H-1B portability) | Yes, from when the petition is filed (properly receipted) |
| **Change of status** (for example to H-4, B-2 or F-1) | You file the change-of-status application | Depends on the new status (B-2: no; H-4: only with an H-4 EAD) |
| **Compelling-circumstances EAD** | File I-765 with evidence of compelling circumstances (narrow; needs an approved I-140) | Once approved |
| **Leave the US** | Depart; future H-1B employers can file a consular petition | Not in the US |

## Document checklist: collect these now

**From your employer**
- [ ] Termination or layoff letter showing the **last day of employment**
- [ ] Final pay stubs, including the last full pay period
- [ ] Copies of every I-797 approval notice for you (and H-4 family members)
- [ ] If you're in a green card process: the PERM and I-140 approval notices and your priority date

**Your own**
- [ ] Passport (and its expiry date; renew it early if under 6 months)
- [ ] Most recent I-94 (download from the CBP I-94 site)
- [ ] Degree certificates, transcripts and credential evaluation
- [ ] Resume and experience letters
- [ ] Last 3 months of pay stubs (proves you maintained status)

**For a new employer's transfer petition**
- [ ] Offer letter with job title, duties, salary and worksite
- [ ] The new employer's certified LCA (their attorney prepares it)

## Common mistakes

- Counting from the notice date instead of the last day of employment.
- Assuming the grace period is a full 60 days when the I-94 ends sooner.
- Starting a new job before the transfer petition has been **filed**.
- Travelling abroad mid-process without attorney advice.
- Letting an approved I-140 lapse in your mind: after 180 days it usually remains valid for keeping your priority date, even if the old employer withdraws it.

## Ask your attorney

- Is my last day of employment the date on my letter?
- Have I already used a grace period in this validity period?
- Is my I-140 old enough to keep my priority date?
- Would a change to H-4 or B-2 buy time, and what are the risks?

## Official sources

- 8 CFR 214.1(l)(2): the grace period rule
- USCIS: "Options for Nonimmigrant Workers Following Termination of Employment"
- CBP I-94 site, to download your record

*Related guides:* [H-1B transfer checklist](h1b-transfer-document-checklist.md) · [All guides](README.md)
