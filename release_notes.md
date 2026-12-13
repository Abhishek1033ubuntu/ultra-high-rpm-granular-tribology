## v1.0.0-sim - Initial Physics-Simulated Release (15,000 - 1,000,000 RPM)

**Scope Notice:** All results, yields, temperature estimates, and slip-out figures in this release come from multi-regime computational physics simulations and Monte Carlo sensitivity analyses. No physical prototype, tribometer, or high-speed spin-rig testing has been performed.

### What Is Included in `v1.0.0-sim`

* **Four-Regime Speed Architecture (`R1` - `R3b`):** Partitions **15,000 to 1,000,000 RPM** across `R1_15k_60k` (d<sub>m</sub> = 31.0 mm), `R2_60k_250k` (d<sub>m</sub> = 18.0 mm), `R3a_250k_500k` (d<sub>m</sub> = 9.5 mm), and `R3b_500k_1M` (d<sub>m</sub> = 5.5 mm) to bound speed factor (n &middot; d<sub>m</sub>) and centrifugal ball forces.
* **Solid Nano / Micro-Nano Granular Lubrication Paradigm:** Evaluates replacing conventional grease and external oil-mist plumbing with fluidized solid granules retained by size-exclusion gaps, including transitional micro-to-nano particle sizing (**2.5 - 4.0 &mu;m** particles paired with **0.75 - 1.15 &mu;m** retention gaps), `R1` customization, intermittent inter-particle friction (&mu;<sub>pp</sub>), packing/seal air-gap volume slip-out, and directional heat channelization (k<sub>chan</sub>).
* **Repository & Citation Package:**
  * `README.md` with international reference case studies and links, challenges and step-by-step mitigations, regime table, visual diagram reference, and author/collaboration attribution.
  * `simulation_suite.py` for running Monte Carlo regime simulations in Google Colab or Python.
  * `development_tutoring_regimes.png` visual overview of the speed regimes and retention/thermal mechanisms.
  * `CITATION.cff` and `References.md` for citation metadata and intellectual property notice.

### Limitations & Next Steps

* Physical hardware validation, micro-gap machining feasibility, triboelectric charging, and multi-hundred-hour wear debris evolution remain open for future experimental work.

### Author & Attribution

* **Lead Author / Principal Investigator / Sole Inventor:** Abhishek Singh (Copyright &copy; 2026 Abhishek Singh)
* **ORCID:** https://orcid.org/0009-0004-6913-096X | **GitHub:** https://github.com/Abhishek1033ubuntu
* **AI Collaboration:** Developed iteratively with computational modeling, code structuring, and documentation assistance from Google Gemini.
