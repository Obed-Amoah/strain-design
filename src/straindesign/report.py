"""Reporting: production-envelope figure."""
import matplotlib
matplotlib.use("Agg")  # headless backend, so it saves without a display
import matplotlib.pyplot as plt
from cobra.flux_analysis import production_envelope


def save_production_envelope(model, product_id, path, points=20):
    """Compute and save a growth-vs-product production-envelope figure."""
    biomass_id = [r.id for r in model.reactions if r.objective_coefficient != 0][0]
    env = production_envelope(model, [biomass_id], objective=product_id, points=points)

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(env[biomass_id], env["flux_maximum"], "-", color="#157A6B", label="max product")
    ax.plot(env[biomass_id], env["flux_minimum"], "--", color="#B0442F", label="min product")
    ax.fill_between(env[biomass_id], env["flux_minimum"], env["flux_maximum"],
                    color="#157A6B", alpha=0.12)
    ax.set_xlabel("growth rate (1/h)")
    ax.set_ylabel(f"{product_id} flux (mmol/gDW/h)")
    ax.set_title(f"Production envelope: {product_id}")
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
