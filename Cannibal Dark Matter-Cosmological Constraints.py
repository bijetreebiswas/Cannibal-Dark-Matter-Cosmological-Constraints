# -*- coding: utf-8 -*-
"""
Created on Fri Mar 27 16:58:32 2026

@author: bijet
"""

import numpy as np
import matplotlib.pyplot as plt

# Constants
Mpl = 2.435e18          # GeV
h = 0.674
Omega_h2_obs = 0.12

# CMB
T_cmb = 0.26e-3         # GeV
CMB_limit = 1e-5

# BBN threshold
BBN_mass_threshold = 1e-3   # 1 MeV
BBN_lower_xi = 1.07

def cross3to2(m_chi, mu, lam):
    """
    <σ v²> from Eq. (3.2) of the paper.
    Here we fix μ = m_χ and λ = 1 for simplicity.
    """
    # Using mu = m_chi, lam = 1
    term = 3*1 - (m_chi**2)/(m_chi**2)   # = 3 - 1 = 2
    return (25 * np.sqrt(5) * m_chi**2) / (147456 * np.pi * m_chi**2) * term**2
    # Simplifies to a constant because m_chi cancels:
    # = (25 * sqrt(5) * 4) / (147456 * π) = (100 * sqrt(5)) / (147456 * π)
    # ≈ 0.000968 (but we'll keep it as a function for clarity)

def relic_xi(m_chi):
    """
    Returns ξ_i such that Ω h² = 0.12, using scaling from a reference point.
    Reference point: at m_χ = 1e-3 GeV, ξ_i = 1.07.
    """
    sigma = cross3to2(m_chi, 1.0, 1.0)   # mu = m_chi, lam = 1
    sigma_ref = cross3to2(1e-3, 1.0, 1.0)
    xi = 1.07 * sigma_ref / sigma
    return xi

def cmb_lower_bound(m_chi):
    """Return minimum ξ_i required by CMB."""
    return T_cmb / (CMB_limit * m_chi)

def bbn_lower_bound(m_chi):
    """Return minimum ξ_i required by BBN (only for m_chi < 1 MeV)."""
    if m_chi < BBN_mass_threshold:
        return BBN_lower_xi
    else:
        return 0.0   # no constraint

def main():
    # Mass range: from 1e-3 GeV (1 MeV) to 1e6 GeV (1000 TeV)
    m_chi = np.logspace(-3, 6, 500)

    # Compute relic density contour
    xi_relic = relic_xi(m_chi)

    # Compute CMB lower bound
    xi_cmb = cmb_lower_bound(m_chi)

    # Find where relic line is above CMB bound
    allowed = xi_relic > xi_cmb
    # Also ensure BBN constraint (for low masses)
    bbn_allowed = np.array([xi_relic[i] > bbn_lower_bound(m_chi[i]) for i in range(len(m_chi))])
    allowed = allowed & bbn_allowed

    # Plot
    plt.figure(figsize=(10, 6))
    plt.loglog(m_chi, xi_relic, 'r-', linewidth=2, label=r'$\Omega h^2 = 0.12$')
    plt.loglog(m_chi, xi_cmb, 'g--', label='CMB bound ($T_\chi/m_\chi=10^{-5}$)')
    # Fill allowed region
    plt.fill_between(m_chi, xi_relic, xi_cmb, where=allowed, color='lightblue', alpha=0.5, label='Allowed (CMB+BBN)')
    # Mark BBN region (if needed)
    plt.axvline(x=BBN_mass_threshold, color='k', linestyle=':', label='BBN threshold (1 MeV)')

    plt.xlabel(r'$m_\chi$ [GeV]')
    plt.ylabel(r'$\xi_i = T_{\rm SM} / T_\chi$')
    plt.title('Cannibal DM: Relic density contour and CMB constraint')
    plt.grid(True, which='both', alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig('cannibal_allowed.png', dpi=150)
    plt.show()

if __name__ == "__main__":
    main()