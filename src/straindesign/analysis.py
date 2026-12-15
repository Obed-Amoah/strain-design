"""Flux-based analysis for strain design: FBA and FSEOF target ranking."""
import pandas as pd
import cobra


def run_fba(model: cobra.Model) -> float:
    """Run FBA and return the optimal objective (growth rate)."""
    return model.optimize().objective_value


def rank_targets(model: cobra.Model, product_id: str,
                 n_steps: int = 10, fraction: float = 0.9) -> pd.DataFrame:
    """Rank gene-associated overexpression targets for a product using FSEOF.

    Enforces increasing product formation while maximizing biomass, then ranks
    reactions by how much their flux rises as product flux is pushed up.
    """
    product = model.reactions.get_by_id(product_id)

    # theoretical maximum product flux
    with model:
        model.objective = product
        max_flux = model.slim_optimize()

    # scan enforced product levels, record flux distributions
    profiles = {}
    for i in range(1, n_steps + 1):
        level = fraction * max_flux * i / n_steps
        with model:
            product.lower_bound = level
            sol = model.optimize()
            if sol.status == "optimal":
                profiles[level] = sol.fluxes
    flux_df = pd.DataFrame(profiles)

    # rank reactions whose flux increases with enforced product
    rows = []
    for rxn_id in flux_df.index:
        rxn = model.reactions.get_by_id(rxn_id)
        if not rxn.genes:                       # keep only gene-associated reactions
            continue
        fluxes = flux_df.loc[rxn_id].values
        if abs(fluxes).max() < 1e-6:
            continue
        slope = fluxes[-1] - fluxes[0]
        rows.append((rxn_id, rxn.name, round(slope, 4), round(fluxes[-1], 4)))

    ranked = pd.DataFrame(rows, columns=["reaction", "name", "slope", "final_flux"])
    ranked = ranked[ranked["slope"] > 1e-6].sort_values("slope", ascending=False)
    return ranked.reset_index(drop=True)
