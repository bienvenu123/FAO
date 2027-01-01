# AgriAlert project proposal

## A big data early warning and advisory system for climate resilient smallholder farming

**Project type:** Synthetic data proof of concept  
**Demonstration setting:** Nyagatare District, Eastern Province, Rwanda (district name is real; all plot and farmer records are synthetic)  
**Demonstration crop:** Maize  
**Pilot scale in the simulator:** 300 fictional plots per Rwanda district per season, eight generated seasons  
**Proposed presentation length:** 12–15 minutes, followed by panel questions

## 1. Executive summary

Smallholder farmers make crop decisions in conditions where rainfall, temperature, pests, and access to timely advice can change within a season. AgriAlert is proposed as a decision-support system that combines weather, satellite and soil indicators, crop stage, and field reports to identify possible risks and prepare practical advisories. The system is designed around low-bandwidth access, local languages, and review by extension officers.

This project develops a proof of concept using entirely synthetic data. It demonstrates a data pipeline, risk scoring, a simulated alert review queue, and evaluation on seasons withheld from model training. The dashboard can select among Rwanda's 30 districts and defaults to Nyagatare District. District names are real administrative names; generated plot coordinates do not represent actual locations or boundaries. The synthetic records describe maize plots and include daily simulated weather and imperfect forecasts, artificial vegetation and rainfall estimates, soil categories, crop and yield outcomes, drought conditions, pest reports, rare severe pest events, and fictional farmer IDs. The district selector does not imply that local agricultural data have been collected or validated.

The project is deliberately not a field trial. Its results can show that the software workflow runs and that the evaluation process is implementable. They cannot establish real-world predictive accuracy, operational feasibility, or benefits to farmers. Before any real deployment, the data assumptions and thresholds must be reviewed by agronomists, and a separate field pilot must secure data agreements, ethics review where required, privacy controls, and farmer consent.

## 2. Background and rationale

Climate-related variability can affect rainfall timing, heat exposure, and the conditions under which crop pests spread. A seasonal average may conceal a dry spell during flowering or an emerging outbreak in a specific area. Farmers and extension officers may therefore need information that is timely, localized, understandable, and actionable.

AgriAlert proposes a workflow that turns multiple indicators into a risk score, gives an extension officer an opportunity to review high-risk alerts, and presents a concise advisory through channels that can eventually support basic phones. This is a system-design and software feasibility project first. The proof of concept uses synthetic data because real farmer, weather, satellite, yield, and outbreak data are not part of the current project materials.

The synthetic approach allows development and demonstration without exposing personal information or claiming access to datasets that have not been secured. It also permits controlled rare-event scenarios. Its limitation is that patterns generated from assumptions are not a substitute for observed agricultural data.

## 3. Problem statement

There is a need for an integrated workflow that can combine weather, crop-stage, environmental, and field-report information; estimate emerging risks; and deliver reviewed, locally understandable advisories. A system can be built technically without proving that its inputs, thresholds, forecasts, or advice work in a real district. AgriAlert addresses the first problem by implementing and evaluating a transparent synthetic-data proof of concept, while defining the evidence and approvals required before field use.

## 4. Aim and objectives

### Aim

To design and demonstrate a synthetic-data proof of concept for an early warning and advisory system for climate-resilient smallholder maize farming.

### Objectives

1. Generate a reproducible synthetic dataset representing eight maize seasons and 300 fictional plots per district per season.
2. Simulate daily rainfall and temperature, forecasts with realistic error, plot-level soil categories, satellite-like vegetation and rainfall indicators, crop calendars, yields, drought conditions, and pest reports, including rare severe events and missing values.
3. Implement an initial transparent drought rule and a machine-learning risk model, with the target and assumptions documented.
4. Build a dashboard that displays Rwanda's official district boundaries with the selected district highlighted and a focused view of that district, alongside a simulated officer review queue and illustrative advisory drafts. Synthetic plot records are not placed at real geographic locations.
5. Evaluate model behaviour using the latest two seasons as held-out scenarios and report precision, recall, F1, confusion matrix, and ROC AUC where defined.
6. Document what the prototype demonstrates, what it does not demonstrate, and the data governance and validation steps required for a future real-world pilot.

## 5. Research questions

1. Can a reproducible pipeline generate coherent, inspectable synthetic farm and climate data for a maize early-warning use case?
2. Can a dashboard connect synthetic risk scoring to an extension-officer review workflow and an illustrative advisory record?
3. How does the model perform on generated seasons that were withheld during training, under the simulator's stated rules?
4. Which technical, agronomic, ethical, and operational requirements must be met before the design can be evaluated with real farmers?

## 6. Scope and boundaries

### Included

