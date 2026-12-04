<a href="https://devhasif.vercel.app"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/kyoto/hasif.svg" width="100%" alt="Hasif — AI engineering, computer vision and data systems"/></a>

I’m an AI and software developer based in Singapore. My work spans computer vision, multimodal AI, data engineering and full-stack systems, from training and evaluating models to building the pipelines, interfaces and infrastructure around them.

I'm especially interested in how models behave beyond a notebook: reproducible experiments, grounded outputs, measurable performance, privacy-aware workflows and systems that can actually be used. This profile is an index of the code, experiments and collaborative projects behind that work.

**[DevHasif — portfolio & case studies ↗](https://devhasif.vercel.app)** · [Projects](#user-content-selected-projects) · [Repository index](#user-content-repository-index) · [Toolkit](#user-content-engineering-toolkit) · [Contributions](#user-content-contributions)

## Selected projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/MuhammadHasifF/PitchProfile"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/kyoto/pitchprofile.svg" width="100%" alt="PitchProfile match centre showing tracked players and the pitch map"/></a><br>
<strong><a href="https://github.com/MuhammadHasifF/PitchProfile">PitchProfile</a></strong><br><sub>COMPUTER VISION / SPORTS ANALYTICS</sub>
<p>Full-match tracking, player identification, event recognition and 40+ statistics. Live inference and a browser-based model demo.</p>
<code>PyTorch</code> <code>YOLO</code> <code>OpenCV</code><br><a href="https://huggingface.co/spaces/havochadi/pitchprofile-football-detector">Try the model</a>
<details><summary>Models and data</summary>
<a href="https://github.com/MuhammadHasifF/PitchProfile/blob/main/docs/COMPARISON.md">Model comparison</a> · <a href="https://github.com/MuhammadHasifF/PitchProfile/blob/main/docs/OUR_DATA.md">Dataset notes</a>
</details>
</td>
<td width="50%" valign="top">
<a href="https://github.com/MuhammadHasifF/ParkSmartSG"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/kyoto/parksmart.svg" width="100%" alt="ParkSmart SG comparing carpark prices and availability in Tampines Central"/></a><br>
<strong><a href="https://github.com/MuhammadHasifF/ParkSmartSG">ParkSmart SG</a></strong><br><sub>DATA ENGINEERING / URBAN ANALYTICS</sub>
<p>Live HDB and URA feeds, historical availability forecasting, tariff calculations and a dual-database architecture.</p>
<code>FastAPI</code> <code>PostgreSQL</code> <code>MongoDB</code>
<details><summary>Architecture and benchmarks</summary>
<a href="https://github.com/MuhammadHasifF/ParkSmartSG/blob/main/docs/ARCHITECTURE.md">System architecture</a> · <a href="https://github.com/MuhammadHasifF/ParkSmartSG/blob/main/docs/benchmarks/results-real/B-02-history-load.md">Historical load benchmark</a>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a href="https://github.com/MuhammadHasifF/ESP32-S3_Configurable_Edge"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/kyoto/configurable-edge.svg" width="100%" alt="The wired ESP32-S3 processing and display boards on the workbench"/></a><br>
<strong><a href="https://github.com/MuhammadHasifF/ESP32-S3_Configurable_Edge">Configurable Edge Platform</a></strong><br><sub>EMBEDDED ML / REAL-TIME SYSTEMS</sub>
<p>Three-board MQTT sensing and inference demo. My INT8 benchmarks measured 1.36–3.35× acceleration using ESP-NN on ESP32-S3.</p>
<code>C/C++</code> <code>µT-Kernel</code> <code>MQTT</code>
<details><summary>Hardware and performance</summary>
<a href="https://github.com/MuhammadHasifF/ESP32-S3_Configurable_Edge/blob/main/docs/d6/PEOPLE_COUNTER_LIVE_TEST_20261124.md">Live hardware test</a> · <a href="https://github.com/junyonggoh2004/EMBSYS-P2-AAI15/pull/12">INT8 benchmarks</a>
</details>
</td>
<td valign="top">
<a href="https://github.com/MuhammadHasifF/NebiusxNVDIA2026_Polarity"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/kyoto/polarity.svg" width="100%" alt="Real Polarity breadboard and camera calibration markers"/></a><br>
<strong><a href="https://github.com/MuhammadHasifF/NebiusxNVDIA2026_Polarity">Polarity</a></strong><br><sub>MULTIMODAL AI / PHYSICAL SYSTEMS</sub>
<p>Camera-based breadboard feedback with quality gates, schema-validated vision judgments and deterministic verdicts. </p>
<code>OpenCV</code> <code>Nemotron</code> <code>FastAPI</code><br><a href="https://youtu.be/ACN0nA6o1I4">Watch the demo</a>
<details><summary>Pipeline and evaluation</summary>
<a href="https://github.com/MuhammadHasifF/NebiusxNVDIA2026_Polarity/blob/main/docs/ARCHITECTURE.md">Pipeline architecture</a> · <a href="https://github.com/MuhammadHasifF/NebiusxNVDIA2026_Polarity/blob/main/docs/EVAL_RESULTS.md">Evaluation notes</a>
</details>
</td>
</tr>
<tr>
<td valign="top">
<a href="https://github.com/MuhammadHasifF/SIT_AIChallenge2026_CSIL"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/kyoto/clinical-skills.svg" width="100%" alt="Clinical Skills Intelligence Lab public evidence-review demo"/></a><br>
<strong><a href="https://github.com/MuhammadHasifF/SIT_AIChallenge2026_CSIL">Clinical Skills Intelligence Lab</a></strong><br><sub>HEALTHCARE AI / MULTIMODAL REVIEW</sub>
<p>Proof of concept for educator review of physiotherapy practice videos, combining pose and audio evidence. Not a clinically validated assessment tool.</p>
<code>Computer vision</code> <code>Audio</code> <code>Python</code>
<details><summary>Demo and evidence</summary>
<a href="https://csil-evidence-review-2026.brendanchan2122.chatgpt.site/">Open the demo</a> · <a href="https://github.com/MuhammadHasifF/SIT_AIChallenge2026_CSIL/blob/main/docs/11-multimodal-evidence-and-scoring-policy.md">Evidence pipeline</a>
</details>
</td>
<td valign="top">
<a href="https://github.com/MuhammadHasifF/SingHacks2026_Ripple_PurchaseLarp"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/kyoto/purchase-larp.svg" width="100%" alt="Purchase LARP live procurement application"/></a><br>
<strong><a href="https://github.com/MuhammadHasifF/SingHacks2026_Ripple_PurchaseLarp">Purchase LARP</a></strong><br><sub>AGENTIC AI / TRANSACTION SYSTEMS</sub>
<p>Multi-agent procurement with deterministic policy checks, human approval and XRPL testnet settlement.</p>
<code>Gemini</code> <code>XRPL</code> <code>TypeScript</code><br><a href="https://purchase-larp.vercel.app/">Open project</a>
<details><summary>Architecture and policy</summary>
<a href="https://github.com/MuhammadHasifF/SingHacks2026_Ripple_PurchaseLarp/blob/main/docs/architecture.md">System architecture</a> · <a href="https://github.com/MuhammadHasifF/SingHacks2026_Ripple_PurchaseLarp/blob/main/src/lib/policy/rules.ts">Policy rules</a>
</details>
</td>
</tr>
</table>

<sub>Selected projects include collaborative work. Descriptions refer to team-built systems; the contribution feed below records merged pull requests.</sub>

## Repository index

<img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/kyoto/repository-grove.svg" width="100%" alt=""/>

Expand a collection to explore its code. **26 project and foundation repositories**, plus this profile's source.

<details>
<summary><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/category-1.svg" width="23" height="23" alt="" /> &nbsp; <strong>Vision &amp; applied AI</strong> &nbsp;·&nbsp; 7 repositories</summary>

- [PitchProfile](https://github.com/MuhammadHasifF/PitchProfile) — Football vision & tracking
- [Polarity](https://github.com/MuhammadHasifF/NebiusxNVDIA2026_Polarity) — Multimodal lab inspection
- [Clinical Skills Intelligence Lab](https://github.com/MuhammadHasifF/SIT_AIChallenge2026_CSIL) — Clinical skills review POC
- [CampusMind](https://github.com/MuhammadHasifF/AlibabaCloud_Qoder2026) — CampusMind · grounded learning
- [BrainGit](https://github.com/MuhammadHasifF/BrainGit) — Personal AI agent
- [Math Study Bot](https://github.com/MuhammadHasifF/Math_StudyBot) — Math learning assistant
- [MSIG Travel Assistant](https://github.com/MuhammadHasifF/SingHacks2025_MSIG_TravelAssistant) — Travel policy assistant

</details>

<details>
<summary><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/category-2.svg" width="23" height="23" alt="" /> &nbsp; <strong>Data &amp; machine learning</strong> &nbsp;·&nbsp; 6 repositories</summary>

- [ParkSmart SG](https://github.com/MuhammadHasifF/ParkSmartSG) — Live parking analytics
- [M5 Retail Forecasting](https://github.com/MuhammadHasifF/Major_Project_M5Accuracy) — Retail demand forecasting
- [IBM Telco Churn](https://github.com/MuhammadHasifF/IBM_Telco_Customer_Churn) — Churn classification
- [SG Income Growth](https://github.com/MuhammadHasifF/SGIncomeGrowth_Analysis) — Singapore income analysis
- [StalkingStocks](https://github.com/MuhammadHasifF/StalkingStocks) — Market data
- [Titanic Lab](https://github.com/MuhammadHasifF/Titanic_Lab) — Classification lab

</details>

<details>
<summary><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/category-3.svg" width="23" height="23" alt="" /> &nbsp; <strong>Edge &amp; software systems</strong> &nbsp;·&nbsp; 4 repositories</summary>

- [Configurable Edge Platform](https://github.com/MuhammadHasifF/ESP32-S3_Configurable_Edge) — Firmware & embedded ML
- [SkillSwap](https://github.com/MuhammadHasifF/SkillSwap) — Service marketplace
- [Class Management System](https://github.com/MuhammadHasifF/Class_Management_System) — Class management
- [CyberScouts](https://github.com/MuhammadHasifF/CyberScouts) — Cybersecurity project

</details>

<details>
<summary><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/category-4.svg" width="23" height="23" alt="" /> &nbsp; <strong>Products &amp; hackathons</strong> &nbsp;·&nbsp; 4 repositories</summary>

- [Purchase LARP](https://github.com/MuhammadHasifF/SingHacks2026_Ripple_PurchaseLarp) — Agentic procurement
- [KithRelay](https://github.com/MuhammadHasifF/KithRelay_TencentCloud2026) — Care document reconciliation
- [StepSave Rewards](https://github.com/MuhammadHasifF/HackRift2025_StepSaveRewards) — Rewards prototype
- [Ancileo / MSIG Payments](https://github.com/MuhammadHasifF/AncileoMsig_Fork_Payments) — Payment integration

</details>

<details>
<summary><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/category-5.svg" width="23" height="23" alt="" /> &nbsp; <strong>Web &amp; foundations</strong> &nbsp;·&nbsp; 5 repositories</summary>

- [DevHasif](https://github.com/MuhammadHasifF/DevHasif) — Portfolio source
- [GitHub Pages](https://github.com/MuhammadHasifF/MuhammadHasifF.github.io) — GitHub Pages
- [Python Search Algorithms](https://github.com/MuhammadHasifF/Python_Search_Algorithms) — Search algorithms
- [Python Fundamentals](https://github.com/MuhammadHasifF/Python_Fundamentals) — Python foundations
- [Research Papers](https://github.com/MuhammadHasifF/Papers_By_Hasif) — Paper collection

</details>

[Browse all repositories](https://github.com/MuhammadHasifF?tab=repositories) · [Profile source](https://github.com/MuhammadHasifF/MuhammadHasifF)

## Engineering toolkit

<table>
<tr><td width="50%"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/kyoto/toolkit-01.svg" width="100%" alt="Languages: Python, SQL, TypeScript, JavaScript, C / C++, R"/></td><td width="50%"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/kyoto/toolkit-02.svg" width="100%" alt="Vision &amp; machine learning: PyTorch, OpenCV, YOLO, scikit-learn, XGBoost, LightGBM"/></td></tr>
<tr><td width="50%"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/kyoto/toolkit-03.svg" width="100%" alt="Data &amp; infrastructure: PostgreSQL, MongoDB, pgvector, Docker, Pandas, NumPy"/></td><td width="50%"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/kyoto/toolkit-04.svg" width="100%" alt="Web &amp; backend: React, Next.js, FastAPI, Django REST, Vite, REST APIs"/></td></tr>
<tr><td width="50%"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/kyoto/toolkit-05.svg" width="100%" alt="AI &amp; orchestration: Gemini, Qwen, LangChain, Tool calling, Embeddings, Pydantic"/></td><td width="50%"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/kyoto/toolkit-06.svg" width="100%" alt="Edge &amp; delivery: ESP32-S3, µT-Kernel, MQTT, Git, Pytest, CI/CD"/></td></tr>
</table>

<sub>Tools demonstrated in the repositories above and in the DevHasif project catalogue.</sub>

## Contributions

<a href="https://github.com/search?q=author%3AMuhammadHasifF+is%3Apr+is%3Amerged+is%3Apublic&type=pullrequests"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/activity.svg" width="100%" alt="Public repository count and merged pull request history"/></a>

<!-- ACTIVITY:START -->
**27 public repositories · 121 public merged PRs** (includes this profile repository)

### Recent merged pull requests

- `2026-11-29` · <a href="https://github.com/busyclasher/DS_-P3_76/pull/16">Hasif/submission cleanup</a> — <sub>busyclasher/DS_-P3_76</sub>
- `2026-11-28` · <a href="https://github.com/busyclasher/DS_-P3_76/pull/15">Submission README with diagrams; technical detail moves to docs/REFER…</a> — <sub>busyclasher/DS_-P3_76</sub>
- `2026-11-28` · <a href="https://github.com/busyclasher/DS_-P3_76/pull/14">Benchmarks on the real readings, and the history load (B-02)</a> — <sub>busyclasher/DS_-P3_76</sub>
- `2026-11-27` · <a href="https://github.com/busyclasher/DS_-P3_76/pull/13">Hasif/history fetch</a> — <sub>busyclasher/DS_-P3_76</sub>
- `2026-11-26` · <a href="https://github.com/busyclasher/DS_-P3_76/pull/12">OneMap: put an exact or leading name match first; record live OneMap …</a> — <sub>busyclasher/DS_-P3_76</sub>
- `2026-11-26` · <a href="https://github.com/busyclasher/DS_-P3_76/pull/11">Hasif/final</a> — <sub>busyclasher/DS_-P3_76</sub>
- `2026-11-26` · <a href="https://github.com/busyclasher/DS_-P3_76/pull/10">Hasif/post tariff rerun</a> — <sub>busyclasher/DS_-P3_76</sub>
- `2026-11-22` · <a href="https://github.com/junyonggoh2004/EMBSYS-P2-AAI15/pull/14">D4 live ml sitt</a> — <sub>junyonggoh2004/EMBSYS-P2-AAI15</sub>

<sub>Last refreshed: 2026-12-04 SGT. Recent feed excludes profile maintenance.</sub>
<!-- ACTIVITY:END -->

[All public merged PRs](https://github.com/search?q=author%3AMuhammadHasifF+is%3Apr+is%3Amerged+is%3Apublic&type=pullrequests) · [GitHub contribution history](https://github.com/MuhammadHasifF#year-list-container)

---

<sub>Case studies and demos: <a href="https://devhasif.vercel.app">DevHasif</a> · <a href="https://github.com/MuhammadHasifF/MuhammadHasifF">Profile source</a></sub>
