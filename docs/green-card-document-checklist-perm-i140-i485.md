# Employment-Based Green Card Document Checklist: PERM, I-140 and I-485

> **Short answer:** most employment-based green cards go through three stages:
> 1. **PERM** labor certification (employer, with the Department of Labor)
> 2. **I-140** immigrant petition (employer, filed within 180 days of PERM approval)
> 3. **I-485** adjustment of status (you), once your priority date is current in the Visa Bulletin
>
> EB-2 NIW and EB-1A skip PERM. *General information, not legal advice.*

## Stage-by-stage checklist

### 1. PERM (employer leads)
- [ ] Your degree certificates, transcripts and credential evaluation
- [ ] **Experience letters** on letterhead: your title, dates, duties, hours, and the signer's contact details. These prove the experience the job requires, and gaps here are a common cause of denials.
- [ ] Resume
- The employer handles the prevailing wage, recruitment and ETA-9089.

### 2. I-140 (employer files)
- [ ] The certified PERM (**file within 180 days**)
- [ ] Proof the employer can pay the offered wage (employer)
- [ ] Your education and experience evidence, again

**Worked example:** PERM approved 15 January 2027 → I-140 must be filed by **14 July 2027**.

### 3. I-485 adjustment of status (you file, with your family)
- [ ] Form I-485, plus I-765 (work permit) and I-131 (advance parole) if wanted
- [ ] Birth certificate, with a certified English translation
- [ ] Passport, all I-94s, all visas and approval notices
- [ ] Two passport photos
- [ ] **Medical exam** on Form I-693, from a USCIS-designated civil surgeon (check the current submission rules)
- [ ] Employment verification letter from the sponsoring employer
- [ ] Marriage certificate and divorce decrees, if applicable
- [ ] Court records for any arrest, even if dismissed (attorney review)

**After 180 days pending:** AC21 portability may let you change to a same-or-similar job (Supplement J). Example: I-485 filed 1 March 2027 → portability possible from **28 August 2027**.

## EB-2 NIW and EB-1A (self-petition)

- [ ] Petition letter mapping your evidence to each legal requirement
- [ ] 4-7 recommendation letters, ideally from independent experts
- [ ] Publications and citations, patents, awards, press, judging, funding
- [ ] Evidence of impact: adoption, users, contracts, policy influence
- [ ] For NIW: a proposed-endeavor statement and your plan

## Track the dates

```bash
echo '{"perm_certified":"2027-01-15","i485_filed":"2027-03-01","ead_expiry":"2028-02-28"}' > me.json
python3 scripts/visa_deadlines.py me.json --ics green-card.ics
```

## Watch for

- **Travelling while the I-485 is pending** without advance parole or valid H/L status can abandon the application.
- **Priority dates move monthly.** Check the Visa Bulletin, and the USCIS filing-chart page for which chart applies that month.
- **Name and date mismatches** across documents. Gather affidavits or corrected records early.

*Related guides:* [N-400 filing date](n400-early-filing-90-day-rule.md) · [All guides](README.md)