- A selector for Rwanda's 30 districts (default: Nyagatare), one crop (maize), and a focused risk set: flowering-stage drought and pest outbreak reports. The district names and boundaries are real; all plot-level data and coordinates are synthetic. The simulator varies fictional district weather and soil profiles to make selected-district summaries responsive.
- A deterministic, reproducible synthetic generator with season-based train/test separation.
- Daily synthetic weather and noisy forecasts; artificial satellite-like vegetation and rainfall estimates; soil categories; crop-stage and yield outcomes; field-report labels; missingness; and rare severe scenarios.
- A dashboard, risk scoring, simulated approval queue, and downloadable synthetic CSV files.
- A proof-of-concept evaluation and a documented future-pilot plan.

### Excluded

- Real farmer recruitment, real phone numbers, messaging, or voice calls.
- Real weather or satellite API ingestion, actual geospatial plot boundaries, or national soil map integration.
- Evidence of accurate real-world prediction, farmer adoption, yield improvement, or causal benefit.
- Production deployment, legal compliance certification, security certification, or ministry approval.

## 7. Conceptual model

The system follows a decision-support chain:

**Synthetic observations and reports → quality checks and feature construction → risk rules/model → alert threshold → officer review → advisory draft → simulated feedback record → evaluation and revision**

The model is an aid to prioritization. It does not make a final agronomic decision, and an alert is not treated as proof that a plot will experience a loss. In a real pilot, officers would be able to approve, edit, defer, or reject alerts, and their decisions would be logged for evaluation.

## 8. Data design

All data used in the proof of concept are synthetic. IDs are generated labels, coordinates are arbitrary and do not correspond to the selected district's geography, and language examples are not linked to real people. Rwanda has 30 districts; the application lists them under the five province/city groupings shown on the Government of Rwanda local-government directory. See [Government of Rwanda: Local Government](https://www.gov.rw/government/directory/local-government).

| Dataset | Synthetic fields | Purpose |
|---|---|---|
| Daily weather | season, day, rainfall, temperature | Demonstrate time-series inputs and dry-spell patterns |
| Forecasts | forecast rainfall and temperature with added error | Demonstrate uncertainty in forecast inputs |
| Satellite proxies | vegetation index and rainfall estimate, with noise and missing values | Demonstrate remote-sensing feature handling |
| Soil and plot | synthetic plot coordinates and sandy/loam/clay class | Demonstrate spatially grouped records and soil context |
| Crop and yield | crop, planting day, flowering-stage rainfall, synthetic yield | Encode crop calendar and plausible outcome relationships |
| Risk outcomes | drought label, pest report, rare severe outbreak | Create target outcomes for a controlled demonstration |
| Farmer profile | synthetic ID and example language | Demonstrate record structure without real identity or contact data |

### Data-generation assumptions

- Low rainfall around flowering increases the simulated drought label and reduces simulated yield.
- Sandy soil increases drought sensitivity in the rule-based label.
- Higher temperature increases the probability of a synthetic pest report.
- A small fraction of records contains severe pest scenarios so rare-event handling can be demonstrated.
- Forecast, satellite proxy, and outcome measures contain noise; selected environmental fields contain missing values.
- These relationships are design assumptions for a software demonstration. An agronomist must review plausibility, and real measurements are required to estimate real relationships.

### Data quality controls

- Fix and record the generator seed for reproducibility.
- Check row counts, valid value ranges, missingness rates, class balance, and duplicate IDs.
- Keep generated target labels separate from predictor fields to reduce accidental target leakage.
- Split by season rather than randomly by row, so records from the same generated season do not appear in both train and test sets.
- Export the generated data and document field definitions and simulator assumptions.

## 9. System architecture

### Prototype components

1. **Synthetic data generator:** Python produces plot and daily weather tables, adding noise, missing values, and rare severe events.
2. **Processing layer:** Python and pandas validate records and assemble model features.
3. **Risk layer:** A transparent threshold rule provides a baseline; a Random Forest classifier provides a second approach for comparison.
4. **Application layer:** Streamlit and Matplotlib present a full Rwanda view with the selected district highlighted plus a zoomed view of that district, alongside district-specific risk summaries, model results, and the simulated review queue. Synthetic plot points are not mapped to real locations.
5. **Exports:** CSV downloads allow inspection and reuse of synthetic data.

### Future operational architecture

A real pilot could use an approved weather feed, permitted satellite products, national soil information, and consented field reports. A spatial database such as PostgreSQL with PostGIS could hold authorized spatial records. Scheduled Python pipelines would validate and transform source data. Risk services would produce versioned scores. A web dashboard would support officers, while an approved SMS or voice provider could deliver reviewed advisories. Mobile forms would queue reports offline and synchronize when connectivity returns.

This future architecture is a design proposal only. It is not implemented in the current prototype, and it depends on agreements, connectivity, service access, security controls, and country-specific legal and ethics review.

