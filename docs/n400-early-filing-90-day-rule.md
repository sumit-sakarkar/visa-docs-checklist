# When Can I File My N-400? The 90-Day Early Filing Rule and Citizenship Document Checklist

> **Short answer:** USCIS accepts Form N-400 up to **90 days before** you complete **5 years** as a permanent resident, or **3 years** if you've been married to and living with a US citizen who has been a citizen for those 3 years. You also need continuous residence, physical presence for at least half the period, and good moral character. *General information, not legal advice.*

## Worked examples

| Route | Resident since | Eligible on | **Earliest filing date** |
|---|---|---|---|
| 5-year | 1 July 2022 | 1 July 2027 | **2 April 2027** |
| 3-year (married to a US citizen) | 1 July 2024 | 1 July 2027 | **2 April 2027** |

```bash
echo '{"status":"LPR","lpr_since":"2022-07-01"}' > me.json
python3 scripts/visa_deadlines.py me.json
```

USCIS also has an online early-filing calculator; use it to double-check.

## Before you file: count your trips

- A trip of **more than 6 months but under 1 year** creates a presumption that continuous residence was broken. You can rebut it with evidence (kept your job, home, taxes).
- A trip of **1 year or more** generally breaks continuous residence, unless you had an approved N-470.
- **Physical presence:** at least 913 days in the US for the 5-year route, or 548 for the 3-year route.

## Document checklist

- [ ] Green card (front and back)
- [ ] List of every trip outside the US in the period, with dates (use your I-94 travel history)
- [ ] Tax returns or IRS transcripts for the period
- [ ] For the 3-year route: marriage certificate, your spouse's proof of citizenship, and proof you live together
- [ ] Prior marriages: divorce decrees
- [ ] Court records for any arrest or citation, even if dismissed (attorney review)
- [ ] Selective Service registration, if male and you lived in the US between ages 18 and 25
- [ ] Fee (check the current USCIS fee; reduced fees may apply)

## Common mistakes

- Filing one day too early: USCIS rejects it.
- Forgetting short trips. The I-94 travel history shows them all.
- Not disclosing old arrests or tickets that involved a court.
- Owing taxes or child support without a payment plan.

*Related guides:* [Green card checklist](green-card-document-checklist-perm-i140-i485.md) · [All guides](README.md)
