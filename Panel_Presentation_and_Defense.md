# AgriAlert panel presentation and defense guide

## 12–15 minute presentation plan

### Slide 1 — Title (30 seconds)

**AgriAlert: A Big Data Early Warning and Advisory System for Climate-Resilient Smallholder Farming**  
Synthetic-data proof of concept | Maize | Nyagatare District, Rwanda (synthetic plots)

**Say:** “This project demonstrates a possible early-warning workflow using entirely synthetic data. It tests whether the data pipeline, risk scoring, dashboard, and officer review process can work as a prototype. It does not claim real-world accuracy or farmer benefit.”

### Slide 2 — The farming decision problem (1 minute)

- Rainfall timing and heat can matter at particular crop stages.
- Pest reports and environmental indicators may arrive from different sources.
- Farmers need clear, timely advice; officers need a way to review alerts.
- The project asks how these inputs could be brought into one decision-support workflow.

**Say:** “The motivation is the coordination problem: several signals must be interpreted in crop context and communicated responsibly. We are not claiming that this prototype has solved the field problem.”

### Slide 3 — Project aim and questions (1 minute)

- Build a reproducible synthetic maize dataset.
- Demonstrate drought risk scoring and an officer review queue.
- Evaluate on held-out generated seasons.
- Identify the evidence and approvals required before a real pilot.

**Research question:** Can a transparent prototype connect generated climate and crop signals to an auditable risk-review workflow, and how does it behave on unseen generated seasons?

### Slide 4 — Scope and what is synthetic (1 minute)

- Selected district: Nyagatare by default; dashboard selector includes all 30 Rwanda districts.
- District names are real; farmer profiles, plot coordinates, and all measurements are synthetic.
- Maize and 300 fictional plots per district per season (2,400 generated district records across eight seasons).
- Eight generated seasons; latest two held out.
- Fictional IDs and arbitrary coordinates; no phone numbers or personal data.
- Drought and pest scenarios, including rare severe pest events.

**Say:** “These are scenario records, not observations. District names and map boundaries are real, but the selected district's weather, soil, farmer profiles, and plot measurements are synthetic. There is no real contact data or external data feed.”

### Slide 5 — Data generation (1.5 minutes)

- Daily rainfall and temperature with seasonal variation.
- Forecast values with added errors.
- Noisy satellite-like vegetation and rainfall indicators.
- Soil categories, planting dates, flowering rainfall, yields, and pest reports.
- Missing environmental values and controlled rare severe events.
- Fixed random seed for repeatable runs.

**Say:** “The simulator encodes hypotheses such as lower flowering rainfall increasing drought risk. That makes the scenarios useful for software testing, but also means the model can learn the simulator’s rules. An agronomist must review the assumptions.”

### Slide 6 — System workflow (1.5 minutes)

**Data generation → validation → feature preparation → baseline and model → risk score → officer review → advisory draft → feedback and evaluation**

- Python/pandas handles the generated data.
- A transparent rule is the baseline.
- A Random Forest demonstrates a learned score.
- Streamlit shows a plot-risk view and review queue.
- Alerts are simulated; there is no SMS/voice gateway.

**Say:** “The officer-review step is central. In a future field pilot, an alert would be a prompt for review, not an automatic instruction to a farmer.”

### Slide 7 — Risk logic and model (1.5 minutes)

- Drought target is generated from flowering rainfall and soil sensitivity rules.
- Features include flowering rainfall, forecast/satellite proxies, planting day, and soil.
- Model: Random Forest classifier for the synthetic drought label.
- Split: train on earlier seasons, hold out the latest two seasons.
- Threshold must be selected using training/validation data, then fixed for test.

**Say:** “The model estimates the generated label. It does not estimate an empirically validated probability of drought in Nyagatare or any other real district.”

### Slide 8 — Evaluation and results (1.5 minutes)

Present actual metrics from the running prototype only after checking the dashboard. Include:

- Held-out plot count and drought class prevalence.
- Confusion matrix.
- Precision, recall, F1, and ROC AUC if both classes exist.
- Rule baseline comparison if available.
- Important errors and rare-event counts.

**Say:** “These scores quantify performance against labels produced by our simulator. They are evidence about the implementation, not external predictive validity.”

### Slide 9 — Dashboard demonstration (1 minute)

- Show risk map as arbitrary synthetic plot coordinates.
- Open the review queue and inspect a high-risk synthetic record.
- Show example language advisory draft and its review status.
- Show download of synthetic records.

**Say:** “The map is a scatter view inside a fictional coordinate space. Language drafts are illustrative and require translation and agronomic review. This version does not send messages or support real offline synchronization.”

### Slide 10 — Ethics and safeguards (1 minute)

- Current stage uses no human subjects or personal records.
- A future pilot requires consent, data minimization, role-based access, retention limits, and secure storage.
- Secure data-sharing agreements and required ethics approvals before collection.
- Human review and a route for corrections or harmful-advice feedback.
- Local data protection requirements must be confirmed for the selected country.

### Slide 11 — Work plan and resources (1 minute)

