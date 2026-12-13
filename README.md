# Ultra-High-RPM Solid Nano/Micro-Nano Granular Tribology Simulation (15,000 - 1,000,000 RPM)

**Status:** Physics-Simulated & Sensitivity-Tested Proof-of-Concept (No Physical Hardware or Spin-Rig Test Verification)

## Overview

This repository presents a multi-regime computational physics simulation and sensitivity study for high-speed rolling-element bearing systems operating from **15,000 to 1,000,000 RPM** without conventional liquid grease or external oil-mist plumbing.

Rather than relying on a single bearing geometry and grease formulation across extreme speeds, the architecture partitions the operating speed spectrum into four regimes (**R1**, **R2**, **R3a**, **R3b**), pairs low-inertia/low-thermal-expansion structural materials with engineered solid granules (**NG-hBN-AgShell**), and evaluates **size-exclusion retention**, **granular fluidization ("breathing")**, **micro-to-nano transitional particle sizing**, **intermittent inter-particle friction**, **packing/seal air-gap volume slip-out**, and **directional thermal channelization**.

## Key Engineering Takeaways (From Physics Simulation)

* **Why Grease Hits a Ceiling Above 60,000 RPM:** In baseline Monte Carlo checks across R1-R3b, conventional grease suffers from centrifugal lubricant escape and high-speed raceway starvation/channeling above 60,000 RPM.
* **Regime Band-Splitting & Structural Stack:** Scaling pitch diameter (d<sub>m</sub>) down from **31.0 mm** (R1) to **18.0 mm** (R2), **9.5 mm** (R3a), and **5.5 mm** (R3b) alongside lightweight ceramic/FGM/polyimide elements bounds peripheral speed factor (n &middot; d<sub>m</sub>) and centrifugal ball load (F<sub>c</sub>).
* **R1 Tailoring & Tolerance Control:** Customizing R1 granule sizing, fill fraction, and elastic restitution—then tightening particle and retention-gap coefficients of variation (CV)—eliminates low-speed agitation leakage and raises Monte Carlo pass yields above **98%** across regimes.
* **Micro-to-Nano Transitional Sizing (2.5 - 4.0 &mu;m):** Because pure nano-scale particles can be difficult to synthesize uniformly and prone to clumping or gap escape, transitional micro-to-nano granules (such as **4.0 &mu;m** particles with a **1.15 &mu;m** retention gap, or **2.5 &mu;m** with a **0.75 &mu;m** gap) balance manufacturability, low inter-particle friction (&mu;<sub>pp</sub>), low air-gap volume slip-out, and conductive heat drainage.
* **Thermodynamic Drainage & Scope Boundary:** Two-node thermal estimates incorporating friction heat, aerodynamic windage drag (&prop; d<sub>m</sub><sup>3.2</sup> &omega;<sup>1.85</sup>), and directional heat channelization (k<sub>chan</sub>) keep 95th-percentile contact temperatures well below regime thermal caps in simulation. All metrics reflect computational physics modeling and sensitivity sweeps rather than physical hardware test data.

## Regime Summary (Coupled Physics Simulation Reference)

| Regime | Speed Band (RPM) | Pitch Dia. d<sub>m</sub> (mm) | Ball Dia. (mm) | Max n &middot; d<sub>m</sub> (M mm&middot;rpm) | Temp Cap (&deg;C) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **R1_15k_60k** | 15,000 - 60,000 | 31.0 | 5.5 | 1.86 | 160.0 |
| **R2_60k_250k** | 60,000 - 250,000 | 18.0 | 3.2 | 4.50 | 185.0 |
| **R3a_250k_500k** | 250,000 - 500,000 | 9.5 | 1.8 | 4.75 | 210.0 |
| **R3b_500k_1M** | 500,000 - 1,000,000 | 5.5 | 1.1 | 5.50 | 240.0 |

## Repository Contents

* `README.md` - Architecture summary, regime table, physics scope, and attribution.
* `simulation_suite.py` - Self-contained NumPy/Pandas/Matplotlib Monte Carlo simulation script for Google Colab or local Python execution.
* `References.md` - Intellectual property and citation notice.
* `LICENSE` - Apache-2.0 license.

## Limitations & Future Work

* **No Physical Prototyping / Spin Testing:** Real-world tribocharging, long-duration wear debris accumulation, non-uniform thermal distortion, and precision micro-gap machining tolerances are not test-verified in this repository.
* **Next Planned Extensions:** Time-stepped transient thermal/clearance closure, deeper sensitivity sweeps on inter-particle friction bursts, and eventual bench/tribometer validation when resources permit.

## Author & Collaboration Attribution

* **Lead Author / Principal Investigator / Sole Inventor:** Abhishek Singh
* **Copyright:** Copyright (c) 2026 Abhishek Singh
* **Contact:** abhishek1033@gmail.com | abhishek.s@live.in
* **ORCID:** https://orcid.org/0009-0004-6913-096X
* **GitHub:** https://github.com/Abhishek1033ubuntu
* **AI Collaboration Note:** Developed iteratively with computational modeling, code generation, and analytical review assistance from Google Gemini.