## 10. Risk methods

### Rule-based baseline

The initial baseline flags drought concern when simulated flowering-stage rainfall is below a documented threshold, with a more cautious trigger for sandy soil. This baseline is interpretable and provides a reference against which the machine-learning approach can be compared. The threshold is illustrative and must not be interpreted as a validated agronomic threshold.

### Machine-learning demonstration

The current prototype trains a Random Forest classifier to estimate the simulator's drought-risk label using flowering rainfall, noisy forecast and satellite proxies, planting day, and soil category. The two most recent generated seasons are held out. Threshold selection should be made using training/validation data only and then fixed before held-out scoring. The model output is a score for the synthetic target, not a probability calibrated for real-world use.

### Pest event treatment

Pest reports and rare severe outbreaks are included in generated records to demonstrate that event data can be represented. A separate pest model should only be reported if its target definition, class balance, split, and evaluation are implemented and reviewed. No pest prediction performance should be inferred from the drought model.

## 11. Evaluation plan

### Software and data pipeline evaluation

- Reproducibility: same seed produces the same generated dataset.
- Completeness: expected table sizes, required columns, and valid types are present.
- Missingness: missing values are counted and handled without silently changing labels.
- Workflow: risk records appear in the dashboard and high-scoring synthetic records enter the review queue.
- Export: generated CSV files can be downloaded and contain synthetic labels and IDs.

### Model evaluation

Report confusion matrix, precision, recall, F1, and ROC AUC when both classes occur in the held-out set. Discuss class prevalence and threshold choice. Compare against the rule baseline and a simple prevalence-only reference if included. Show results by season and note the rare-event limits. Never describe these metrics as field accuracy.

### Future field evaluation (outside this project)

A later, separately approved pilot would assess data completeness, forecast timeliness, officer review time, delivery success, farmer comprehension, advisory usefulness, feedback rates, and appropriate agronomic outcomes. A comparison design and sample size would require local context and research review. Yield or benefit claims would require observed data and a suitable evaluation design.

## 12. Ethics, privacy, and responsible use

The current prototype has no human subjects and no real personal data. If the project moves to a field pilot, it should:

- Obtain informed consent for each personal field collected and explain purpose, access, retention, and withdrawal routes.
- Collect only necessary data; store contact details separately from agronomic records where feasible.
- Use role-based access, encryption in transit and at rest, audit logs, retention limits, backups, and an incident process.
- Establish data-sharing agreements with data owners and partners before ingestion.
- Obtain required ethics approval and comply with the applicable national data protection law before recruitment or data collection.
- Review advisory wording and thresholds with agronomists and local-language speakers.
- Provide a human review path and a way for farmers to report incorrect or harmful advice.
- Avoid sending high-stakes advice from a model without an accountable human and clear uncertainty communication.

## 13. Work plan and timeline

The timeline below follows the proposed 18-month, two-season concept. Crop calendars and local permissions may change the sequence.

| Period | Activities | Deliverables / gate |
|---|---|---|
| Months 1–3 | Confirm use case and crop calendar; consult agronomist and extension stakeholders; map data needs; draft agreements and ethics plan for any future field work; define simulator assumptions | Requirements, data dictionary, review log, baseline/evaluation protocol |
| Months 4–6 | Build generator, pipeline, baseline rules, model and dashboard; test missingness and rare events; prepare synthetic scenario set | Prototype release, synthetic datasets, technical documentation |
| Months 7–9 | First demonstration cycle; inspect model errors and alert workflow; collect expert review on scenario plausibility | Interim report and prioritized improvements |
| Months 10–12 | Revise generator and dashboard; second season scenarios; improve reporting and accessibility | Updated prototype and second-cycle evaluation |
| Months 13–15 | Evaluate held-out scenarios; review stakeholder workflow; finalize future-pilot safeguards and cost model | Evaluation report, governance checklist, pilot design |
| Months 16–18 | Final analysis, documentation, presentation, and handover | Final report, presentation pack, reproducible code and synthetic data |

## 14. Roles and responsibilities

| Role | Main responsibility |
|---|---|
| Project manager | Schedule, partner coordination, risk tracking, reporting, and decision gates |
| Data engineer | Generator, data pipeline, quality checks, schemas, and exports |
| Data scientist | Baselines, model design, split strategy, evaluation, and limitations |
| Software developer | Dashboard, review workflow, accessibility, and application maintenance |
| Agronomist | Review crop-stage assumptions, thresholds, and advisory drafts |
| Extension officers | Review simulated workflow; later advise on operational fit and alert handling |
| Monitoring and evaluation specialist | Define indicators, evaluation protocol, feedback instruments, and reporting |
| Ethics/data protection support | Review future consent, data handling, agreements, and approval requirements |