- Months 1–3: needs and assumptions, stakeholder review, agreements and baseline plan.
- Months 4–6: generator, rules/model, dashboard, prototype testing.
- Months 7–18: two-season scenario cycles, review, improvement, evaluation, handover.
- Team: project manager, data engineer, data scientist, developer, agronomist, extension officers, M&E specialist.
- Budget categories: staff, computing, expert review, data, messaging, fieldwork, training, evaluation, governance.

**Say:** “Because the country and local rates are not yet set, I present a budget structure rather than a fabricated total. Costs for real data and messaging belong to a separate field-pilot estimate.”

### Slide 12 — Contribution, limitations, and next step (1 minute)

- Contribution: reproducible pipeline, inspectable synthetic scenarios, end-to-end workflow, and evaluation plan.
- Limitation: simulator assumptions constrain what can be learned.
- No claim of real predictive accuracy or farmer benefit.
- Next step: agronomist and stakeholder review, then country/crop-specific field-pilot design and costing.

**Closing:** “AgriAlert is a proof of concept for the workflow and evaluation method. A real pilot would be a new evidence stage, requiring local data, permissions, agronomic validation, and direct evaluation with users.”

## Short opening statement

“Good morning. My project is AgriAlert, a proposed big-data early warning and advisory system for climate-resilient smallholder farming. I have built the current version as a synthetic-data proof of concept for maize, with a selector for Rwanda's 30 districts and Nyagatare as the default. District names are real, but plot coordinates and all farmer and climate records are synthetic. I will show how those generated signals move through risk scoring and an extension-officer review queue, how the prototype is evaluated, and where its evidence ends.”

## Likely panel questions and suggested answers

### Why use synthetic data?

“Real farmer and environmental datasets have not been secured for this project. Synthetic data let me demonstrate the software workflow, test rare scenarios, and avoid exposing personal information. I label the data clearly and do not treat its results as evidence of real-world accuracy.”

### If the data are synthetic, what is the research contribution?

“The contribution is a reproducible proof of concept: a data-generation design, a transparent risk workflow, a season-based evaluation procedure, and a documented transition plan. It is a feasibility demonstration, not an agricultural impact study.”

### How do you know the generated data are realistic?

“At present, realism is a design assumption. I define the generation rules and noise explicitly. The next validation step is review by an agronomist and comparison with authorized local historical distributions when available. Until then, I use the word plausible only as a hypothesis, not as a confirmed property.”

### Why maize and drought?

“Maize is the selected demonstration crop because it allows a clear crop-stage example, with flowering rainfall used to illustrate drought risk. Nyagatare is the default administrative district name, but the simulator does not use local Nyagatare observations or geography and the thresholds are illustrative. For a field pilot, crop and risk selection must be confirmed with local agronomists and extension services.”

### Why use machine learning instead of only rules?

“The rule baseline is interpretable and provides a reference. The Random Forest demonstrates how multiple noisy signals could be combined. The project should compare them; machine learning is not assumed to be better, especially when training data are synthetic.”

### What does the held-out test prove?

“It tests whether the implementation can generalize to generated seasons not used in training, under the same simulator design. It does not prove generalization to real weather, soils, farmers, or pest ecology.”

### How will you handle false alerts?

“The dashboard puts high-risk records into a simulated officer queue. In a real pilot, officers would review, edit, reject, or approve alerts. Thresholds would be selected based on the cost of missed events and unnecessary alerts, then reviewed with local experts.”

### How will you protect farmer privacy in a real pilot?

“The current version has no real farmer information. A future pilot would require consent, data minimization, separated contact and agronomic records where feasible, role-based access, encryption, retention rules, data-sharing agreements, and all required legal and ethics approvals.”

### How will you prove that farmers benefit?

“This proof of concept cannot show farmer benefit. That requires a separate field evaluation with real participants, appropriate comparison or evaluation design, farmer comprehension and usefulness measures, and outcome data. Any claim would depend on that evidence.”

### What is your main limitation?

“The model learns labels produced by the simulator, so results can reflect our assumptions rather than real agricultural processes. This is why I report the work as software proof of concept and require agronomic and empirical validation before field use.”

### Why no budget total?

“The country, currency, salary rates, data providers, and messaging costs are not specified. A total without those inputs would be invented. I provide the full cost structure and can calculate a credible estimate once local rates and the pilot location are confirmed.”

### What would you do next?

“First, have an agronomist review the crop-stage and risk assumptions. Second, choose a real country and district and confirm partner roles. Third, secure data access and approvals. Then build a separately governed field pilot and evaluate data quality, alert timeliness, officer workload, farmer understanding, and outcomes.”

## Panel delivery checklist

- State “synthetic proof of concept” in the opening minute.
- Do not imply the synthetic plot data represent real farms in a selected Rwanda district.
- Do not imply that SMS, voice, offline forms, or live data are already implemented.
- If quoting model results, show the held-out class counts and say they are simulator-only.
- Explain that the threshold and agronomic rules need expert review.
- Separate current prototype costs from future field-pilot costs.
- End with the next evidence step rather than an impact claim.
