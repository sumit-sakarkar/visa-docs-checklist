# OPT and STEM OPT Application Timeline: When to File, Documents and Unemployment Days

> **Short answer:**
> - **Post-completion OPT:** file Form I-765 from **90 days before** to **60 days after** your program end date, and within **30 days** of your DSO's recommendation.
> - **STEM OPT:** file in the **90 days before** your OPT EAD expires, and within **60 days** of the DSO's STEM recommendation.
> - A timely STEM filing lets you keep working for up to **180 days** while it's pending.
>
> *General information, not legal advice. Your DSO is your first stop.*

## Post-completion OPT

**Worked example:** program end date 15 May 2027

| Event | Date |
|---|---|
| Filing window opens | 14 February 2027 |
| Program end date | 15 May 2027 |
| Filing window closes | 14 July 2027 |

Filing early in the window is safer. OPT can't start until the EAD is approved, and processing times vary.

**Documents**
- [ ] I-20 with the DSO's OPT recommendation (signed)
- [ ] Form I-765, category (c)(3)(B) (online filing is available)
- [ ] Passport, F-1 visa, most recent I-94
- [ ] Any previous EADs
- [ ] Passport photos (for paper filing)
- [ ] Fee (check the current USCIS fee)

## STEM OPT extension (24 months)

**Worked example:** OPT EAD ends 30 June 2027; STEM application filed 1 May 2027

| Event | Date |
|---|---|
| STEM filing window opens | 1 April 2027 |
| OPT EAD expires (file before this) | 30 June 2027 |
| Work allowed while pending, until | 27 December 2027 (180 days) |

**Documents**
- [ ] I-20 with the STEM OPT recommendation
- [ ] **Form I-983** training plan, signed by you and your employer
- [ ] Form I-765, category (c)(3)(C), with the employer's **E-Verify** company ID
- [ ] Copy of the STEM degree (diploma or transcript)
- [ ] Current OPT EAD, passport, I-94

## Unemployment days

| Stage | Limit |
|---|---|
| Post-completion OPT | 90 days in total |
| OPT plus STEM OPT | 150 days in total |

Days count from the EAD start date on any day you aren't working in a qualifying job. Track them with the calculator:

```bash
echo '{"status":"F-1","unemployment_days_used":70,"currently_unemployed":true}' > me.json
python3 scripts/visa_deadlines.py me.json
```

## Cap-gap

If an H-1B change-of-status petition is filed for you on time, your F-1 status and work authorization can extend until **1 April** of the fiscal year the H-1B is for (since the January 2025 rule), while the petition is pending. Ask your DSO for a cap-gap I-20.

## Common mistakes

- Filing STEM OPT after the OPT EAD has expired: it can't be fixed later.
- Missing the 30-day (OPT) or 60-day (STEM) window after the DSO recommendation.
- A job that isn't directly related to the degree.
- Forgetting the STEM reporting: 6-monthly validation, a 12-month self-evaluation and I-983 updates.

*Related guides:* [All guides](README.md) · [Student checklist reference](../references/student-visas.md)
