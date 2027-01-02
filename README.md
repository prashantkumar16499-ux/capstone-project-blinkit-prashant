# Quick-Commerce Delivery SLA Diagnostic

## Executive Context

Diagnosing 10-minute delivery SLA performance for Quick-Commerce operations (Blinkit scenario) in Mumbai and Bengaluru (2–29 Nov 2026). Synthetic dataset generated via `make_data.py`.

## Fixed Definitions & Assumptions

* Target Metric: On-time SLA = `delivery_minutes` ≤ 10
* Formula: `on-time delivered orders / delivered orders`
* Target: ≥ 90% per city
* Currency: INR (₹)
* Cancelled orders: Excluded from SLA denominator

## Repository Structure

* `README.md`
* `make_data.py`
* `clean.py`
* `pipeline.py`
* `analysis.py`
* `sql/` (SQL queries)
* `dashboard_spec.md`

## Key Outputs

* Data reconciliation summary
* SQL segmentation (time of day, dark-store cluster, city, product category)
* Top 3 bottleneck patterns
* Regional dashboard specification

Decision Memo: Applied AI & Data Intelligence Program Progress & Final Evaluation Strategy
Decision Required
* Objective: Evaluate current progress in the Applied AI & Data Intelligence program (Vishlesan i-Hub, IIT Patna & Masai School) and decide on the optimal preparation and exam mode (Online vs. Offline) for the upcoming Final Evaluation on January 24, 2027.
* Decision Owner: Prashant Kumar (Student ID: WE_DA_EN_II_2608648)
What We Found
1. Curriculum & Roadmap Status:
* Completed Foundation & Analytical Tooling (Module 1 & 2: Python, SQL, Pandas, NumPy, Data Cleaning, EDA).
* Currently progressing through Advanced Analytics & AI / Deep Learning modules.
1. Final Evaluation Details:
* Date: January 24, 2027 (Sunday).
* Formats: Online (LMS, 4:00 PM – 7:00 PM IST) vs. Offline (Think Exam Centres Pan-India, 2:00 PM – 5:00 PM IST).
* Placement Mandate: Offline exam appearance is mandatory for candidates seeking placement support through Masai School.
* Question Types: MCQs, MSQs, and Numerical Answer Type (NAT) (Calculator provided on portal; no coding or subjective questions).
Evidence
* Admission Record & ID: Enrolled August 22, 2026, valid through February 2027 (ID: WE_DA_EN_II_2608648).
* Official Orientation Documents: Final Evaluation Orientation - 24th January 2027.pdf and Final Evaluation FAQs - 24th January 2027.pdf outlining timelines, reporting rules (report by 12:30 PM for 2:00 PM offline exam, gate closes 2:15 PM), allowed items (colored admit card, original Govt ID, pen/pencil), and prohibited electronics inside exam halls.
* Study Materials & Mock Tests: Comprehensive roadmap covering Python, SQL, Pandas, Statistics, Machine Learning, and upcoming mock tests / consolidated notes on LMS (scheduled by January 8, 2027).
Recommendations
1. Opt for Offline Examination: Register for the offline exam mode to fully secure eligibility for placement support.
2. Intensive 30-Day Revision: Follow the structured revision plan focusing on SQL window functions, Pandas data manipulation, statistics, and machine learning concepts.
3. Mock Test Participation: Complete the LMS mock test starting January 8, 2027, to familiarize with MCQ/MSQ/NAT question patterns and negative marking schemes.
4. Logistical Preparation: Arrange travel to the nearest designated Think Exam test center and keep original government photo ID ready.
Next Steps
1. Complete the opt-in form before the deadline (December 27, 2026 / immediate confirmation) selecting the preferred exam mode and center.
2. Download and print the colored Hall Ticket approximately 2 weeks prior to January 24, 2027.
3. Revise core SQL, Python, and statistical modules using Masai Learn LMS notes and practice sets.
Limitations
* Exam center location assignment is final once allotted.
* Strict adherence to reporting time (12:30 PM) is required; late entry after 2:15 PM is strictly prohibited.
---
AI Usage Log Table


Timestamp / Session
	Tool / Model Used
	Purpose / Task Description
	Prompt / Input Summary
	Output / Artifact Generated
	Verification / Quality Check
	2027-01-02 18:25 IST
	Workspace Search & Drive API
	Located orientation guidelines, FAQs, roadmap, and student credentials.
	Searched drive files for "Final Evaluation", "Roadmap", and student ID.
	Retrieved Final Evaluation Orientation.pdf, FAQs, and student ID details.
	Verified dates, exam timings, and placement eligibility rules against official PDFs.
	2027-01-02 18:35 IST
	WorkspaceFile & Google Docs API
	Created DECISION_MEMO.md and Google Doc with all required headings and AI usage log.
	Synthesized findings into a structured decision memo.
	Generated Google Doc and workspace file DECISION_MEMO.md.
	Verified formatting, required sections, and completeness.
