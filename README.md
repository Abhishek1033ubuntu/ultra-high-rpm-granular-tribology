# Ultra-High-RPM Solid Nano/Micro-Nano Granular Tribology Simulation (15,000 - 1,000,000 RPM)

![Status](https://img.shields.io/badge/Status-Physics--Simulated%20%26%20Sensitivity--Tested-blue)
![Stage](https://img.shields.io/badge/Stage-Pre--Hardware%20%2F%20Pre--Publication-informational)
![Speed Envelope](https://img.shields.io/badge/Speed-15k--1%2C000k%20RPM-teal)
![Author](https://img.shields.io/badge/Author-Abhishek%20Singh-lightgrey)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0004--6913--096X-a6ce39)](https://orcid.org/0009-0004-6913-096X)
[![GitHub](https://img.shields.io/badge/GitHub-Abhishek1033ubuntu-181717)](https://github.com/Abhishek1033ubuntu)  
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25150218-blue?style=for-the-badge&logo=zenodo&logoColor=white)](https://doi.org/10.5281/zenodo.25150218)  

**Status:** Physics-Simulated & Sensitivity-Tested Proof-of-Concept (No Physical Hardware or Spin-Rig Test Verification)

## Overview

This repository presents a multi-regime computational physics simulation and sensitivity study for rolling-element bearing systems operating across **15,000 to 1,000,000 RPM** without conventional liquid grease or external oil-mist plumbing.

To avoid relying on a single grease-lubricated bearing geometry up to extreme speeds, the operating envelope is divided into four speed regimes (**R1: 15k-60k RPM**, **R2: 60k-250k RPM**, **R3a: 250k-500k RPM**, **R3b: 500k-1,000k RPM**), paired with low-density/low-thermal-expansion structural components (**Si<sub>3</sub>N<sub>4</sub>** rolling elements, functionally graded **TiC** rings, and **polyimide** cages), and evaluated for **size-exclusion retention**, **granular fluidization ("breathing")**, **micro-to-nano transitional particle sizing (2.5 - 4.0 &mu;m)**, **intermittent inter-particle friction (&mu;<sub>pp</sub>)**, **packing/seal air-gap volume slip-out**, and **directional thermal channelization (k<sub>chan</sub>)**.

## International Reference Case Studies & Related Works

Real-world bearing and tribology literature establishes why grease-lubricated bearings face thermal and mechanical speed limits, why silicon nitride hybrid bearings aid high-speed operation, and how dry powders/granules and lamellar solid lubricants behave in sliding and bearing contacts:

* **High-Speed Bearing Speed Limits & Grease Lubrication Practice:** [SKF Speed Limitations](https://www.skf.com/sg/products/rolling-bearings/principles-of-rolling-bearing-selection/bearing-selection-process/operating-temperature-and-speed/speed-limitations) and [NSK Grease Lubrication Guide](https://www.nsk.com/tools-resources/abc-bearings/grease-lubrication/) document how grease fill, churning/heat generation, and thermal/mechanical speed limits constrain grease-lubricated bearings as speed rises, pushing extreme high-speed applications toward specialized lubrication, lower-inertia designs, or alternative bearing systems.
* **Hybrid Ceramic (Si<sub>3</sub>N<sub>4</sub>) Bearing Tribology:** [STLE TLT Feature on Hybrid Bearings](https://www.stle.org/files/TLTArchives/2021/07_July/Feature.aspx) and [Patsnap Eureka Silicon Nitride Hybrid Bearing Overview](https://eureka.patsnap.com/materials/silicon-nitride-hybrid-bearing) highlight how low-density Si<sub>3</sub>N<sub>4</sub> rolling elements (~3.2 g/cm<sup>3</sup>) reduce centrifugal inertia and improve performance under thin-film or challenging lubrication conditions compared with all-steel bearings.
* **Powder & Granular Flow Lubrication in Bearings:** [Powder and Granular Lubrication of Journal and Thrust Bearings (ResearchGate Review)](https://www.researchgate.net/profile/R_Pandey4/publication/288087238_POWDER_AND_GRANULAR_LUBRICATION_OF_JOURNAL_AND_THRUST_BEARINGS_A_REVIEW/links/567e360208ae19758387c471/POWDER-AND-GRANULAR-LUBRICATION-OF-JOURNAL-AND-THRUST-BEARINGS-A_REVIEW.pdf) and [Carnegie Mellon University Review of Dry Powder & Granular Lubrication (Wornyoh et al., Journal of Tribology)](https://www.cmu.edu/me/pftl/pdf/Wornyoh%20Powder%20Review_JoT2007.pdf) review experimental and continuum/kinetic models of powder and granular flows, showing how particle size, fill/agitation state, and inelastic/elastic collisions govern load support, shear, and flow regimes.
* **Lamellar Solid Lubricants (h-BN, WS<sub>2</sub>, MoS<sub>2</sub>):** [Lower Friction Dry Lubricant Friction Coefficient Comparison](https://lowerfriction.com/blog/dry-lubricant-friction-coefficients/), [Powderful Solutions WS<sub>2</sub> vs. MoS<sub>2</sub> vs. h-BN Comparison](https://www.powderfulsolutions.com/post/ws2-vs-mos2-vs-hbn-solid-lubricant-comparison), and [h-BN in Sintered Bearing Tribology (ResearchGate)](https://www.researchgate.net/publication/282356828_Hexagonal_boron_nitride_as_a_component_of_the_iron_porous_bearing_friction_on_the_porous_sinters_up_to_150_C) illustrate the trade-offs among lamellar solid lubricants (shear friction, thermal stability, electrical insulation, and sensitivity to contact form and environment).

## Challenges Discovered in Simulation

1. **Conventional Grease Breakdown Above 60,000 RPM:** Scaling a single grease-lubricated geometry up to 1,000,000 RPM leads to high starvation and leakage indices in elevated and ultra-high-speed bands due to centrifugal throw-off and high-speed raceway channeling.
2. **Overlap Risk With Conventional High-Speed Oil / MQO Practice:** Switching to minimal-quantity oil (MQO) plus labyrinth retention resolves high-speed starvation in simulation, but closely parallels established high-speed spindle practice and requires external metering and scavenging hardware.
3. **Pure-Nano Synthesis, Clumping & Seal Slip-Out:** Ultra-fine nano-particles are harder to manufacture uniformly, prone to cohesion/agglomeration, and more vulnerable to escaping through small seal/packing air gaps when fractured into fines at high RPM.
4. **Low-Speed Agitation vs. High-Speed Leakage Trade-Off in R1 (15k-60k RPM):** A larger pitch diameter (d<sub>m</sub> = 31.0 mm) with lower speed agitation faces a trade-off between bed fluidization/jamming (if fill fraction is too high) and particle escape through retention gaps (if size-to-gap tolerances are loose).
5. **Intermittent Inter-Particle Friction & Heat Channelization:** Rubbing and sporadic clustering among solid particles add internal friction heating and wear fines, making directional heat drainage from the contact zone to the outer ring and housing essential.

## Step-by-Step Mitigation Progression

* **Step 1 - Regime Partitioning & Geometry Scaling:** Split 15,000-1,000,000 RPM into four regimes (**R1: 15k-60k**, **R2: 60k-250k**, **R3a: 250k-500k**, **R3b: 500k-1M**) and scale down pitch diameter (d<sub>m</sub>: 31.0 mm &rarr; 18.0 mm &rarr; 9.5 mm &rarr; 5.5 mm) and ball diameter (5.5 mm &rarr; 3.2 mm &rarr; 1.8 mm &rarr; 1.1 mm) to bound speed factor (n &middot; d<sub>m</sub>) and centrifugal ball force (F<sub>c</sub>).
* **Step 2 - Low-Inertia, Low-CTE Material Stack:** Pair Si<sub>3</sub>N<sub>4</sub> balls with functionally graded TiC rings and polyimide cages to reduce centrifugal inertia and thermal expansion mismatch.
* **Step 3 - Shift to Solid Nano/Micro-Nano Granules With Size-Exclusion Retention:** Replace liquid/grease lubrication with a fluidized solid granule bed contained by size-exclusion packing/retention gaps (d<sub>p</sub> / g<sub>gap</sub> &gt; 1), avoiding liquid oil-bleed leakage and external oil-mist plumbing.
* **Step 4 - R1 Customization & Fill-Fraction / Tolerance Control:** Tailor R1 granule sizing, keep fill fraction moderate (~18%-20%) to prevent low-speed jamming, and tighten particle and gap tolerances (e.g., ~10% CV) to cut gap-escape tail failures.
* **Step 5 - Micro-to-Nano Transitional Sizing (2.5 - 4.0 &mu;m):** Evaluate transitional micro-to-nano particles (such as **4.0 &mu;m** with a **1.15 &mu;m** gap, or **2.5 &mu;m** with a **0.75 &mu;m** gap) to balance practical particle production, low air-gap volume slip-out (&le; 10% gate at P95), low inter-particle friction (&mu;<sub>pp</sub>), and conductive heat channelization (k<sub>chan</sub>).
* **Step 6 - Coupled Reality-Check Physics Verification:** Test all four regimes using Monte Carlo simulations coupling ball orbital kinematics, centrifugal loads, particle breakage/fines, air-gap volume slip-out, two-node thermal estimation with windage drag, and radial clearance closure.

## Regime Summary Table

| Regime | RPM Span | Pitch Dia. d<sub>m</sub> (mm) | Ball Dia. (mm) | Max n &middot; d<sub>m</sub> (M mm&middot;rpm) | Temp Cap (&deg;C) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **R1_15k_60k** | 15,000 - 60,000 | 31.0 | 5.5 | 1.86 | 160.0 |
| **R2_60k_250k** | 60,000 - 250,000 | 18.0 | 3.2 | 4.50 | 185.0 |
| **R3a_250k_500k** | 250,000 - 500,000 | 9.5 | 1.8 | 4.75 | 210.0 |
| **R3b_500k_1M** | 500,000 - 1,000,000 | 5.5 | 1.1 | 5.50 | 240.0 |

![Development Tutoring: Solid Granular Tribology Spectrum (15,000 - 1,000,000 RPM)](images/development_tutoring_regimes.png)

## Repository Files

* `README.md` - Case studies, challenges, mitigation steps, regime table, and scope.
* `development_tutoring_regimes.png` - Visual development diagram across R1-R3b regimes (15,000 - 1,000,000 RPM) and granular retention physics.
* `simulation_suite.py` - Python Monte Carlo simulation script for Google Colab or CLI runs.
* `CITATION.cff` - Citation metadata file for GitHub and Zenodo indexing.
* `References.md` - Intellectual property and citation notice.
* `LICENSE` - Apache-2.0 license.

## Scope & Limitations

All performance figures in this repository are **physics-based simulation results and sensitivity sweeps**, not physical spin-rig or tribometer hardware test measurements. Real-world deployment would still require physical prototyping and validation of micro-gap machining, particle classification, triboelectric/charging effects, multi-hour wear debris evolution, and housing heat-sink coupling.

## Author, Contribution & Badges

* **Lead Author / Principal Investigator / Sole Inventor:** Abhishek Singh
* **Copyright:** Copyright &copy; 2026 Abhishek Singh | UIDAI: 9414 9122 9013  
* **Contact:** abhishek1033@gmail.com | abhishek.s@live.in
* **Identifiers:** [ORCID: 0009-0004-6913-096X](https://orcid.org/0009-0004-6913-096X) | [GitHub: Abhishek1033ubuntu](https://github.com/Abhishek1033ubuntu)
* **Methodology & Scope Badges:** `Physics-Simulated & Sensitivity-Tested` | `Pre-Hardware / Pre-Publication` | `15,000 - 1,000,000 RPM`
* **AI Collaboration Contribution:** Developed iteratively with **Google Gemini**, which assisted in structuring the multi-regime simulation logic, writing and running Python/Colab Monte Carlo stress-test and sensitivity scripts, generating diagnostic plots, and drafting technical documentation under Abhishek Singh's direction and engineering decisions.
* **Background & Simulation Note:** The author does not specialize in mechanical engineering; concepts around solid lubrication and particle sizing started from intuition and were evaluated through physics-based simulation, with the resulting findings presented in this repository.
