### Decision Required
Management sign-off on operational adjustments to rider allocation and workflow logic across Stores S16 and S02 to bring SLA compliance above the 90% target.

### What We Found
Overall SLA compliance is at 84.26%, falling short of the 90% target, with significant delivery delays concentrated during peak surge hours and specific dark store locations.


### Evidence

* Out of 19,772 delivered orders, 16504 order (83.38%) arived in under 10 minutes.
* Exactly 173 orders took 10 minutes to deliver.
* Combining the distinct 'Bangalore' and 'Bengaluru' entries brings Bengaluru's compliance to approximately 85%.
* Mumbai follows closely with an overall compliance rate of around 83%.
* These formatting variations represent data hygiene issues that should be resolved during preprocessing for accurate reporting.
* **Store S16:** 24 delayed orders in Grocery & Staples at 7 PM, and 23 delayed orders in Ice Cream & Frozen at 8 PM.
* **Store S02:** 21 delayed orders in Fruits & Vegetables at 9 PM.
* **Key Bottlenecks:** These category and hour clusters represent the primary bottlenecks driving the overall SLA compliance below the 90% target.

### Recommendations
Propose data-driven workflow modifications, including dynamic rider allocation during peak hours, reassessing batching logic for high-delay clusters, and targeted staff scheduling at underperforming stores.

### Next Steps
Establish a two-week implementation timeline with clear task ownership, followed by post-change SLA monitoring to track the impact of rider allocation and batching adjustments.

### Limitations
Analysis is restricted to synthetic Blinkit order data from Mumbai and Bengaluru, excluding external environmental factors like traffic or weather variability, and relies on historical simulation rather than live GPS tracking.

### AI Usage Log



|                         |                                                                    |                                        |                                                                |
| ----------------------- | ------------------------------------------------------------------ | -------------------------------------- | -------------------------------------------------------------- |
| **Workflow Stage**      | **Sub-task / Specific Request**                                    | **AI Tool & Model Used**               | **Role / Benefit**                                             |
| **Problem Formulation** | Define SLA thresholds and diagnostic queries for delivery friction | `LLM` (Reasoning / Prompting Guidance) | Mentorship on structuring the analytical framework             |
| **Script Diagnostics**  | Debug SyntaxError in `clean.py` and implement filtering            | `LLM` (Code Analysis)                  | Identified syntax oversight and provided fixed Pandas syntax   |
| **Evidence Synthesis**  | Extract and verify specific high-delay clusters from script output | `LLM` (Data Synthesis & Extraction)    | Translated raw query results into formatted narrative evidence |
| **Memo Drafting**       | Draft structured content according to specified headings           | `LLM` (Technical Drafting)             | Built the comprehensive draft used in your Markdown file       |
| **Quality Assurance**   | Review guidelines for AI usage table and completeness              | `LLM` (Guideline Alignment)            | Ensured project instructions were accurately met               |
