# Cannibal Dark Matter – Cosmological Constraints

This repository implements a simplified analysis of the paper  
**“Cannibal dark matter decoupled from standard model: cosmological constraints”**  
(A. Ghosh, S. Gope, S. Mukhopadhyay, arXiv:2206.11046).  

We reproduce the allowed parameter space for a scalar dark matter candidate that undergoes $3\chi \to 2\chi$ self‑interactions and interacts only gravitationally with the Standard Model. The relic density is set by these self‑interactions during radiation domination, and we overlay constraints from the Cosmic Microwave Background (CMB) and Big Bang Nucleosynthesis (BBN).

## Code Overview

The script `cannibal_dm.py` does the following:

- Computes the thermally averaged cross section $\langle\sigma v^2\rangle$ for $3\chi\to2\chi$ (Eq. 3.2, with $\mu=m_\chi$, $\lambda=1$).
- Uses a scaling relation to obtain the initial temperature ratio $\xi_i = T_{\mathrm{SM}}/T_\chi$ that yields the observed relic density $\Omega h^2=0.12$ (red line).
- Calculates the CMB lower bound $\xi_i > T_{\mathrm{cmb}}/(10^{-5} m_\chi)$ (green dashed line).
- Enforces the BBN bound $\xi_i > 1.07$ for $m_\chi < 1\ \mathrm{MeV}$ (vertical dotted line).
- Plots the relic density contour, the CMB bound, and fills the region where all constraints are satisfied (light blue).

## Requirements

- Python 3
- `numpy`
- `matplotlib`

## Results
<img width="1425" height="849" alt="image" src="https://github.com/user-attachments/assets/699494cf-601b-45a0-a3c4-b831116695d6" />
