<p><a href="https://devhasif.vercel.app"><picture>
<source media="(max-width: 767px)" srcset="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/profile/hasif-portrait.svg"/>
<img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/profile/hasif-landscape.svg" width="100%" alt="Hasif in a Kyoto bamboo grove. AI engineering, computer vision, and data systems. Singapore."/>
</picture></a></p>

I build computer vision and multimodal AI systems, from data pipelines and model evaluation to the interfaces people use. I focus on reproducible experiments, outputs grounded in evidence, and privacy-aware design.

**[Portfolio](https://devhasif.vercel.app)** · [Projects](#user-content-selected-projects) · [Repositories](#user-content-repository-index) · [Toolkit](#user-content-engineering-toolkit) · [Contributions](#user-content-contributions)

## Selected projects

<table width="100%">
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/MuhammadHasifF/PitchProfile"><picture><source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/gallery/pitchprofile.webp"></source><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/gallery/pitchprofile-live.webp" width="100%" alt="PitchProfile tracking players in a football match in real time"></picture></a>
      <h3><a href="https://github.com/MuhammadHasifF/PitchProfile">PitchProfile</a></h3>
      <p>Tracks and identifies players across full football matches, detects events, and computes 40+ statistics. Includes live inference and a browser demo.</p>
      <p><code>PyTorch</code> <code>YOLO</code> <code>OpenCV</code></p>
      <details>
        <summary>Demo, models and data</summary>
        <ul>
        <li><a href="https://huggingface.co/spaces/havochadi/pitchprofile-football-detector">Try the model</a></li>
        <li><a href="https://github.com/MuhammadHasifF/PitchProfile/blob/main/docs/COMPARISON.md">Model comparison</a></li>
        <li><a href="https://github.com/MuhammadHasifF/PitchProfile/blob/main/docs/OUR_DATA.md">Dataset notes</a></li>
        </ul>
      </details>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/MuhammadHasifF/ParkSmartSG"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/gallery/parksmart.webp" width="100%" alt="Two ParkSmart SG parking options with prices and available lots"></a>
      <h3><a href="https://github.com/MuhammadHasifF/ParkSmartSG">ParkSmart SG</a></h3>
      <p>Combines live HDB and URA feeds with cost estimates and forecasts. PostgreSQL stores carparks and rates, and MongoDB stores availability history.</p>
      <p><code>FastAPI</code> <code>PostgreSQL</code> <code>MongoDB</code></p>
      <details>
        <summary>Architecture and benchmarks</summary>
        <ul>
        <li><a href="https://github.com/MuhammadHasifF/ParkSmartSG/blob/main/docs/ARCHITECTURE.md">System architecture</a></li>
        <li><a href="https://github.com/MuhammadHasifF/ParkSmartSG/blob/main/docs/benchmarks/results-real/B-02-history-load.md">Historical load benchmark</a></li>
        </ul>
      </details>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/MuhammadHasifF/ESP32-S3_Configurable_Edge"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/gallery/configurable-edge.svg" width="100%" alt="ESP32-S3 display, controller, and sensor boards on the workbench"></a>
      <h3><a href="https://github.com/MuhammadHasifF/ESP32-S3_Configurable_Edge">Configurable Edge Platform</a></h3>
      <p>Three ESP32-S3 boards share sensor data and inference results over MQTT. INT8 inference ran 1.36–3.35× faster with ESP-NN in my benchmarks.</p>
      <p><code>C/C++</code> <code>µT-Kernel</code> <code>MQTT</code></p>
      <details>
        <summary>Hardware and benchmarks</summary>
        <ul>
        <li><a href="https://github.com/MuhammadHasifF/ESP32-S3_Configurable_Edge/blob/main/docs/d6/PEOPLE_COUNTER_LIVE_TEST_20261124.md">Live hardware test</a></li>
        <li><a href="https://github.com/junyonggoh2004/EMBSYS-P2-AAI15/pull/12">INT8 benchmarks</a></li>
        </ul>
      </details>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/MuhammadHasifF/NebiusxNVDIA2026_Polarity"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/gallery/polarity.webp" width="100%" alt="Polarity breadboard and four camera calibration markers"></a>
      <h3><a href="https://github.com/MuhammadHasifF/NebiusxNVDIA2026_Polarity">Polarity</a></h3>
      <p>Checks breadboard wiring from camera images. It screens image quality, verifies the vision model’s output, and applies fixed rules to the feedback.</p>
      <p><code>OpenCV</code> <code>Nemotron</code> <code>FastAPI</code></p>
      <details>
        <summary>Demo and evaluation</summary>
        <ul>
        <li><a href="https://youtu.be/ACN0nA6o1I4">Watch the demo</a></li>
        <li><a href="https://github.com/MuhammadHasifF/NebiusxNVDIA2026_Polarity/blob/main/docs/ARCHITECTURE.md">Pipeline architecture</a></li>
        <li><a href="https://github.com/MuhammadHasifF/NebiusxNVDIA2026_Polarity/blob/main/docs/EVAL_RESULTS.md">Evaluation notes</a></li>
        </ul>
      </details>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/MuhammadHasifF/SIT_AIChallenge2026_CSIL"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/gallery/clinical-skills.webp" width="100%" alt="Clinical Skills Intelligence Lab public evidence-review demo"></a>
      <h3><a href="https://github.com/MuhammadHasifF/SIT_AIChallenge2026_CSIL">Clinical Skills Intelligence Lab</a></h3>
      <p>Combines pose and audio cues from physiotherapy videos so educators can review student demonstrations. Built as a proof of concept.</p>
      <p><code>Computer vision</code> <code>Audio</code> <code>Python</code></p>
      <details>
        <summary>Demo and evidence</summary>
        <ul>
        <li><a href="https://csil-evidence-review-2026.brendanchan2122.chatgpt.site/">Open the demo</a></li>
        <li><a href="https://github.com/MuhammadHasifF/SIT_AIChallenge2026_CSIL/blob/main/docs/11-multimodal-evidence-and-scoring-policy.md">Evidence pipeline</a></li>
        </ul>
      </details>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/MuhammadHasifF/SingHacks2026_Ripple_PurchaseLarp"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/gallery/purchase-larp.webp" width="100%" alt="Purchase LARP procurement app"></a>
      <h3><a href="https://github.com/MuhammadHasifF/SingHacks2026_Ripple_PurchaseLarp">Purchase LARP</a></h3>
      <p>Coordinates procurement agents and checks transactions against spending rules. Settles on the XRPL testnet after human approval.</p>
      <p><code>Gemini</code> <code>XRPL</code> <code>TypeScript</code></p>
      <details>
        <summary>App, architecture and policy</summary>
        <ul>
        <li><a href="https://purchase-larp.vercel.app/">Open project</a></li>
        <li><a href="https://github.com/MuhammadHasifF/SingHacks2026_Ripple_PurchaseLarp/blob/main/docs/architecture.md">System architecture</a></li>
        <li><a href="https://github.com/MuhammadHasifF/SingHacks2026_Ripple_PurchaseLarp/blob/main/src/lib/policy/rules.ts">Policy rules</a></li>
        </ul>
      </details>
    </td>
  </tr>
</table>

Collaborative project descriptions cover the team’s work. My merged pull requests show what I contributed.

## Repository index

26 repositories across five categories.

<details>
<summary><strong>Vision &amp; applied AI</strong> · 7 repositories</summary>

- [PitchProfile](https://github.com/MuhammadHasifF/PitchProfile) — Football player tracking and match analysis
- [Polarity](https://github.com/MuhammadHasifF/NebiusxNVDIA2026_Polarity) — Camera-based breadboard feedback
- [Clinical Skills Intelligence Lab](https://github.com/MuhammadHasifF/SIT_AIChallenge2026_CSIL) — Physiotherapy video review prototype
- [Campus Mind](https://github.com/MuhammadHasifF/AlibabaCloud_Qoder2026) — Source-grounded study assistant
- [BrainGit](https://github.com/MuhammadHasifF/BrainGit) — Personal AI assistant
- [Math Study Bot](https://github.com/MuhammadHasifF/Math_StudyBot) — Math study assistant
- [MSIG Travel Assistant](https://github.com/MuhammadHasifF/SingHacks2025_MSIG_TravelAssistant) — Travel insurance guidance

</details>

<details>
<summary><strong>Data &amp; machine learning</strong> · 6 repositories</summary>

- [ParkSmart SG](https://github.com/MuhammadHasifF/ParkSmartSG) — Live parking data and forecasts
- [M5 Retail Forecasting](https://github.com/MuhammadHasifF/Major_Project_M5Accuracy) — Retail demand forecasting
- [IBM Telco Churn](https://github.com/MuhammadHasifF/IBM_Telco_Customer_Churn) — Customer churn classification
- [SG Income Growth](https://github.com/MuhammadHasifF/SGIncomeGrowth_Analysis) — Singapore income trends
- [StalkingStocks](https://github.com/MuhammadHasifF/StalkingStocks) — Market data analysis
- [Titanic Lab](https://github.com/MuhammadHasifF/Titanic_Lab) — Survival classification

</details>

<details>
<summary><strong>Edge &amp; software systems</strong> · 4 repositories</summary>

- [Configurable Edge Platform](https://github.com/MuhammadHasifF/ESP32-S3_Configurable_Edge) — ESP32-S3 firmware and inference
- [SkillSwap](https://github.com/MuhammadHasifF/SkillSwap) — Peer-to-peer service marketplace
- [Class Management System](https://github.com/MuhammadHasifF/Class_Management_System) — Class administration
- [CyberScouts](https://github.com/MuhammadHasifF/CyberScouts) — Cybersecurity project

</details>

<details>
<summary><strong>Products &amp; hackathons</strong> · 4 repositories</summary>

- [Purchase LARP](https://github.com/MuhammadHasifF/SingHacks2026_Ripple_PurchaseLarp) — Multi-agent procurement
- [KithRelay](https://github.com/MuhammadHasifF/KithRelay_TencentCloud2026) — Care document reconciliation
- [StepSave Rewards](https://github.com/MuhammadHasifF/HackRift2025_StepSaveRewards) — Rewards prototype
- [Ancileo / MSIG Payments](https://github.com/MuhammadHasifF/AncileoMsig_Fork_Payments) — Payment integration

</details>

<details>
<summary><strong>Web &amp; foundations</strong> · 5 repositories</summary>

- [DevHasif](https://github.com/MuhammadHasifF/DevHasif) — Portfolio source
- [GitHub Pages](https://github.com/MuhammadHasifF/MuhammadHasifF.github.io) — GitHub Pages site
- [Python Search Algorithms](https://github.com/MuhammadHasifF/Python_Search_Algorithms) — Search algorithm implementations
- [Python Fundamentals](https://github.com/MuhammadHasifF/Python_Fundamentals) — Python exercises
- [Research Papers](https://github.com/MuhammadHasifF/Papers_By_Hasif) — Research and technical reports

</details>

[Browse all repositories](https://github.com/MuhammadHasifF?tab=repositories) · [Profile source](https://github.com/MuhammadHasifF/MuhammadHasifF)

## Engineering toolkit

<table>
<tr><td width="50%"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/gallery/toolkit-01.svg" width="100%" alt="Languages: Python, SQL, TypeScript, JavaScript, C / C++, R"/></td><td width="50%"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/gallery/toolkit-02.svg" width="100%" alt="Vision &amp; machine learning: PyTorch, OpenCV, YOLO, scikit-learn, XGBoost, LightGBM"/></td></tr>
<tr><td width="50%"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/gallery/toolkit-03.svg" width="100%" alt="Data &amp; infrastructure: PostgreSQL, MongoDB, pgvector, Docker, Pandas, NumPy"/></td><td width="50%"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/gallery/toolkit-04.svg" width="100%" alt="Web &amp; backend: React, Next.js, FastAPI, Django REST, Vite, REST APIs"/></td></tr>
<tr><td width="50%"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/gallery/toolkit-05.svg" width="100%" alt="AI &amp; orchestration: Gemini, Qwen, LangChain, Tool calling, Embeddings, Pydantic"/></td><td width="50%"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/gallery/toolkit-06.svg" width="100%" alt="Edge &amp; delivery: ESP32-S3, µT-Kernel, MQTT, Git, Pytest, CI/CD"/></td></tr>
</table>

## Contributions

<a href="https://github.com/search?q=author%3AMuhammadHasifF+is%3Apr+is%3Amerged+is%3Apublic&type=pullrequests"><img src="https://raw.githubusercontent.com/MuhammadHasifF/MuhammadHasifF/main/assets/activity.svg?v=5" width="100%" alt="Public repository count and merged pull request history"/></a>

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
