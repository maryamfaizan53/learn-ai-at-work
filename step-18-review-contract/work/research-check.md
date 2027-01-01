# Research check: interest on late payments between businesses

**Assumption to confirm:** Copperleaf's files name no country, so I used the **United Kingdom**, with one EU source for comparison. If you want your own country, run the prompt at the end and replace this table.

**How it was checked.** Claude found each page by web search and read it through a tool that returns a summary and short quotes. That is weaker than opening the page. The last column is yours, and Rosa may rely only on rows you have marked *confirmed*.

| # | Claim | Source | Claude's reading | You: confirmed / wrong / not found |
| --- | --- | --- | --- | --- |
| 1 | Statutory interest between businesses is 8 percent plus the Bank of England base rate | [GOV.UK: charging interest](https://www.gov.uk/late-commercial-payments-interest-debt-recovery/charging-interest-commercial-debt) | Says this | |
| 2 | It cannot be claimed if the contract sets a different rate | The same page | Says this | |
| 3 | If no date is agreed, payment is late 30 days after the customer gets the invoice, or the goods are delivered if later | [GOV.UK: when a payment is late](https://www.gov.uk/late-commercial-payments-interest-debt-recovery/when-payment-is-late) | Says this | |
| 4 | An agreed date must usually be within 60 days between businesses, unless longer is fair to both | The same page | Says this | |
| 5 | A supplier may also charge a fixed sum: 40 for a debt up to 999.99, 70 up to 9,999.99, 100 above that (pounds) | [GOV.UK: debt recovery costs](https://www.gov.uk/late-commercial-payments-interest-debt-recovery/claim-debt-recovery-costs) | Says this | |
| 6 | Interest and compensation cannot be charged on an invoice paid late because of a dispute | [Small Business Commissioner](https://www.smallbusinesscommissioner.gov.uk/?p=2938) | Says this | |
| 7 | A Bill introduced in May 2026 would cap terms at 60 days and make the interest mandatory. On 19 May 2026 it was not yet law | [GOV.UK: Commercial Payments Bill overview](https://www.gov.uk/government/publications/commercial-payments-bill-factsheets/commercial-payments-bill-overview) | Says this. **Check its status now** | |
| 8 | In the EU, statutory interest is at least 8 points above the ECB reference rate, with at least 40 euros for recovery costs | [European Commission](https://single-market-economy.ec.europa.eu/smes/sme-strategy/late-payment-directive_en) | Says this. The copy read was from November 2026 | |
| 9 | Common practice: agree terms in writing, invoice promptly, and follow up at once with reminders and then calls | [Small Business Commissioner: get your invoices paid on time](https://www.smallbusinesscommissioner.gov.uk/?p=731) | Says this | |

**Confirmed by a person, 1 January 2027 (UTC):** asked whether each link opens and says the same thing, the learner answered "han", one answer for all nine rows. Row 7 is about a Bill, so check its status again before anyone relies on it.

## What it means for Rosa, once confirmed

- The policy says nothing about interest or late fees, so the worker must not mention them in any draft. Adding them is Rosa's and Amira's decision.
- INV-4199 is disputed, so row 6 would matter if interest were ever charged.
- I found no source that measures how many small distributors really charge interest. **Not known.**

## The prompt, for your own country

```text
Research, for a small wholesale distributor that sells to businesses: what does the law in [country] say about charging interest or fees on late payments between businesses, and what is common practice? Cite every source with a link.
```
