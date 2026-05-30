---
title: "Cook & Yamagishi 1992: Power in Exchange Networks - A Power-Dependence Formulation"
tldr: "Theoretical paper introducing an iterative algorithm for predicting power distributions in negatively connected exchange networks based on Emerson's power-dependence theory. Distinguishes 'non-relations' (removable without effect) from 'latent relations' (rarely used but power-affecting), explaining Markovsky et al.'s 'weak power' phenomenon."
date_created: 2026-05-17
date_modified: 2026-05-17
type: source
tags: [research, social-exchange, networks, power-dependence]
sources: []
original_file: "raw/papers/265.pdf"
explored: false
confidence: high
---

# Cook & Yamagishi 1992: Power in Exchange Networks - A Power-Dependence Formulation

## ソース情報

- **著者**: Karen S. Cook, Toshio Yamagishi ([[yamagishi-toshio]]) — both at University of Washington at the time
- **出版**: *Social Networks*, 14 (1992), 245-265
- **元ファイル**: `raw/papers/265.pdf`

## Method

Theoretical / formal paper. Develops an iterative algorithm to predict power distributions in negatively connected exchange networks based on Emerson's (1962, 1972) power-dependence theory. Tests algorithm predictions against simulation results (XNET from Markovsky et al. 1988, SIMNEG revised from Cook et al. 1983) on nine common network structures.

## Key concepts and findings

- **Equi-dependence principle**: as exchanges proceed, the exchange ratio shifts to a point where both partners depend on each other equally.
- The algorithm finds the R-matrix (profit distribution) at equi-dependence by iterating: R^[k+1]_ij = (P_ij + A^[k]_ij - A^[k]_ji) / 2.
- Distinguishes **non-relations** (removable without affecting power distribution) from **latent relations** (rarely used but still affect power because they provide non-zero alternatives).
- Provides theoretical explanation of Markovsky et al.'s (1991) "weak power" phenomenon: power differences among positions with equal GPI come from non-zero alternatives in seldom-used relations.
- Handles variable profit overlaps and multiple-exchange situations (positively connected networks).

## Connection to existing wiki

Part of the broader Hokkaido / Washington program on social exchange. Less directly connected to the trust / social dilemmas line that dominates the wiki, but provides formal underpinning for understanding why certain partner-choice structures emerge in settings like the rubber/rice market commitment study (Kollock 1994) and Yamagishi's selective play research ([[hayashi-yamagishi-1998-selective-play]]). Related to [[commitment-relationships]] formation under [[social-uncertainty]].

## Limitations

- Pure formal / simulation paper; no human-subject data.
- Algorithm assumes negatively connected networks; positively connected and mixed networks require extensions.
- Does not address the costs of maintaining exchange relations (transaction costs), which the authors acknowledge as a major weakness.
- Comparison with Markovsky et al.'s XNET is friendly competition; the field remains contested.

## Counter-arguments

- Markovsky, Willer & Patton (1988) graph-theoretic approach (GPI) explicitly does not require equi-dependence reasoning.
- Some authors argue power processes depend on negotiation dynamics not captured by equilibrium analysis.

## Data gaps

- Empirical tests with human subjects in networks involving variable profit overlaps.
- Network transformations (relation formation / dissolution) as a function of costs.
- Application to real-world economic and organizational networks.

## OCR verification

OCR via EasyOCR (180 DPI, first 4 pages) matches the reconstruction on title, authors, journal, and the theoretical core:
- Journal: *Social Networks* 14 (1992) 245-265. Confirmed.
- Authors and affiliation: Karen S. Cook and Toshio Yamagishi, both at University of Washington (Department of Sociology). Confirmed; author names listed alphabetically per the OCR footnote.
- Earlier NSF grant SES8519319 acknowledged. Confirmed.
- Power-dependence reasoning extended from dyadic (Emerson 1962, 1964) to network. RMF measure (Cook et al. 1983) and revised CRMF (Cook et al. 1986) reviewed and criticized; new algorithm developed by Yamagishi to predict negatively connected exchange networks. Confirmed verbatim.
- Equi-dependence principle: exchange ratio shifts until both partners depend on each other to the same degree, illustrated with worked numeric example (24-unit profit overlap, A has 10-unit alternative, equi-dependence settles at 17:7). Confirmed verbatim.
- Two propositions of Cook/Emerson power-dependence theory and behavioral (not cognitive) assumption base. Confirmed.

Provenance note (original): conceptual content verified via OCR 2026-05-17. The specific algorithm details (R-matrix iteration formula, distinction between "non-relations" and "latent relations", "weak power" explanation, comparison to Markovsky/Patton/Willer's XNET) appear past page 4 and were not directly verified by OCR; the reconstruction is consistent with the framing established in pages 1-4 but should be cross-checked against the full paper for exact formulations.