## 15. Budget framework

No country, currency, salary scale, vendor, or data-access quote has been specified, so a defensible total cannot yet be calculated. The table below gives a budget structure for costing with local rates. For this synthetic proof of concept, messaging, real data access, and field recruitment can be set to zero; retain them as future pilot cost lines.

| Cost category | Basis for estimate | PoC treatment |
|---|---|---|
| Project staff | Person-months by role × local monthly rate | Include |
| Computing and hosting | Development machine/cloud instance, storage, backups | Include only resources actually used |
| Data access | Weather, satellite, soil licensing or service fees | Zero for synthetic-only stage; estimate for field pilot |
| Messaging | SMS/voice rate × expected messages and retries | Zero for PoC; estimate for pilot |
| Agronomy and translation review | Expert days and language review hours | Include for assumption/advisory review |
| Field visits and stakeholder workshops | Trips, transport, venue, per diem, accessibility | Include only if conducted |
| Training | Officer and farmer training sessions, materials | Future field pilot line |
| Monitoring and evaluation | Instrument design, analysis, independent review | Include project evaluation; field evaluation separately |
| Ethics, legal, and data protection | Review and agreement preparation | Estimate according to local requirements |
| Contingency | Locally approved percentage of eligible costs | State basis and approval rules |

**Budget formula:** total = staff + compute + data + messaging + fieldwork + training + evaluation + governance + contingency. Present both a synthetic PoC budget and a separate field-pilot estimate so the panel can see which costs depend on real deployment.

## 16. Risks and mitigations

| Risk | Effect | Mitigation |
|---|---|---|
| Synthetic patterns are mistaken for field evidence | Overclaiming accuracy or farmer benefit | Label all outputs; separate simulator behaviour from real-world claims |
| Agronomic assumptions are implausible | Misleading scenarios or alerts | Document assumptions and obtain agronomist review before interpreting results |
| Rare events are too few for stable metrics | Unreliable event performance estimates | Report event counts and uncertainty; use scenario stress tests; avoid strong claims |
| Random row split leaks season context | Inflated evaluation | Hold out complete seasons and preserve the split protocol |
| Forecast errors are unrealistic | Misleading model behaviour | Vary error levels and conduct sensitivity analysis; later compare with observed forecast errors |
| Language drafts are incorrect | Confusion or harm in future use | Treat as placeholders; review with fluent speakers and agronomists before field use |
| Offline and messaging features are assumed to exist | Panel overestimates implementation | Clearly mark them as future integrations, not prototype capabilities |
| Future personal data lacks safeguards | Privacy or trust harm | Consent, minimization, agreements, access controls, retention plan, and required approvals |

## 17. Expected outputs and success criteria

### Outputs

- Reproducible synthetic dataset and data dictionary.
- Python generator and processing code.
- Dashboard with synthetic risk visualization and review queue.
- Held-out-season evaluation report.
- Assumption review checklist, risk register, and future field-pilot requirements.
- Panel presentation and defense notes.

### Proof-of-concept success criteria

- Generator reproduces the same dataset for the same seed and creates required rare-event and missing-data cases.
- Data checks and exports complete successfully.
- Dashboard displays risk records and lets a reviewer inspect the synthetic queue.
- Train/test split is season-based and held-out metrics are reported with class counts.
- All synthetic data and limitations are clearly labeled.
- Agronomic assumptions and advisory language are identified for expert review.

These criteria measure prototype completion, not farmer impact.

## 18. Limitations

Synthetic data cannot capture the full distribution of local weather, soil, management practices, crop varieties, pest ecology, reporting bias, or farmer decisions. A model trained on simulator-generated labels may learn the simulator rules rather than agricultural relationships. Season holdout improves the structure of the demonstration but does not create external validity. Example language drafts are not validated translations. The dashboard does not have real GIS, live data ingestion, offline mobile synchronization, or a messaging gateway. No real farmers are involved, so no conclusions about usability, adoption, or benefit can be made.

## 19. Conclusion

AgriAlert provides a structured way to demonstrate how synthetic climate and crop information could move through a risk-scoring and officer-review workflow. The project’s contribution is a reproducible technical proof of concept and a clear path to responsible validation. Its claims remain limited to software behaviour under generated scenarios. Real-world use would require local data, agronomic validation, stakeholder agreements, privacy and ethics safeguards, and a separately evaluated field pilot.

## 20. Suggested references for the final academic version

The panel copy should cite current, authoritative sources selected for the chosen country and crop. Add verified references for: climate risks to smallholder maize; crop-stage water stress; relevant pest ecology; satellite vegetation/rainfall products; forecast verification; machine-learning validation under temporal shift; local data protection law; and research ethics. The location and jurisdiction are not specified yet, so this proposal intentionally does not invent local legal or agronomic citations.
