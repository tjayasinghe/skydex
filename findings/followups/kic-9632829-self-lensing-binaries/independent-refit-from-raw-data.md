---
parent: kic-9632829-self-lensing-binaries
id: independent-refit-from-raw-data
title: "Independent refit from raw data supports KIC 9632829 and two of the other three stars; KIC 4751561 stays in doubt"
kind: follow-up
author: Tharindu Jayasinghe (@tjayasinghe)
date: 2026-12-27
summary: "New code finds the 20.77-day period blindly in Kepler, in Gaia positions and in Gaia spectra. The companion is 1.25 ± 0.09 Msun, as in the entry. Gaia-only orbits also match the pulses of KIC 5015667 and 2161250. KIC 4751561 fits poorly."
reproduce:
  command: python3 findings/followups/kic-9632829-self-lensing-binaries/code/independent-refit-from-raw-data/audit.py
  files:
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/independent-refit-from-raw-data/audit.py
      label: Downloads the public data and runs every test
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/independent-refit-from-raw-data/audit_results.json
      label: All measured values and the plotted curves
    - path: findings/followups/kic-9632829-self-lensing-binaries/code/independent-refit-from-raw-data/make_figure.py
      label: Draws the figure from audit_results.json
  data_inputs: "Kepler DR25 light curves and target pixels (MAST); Gaia DR4 epoch astrometry, epoch velocities and RVS epoch spectra, and Gaia DR3 RVS spectra as templates (ESA). All public, about 60 MB. The entry's Zenodo files were not used."
images:
  figure: findings/followups/kic-9632829-self-lensing-binaries/assets/independent-refit-from-raw-data/figure.webp
  figure_caption: "(a) Kepler pulse of KIC 9632829, folded. (b) Blind period searches in three independent data sets. (c) Companion mass from each measurement (thick 68%, thin 95%); the band is the entry's 1.22 ± 0.10. (d) Orbits of the other three stars from Gaia alone, without the pulse. Lensing needs an edge-on orbit that is aligned on the pulse date."
evidence:
  - label: Period of KIC 9632829, blind searches
    value: "Kepler 20.766 d (S/N 12.1, control 6.1), Gaia positions 20.76 d, Gaia spectra 20.74 d"
  - label: Pulse
    value: "231 ppm, 5.0 h wide at half height, 208-242 ppm in each of the four Kepler seasons"
  - label: Gaia orbit
    value: "wobble 0.118 ± 0.019 mas, velocity semi-amplitude 64 ± 6 km/s"
  - label: Companion mass
    value: "1.25 ± 0.09 Msun from all data (95%: 1.09-1.43); 7% chance of more than 1.38"
  - label: KIC 5015667 and KIC 2161250
    value: "Gaia-only alignment 36 ± 41 d and 34 ± 74 d before the pulse, tilt from edge-on 2.6 ± 2.2° and 4.4 ± 3.6°"
  - label: KIC 4751561
    value: "Gaia-only alignment 63 ± 33 d after the pulse, tilt 7.3 ± 2.4°; an edge-on circular orbit at the pulse costs Δχ² = 14"
---

## Findings
All numbers come from new code run on the public data. The entry's code, note and posterior files were not used.

- **KIC 9632829 holds up in Kepler.** A blind search for brightenings gives 20.766 d. The pulse appears in all four seasons and in all 17 quarters. The star falls on a different detector each season, so crosstalk from an eclipsing star, which has produced inverted eclipses in other Kepler targets ([Kawahara et al. 2018](https://arxiv.org/abs/1801.07874)), is very unlikely. The extra light lies 0.6 ± 0.3″ from the star, and the nearest Gaia neighbour is 13″ away.
- **Gaia agrees twice.** With the period and phase fixed by Kepler, the wobble is 0.118 ± 0.019 mas; 1 of 20,000 random ephemerides does as well. Stacking the 45 epoch spectra gives a semi-amplitude of 64 ± 6 km/s (entry: 59 ± 6), and none of 3,000 shuffles of the dates reaches the same gain. The wobble has no out-of-phase part (0.013 ± 0.017 and 0.005 ± 0.018 mas), as expected for an edge-on orbit.
- **It is not a heartbeat star.** Those also brighten once per orbit. Here the pulse has a flat top and edges of about 0.7 h, and it comes when the companion is in front.
- **Mass.** The combined value is 1.25 ± 0.09 Msun, for a 1.00 ± 0.08 Msun star at 1.37 kpc. A massive white dwarf is the natural reading: Gaia has already found probable ones above 1.2 Msun in near-circular orbits of 18 to 49 d ([Yamaguchi et al. 2024](https://arxiv.org/abs/2309.15905)). There is no dip when the companion is behind the star (1 ± 14 ppm), so a white dwarf must be cooler than about 7,200 K. A light neutron star is not excluded.
- **Two loose ends.** The Gaia wobble alone would give 2.7 (+0.8 −0.7) Msun, 2.1σ above what the pulse and velocities predict. Odd passes are brighter than even ones (264 ± 18 against 185 ± 17 ppm, 2.7σ after allowing for the scatter outside the pulse). Lensing explains neither. Both could be chance.
- **KIC 5015667 and KIC 2161250 are consistent with lensing.** Fitted without the pulse, their Gaia orbits are close to edge-on and aligned near the pulse dates. The companions are 0.56 ± 0.05 and 0.48 ± 0.06 Msun. They predict pulses of about 4,000 and 1,500 ppm; I measure 4,810 ± 220 and 1,670 ± 160 ppm. In both cases the extra light stays on the star. Each still has only one pulse.
- **KIC 4751561 is the weak one, as the entry says.** Its Gaia orbit is neither clearly edge-on nor aligned at the pulse. The pulse also looks higher than stated: the excess is at least about 5,700 ppm of the star's own light, against 4,990 ± 340 in the entry. It is not the passing object suggested by [Griest et al. 2014](https://arxiv.org/abs/1307.5798), because the extra light moved by less than about 2″ in 8 h.
- **Novelty.** I found no earlier identification of the four stars in arXiv and web searches, or in the DR4 self-lensing papers ([Kawahara et al.](https://arxiv.org/abs/2612.16695), [Rowan](https://arxiv.org/abs/2612.19298)). SIMBAD was not checked. If confirmed, KIC 9632829 would have the shortest period and the heaviest lens of the published self-lensing binaries; TIC 382044802 now holds both, with 21.7 d and 1.04 Msun.
- **What would settle it.** Two spectra, near 27 January and 6 February 2027, should differ by about 114 km/s.

AI use: Claude (Anthropic) did the analysis, wrote the code and drafted this text.
