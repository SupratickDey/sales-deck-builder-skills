# B2B software pricing

Use this guide for a client proposal, pricing strategy, market benchmark, or deployment comparison. Start with the buying decision, product category, buyer segment, contract term, workload, and deployment options the seller can actually supply.

## Research the buyer's market first

1. Follow the user's order of countries or regions. If the user requests one market only, stay within it. If none is specified, start with a global scan, name the markets actually sampled, and mark the geographic gaps. Record the buying market separately from the cloud hosting region and presentation currency.
2. Look for alternatives the buyer could procure for the same use case. Start with named competitors. Otherwise select comparable products by workload, customer size, deployment and support needs. Record why each qualifies. Use first-party regional pricing, marketplace listings, licensing documentation, public tenders, or a buyer-supplied quote. Keep confidential quote details within the permitted audience.
3. For each offer, capture vendor, edition, region, date checked, source, currency, billing metric, term, minimum commitment, included usage, overage, service level, taxes and hosting responsibility. Record whether the evidence is public list pricing, a negotiated quote, an estimate, or quote-only. Keep unpublished amounts unknown.
4. Compare at the same workload and term. Retain original currencies. If conversion is useful, record the exchange rate, date and source. Preserve annual prepayment, minimum seats and regional availability. When evidence comes from another market, identify it as a proxy and explain what differs. Keep offers with incompatible scope or units outside the numeric range.
5. Summarize what the evidence implies for this buyer: availability of alternatives, features or services that explain a premium, and uncertainties that could change the decision. State a recommended package and a pricing hypothesis when the evidence supports one. Show the comparable offers, cost assumptions, and reasoning behind any proposed range. Record missing evidence and a validation step when a range is unsupported. A public list price alone does not establish willingness to pay.

When asked to recommend a seller price, use the comparable range as one input. If the seller supplies delivery costs and a target gross margin, compute the minimum revenue for the same scope and period as cost divided by (1 minus target margin), with the margin expressed as a fraction below one. Model hosting, support and other cost of delivery at the proposed usage. Explain any premium or discount using evidenced differences in the offer. If market evidence and the cost floor conflict, show the trade-off and propose a change to scope, unit or commitment. Identify seller approval as pending on proposed rates.

## Establish who pays for deployment

| Model | Seller invoice | Costs to identify on the buyer side |
| --- | --- | --- |
| Vendor-hosted SaaS | Plan, licensed modules, seats or metered usage, support and setup according to the offer | Integrations, client operations and separately billed items. Mark bundled hosting as included. |
| Customer cloud (BYOC) | Software licence, implementation, upgrades or managed service according to the contract | Customer cloud compute, storage, network transfer, backup, monitoring and operations. State account owner, region and capacity assumptions. |
| On-premises | Term or perpetual licence, implementation, maintenance and support | Hardware acquired or reused, capacity, redundancy, facilities, backup and staff time. Show acquisition timing, renewal assumptions and asset life if modelling multiple years. |

Separate hosting location from operational responsibility. A vendor may operate a deployment in a customer's account. Confirm responsibility in the offer. Show year-one seller fees, subsequent recurring fees, and buyer total cost of ownership over the same horizon. Count shared or bundled costs once. Label unknown costs and subtotals. Leave the ranking open if missing items could change it.

## Choose a billable unit

| Candidate metric | Clarify before using it |
| --- | --- |
| Module or platform | Which functionality is licensed? Is the module included in a base plan, separately priced, or dependent on another module? |
| User or seat | Named, active or concurrent? Specify measurement period, included seats, minimums and true-up rules. |
| Data volume | GB ingested per month, GB-month stored, or GB transferred? Specify decimal or binary units, retention and the point of measurement. |
| Transaction, API call or job | Define a billable event, retries, commitment, billing increment and overage. |
| Infrastructure or site | Define host, core, device, environment, cluster or site. Clarify replicas, test environments and standby capacity. |

Recommend the smallest set of metrics that matches buyer value, the product's metering capabilities and the buyer's ability to forecast spend. Give the rationale. Use a base fee plus a meter only where the offer supports both. For a straight overage, bill the positive difference between measured usage and the included allowance. For graduated or volume tiers, apply the stated tier rule and rounding. Show low, expected and high volumes when utilization materially changes the decision.

## Deliver the model

Keep the common discovery fields in `03_commercial_model.json`. For a pricing assignment add `markets` (in priority order), `workload`, `comparables`, `line_items`, `scenarios` and `recommendation`. For each charge show payer, deployment, unit, quantity, allowance, rate, currency, period, formula, source and evidence status. Each scenario identifies its horizon, known totals and missing costs. Identify the binding offer, proposed seller price and external benchmark separately. Use null for unknown amounts.

The blueprint should show the package, deployment, buyer workload, price basis, currency and decision on one slide. Put detailed benchmarks, exclusions and calculations in notes or an appendix. For indicative comparisons include the source date and state that a binding quote is required.

### Worked example

For a fictional India-first SaaS proposal, assume two modules at a combined INR 20,000 per month including 25 named seats and 1,000 GB of monthly ingestion. At 40 seats and 1,500 GB per month, seat overage is 15 × INR 400 and ingestion overage is 500 × INR 4. At constant usage the monthly fee is INR 28,000. With INR 60,000 setup, year-one seller fees are INR 396,000 before tax. An equivalent workload can anchor customer-cloud and on-premises comparisons once their licence and infrastructure costs are known. These rates illustrate arithmetic and have no market benchmark value.

For a real example of how a marketplace defines contract billing dimensions and additional usage, see the [AWS Marketplace seller guide](https://docs.aws.amazon.com/marketplace/latest/userguide/saas-contracts.html).
