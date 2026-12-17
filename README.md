# strain-design

![tests](https://github.com/Obed-Amoah/strain-design/actions/workflows/ci.yml/badge.svg)

A command-line tool for **in-silico microbial strain design**. Given a genome-scale metabolic model and a target product, it ranks gene-overexpression targets and visualizes the growth–production trade-off — turning a model into an actionable engineering shortlist with one command.

Built by **Obed Jackson Amoah** — metabolic engineer (PhD), bridging wet-lab strain engineering and computational design.

## What it does

- **Loads** any SBML genome-scale metabolic model (COBRApy).
- **Runs Flux Balance Analysis** to find the maximum growth rate.
- **Ranks overexpression targets** for a chosen product via an FSEOF-style flux scan — enforce increasing product formation, then find the reactions whose flux rises with it.
- **Exports** the ranked targets as CSV and a **production-envelope figure** (growth vs. product).

## Install

    git clone https://github.com/Obed-Amoah/strain-design.git
    cd strain-design
    conda env create -f environment.yml
    conda activate straindesign
    pip install -e .

## Usage

    straindesign --model data/ecoli_core.xml --product EX_succ_e \
                 --output targets.csv --figure envelope.png

| Flag | Description |
|------|-------------|
| `--model` | Path to an SBML model (`.xml`) |
| `--product` | Exchange reaction ID of the target product (e.g. `EX_succ_e`) |
| `--top` | Number of top targets to print (default 10) |
| `--output` | Save the full ranked targets as CSV |
| `--figure` | Save a production-envelope PNG |

### Example

Ranking succinate (`EX_succ_e`) targets on the *E. coli* core model correctly surfaces the known engineering targets — **PPC** (PEP carboxylase) and **FRD7** (fumarate reductase):

    Model: e_coli_core  (95 reactions, 137 genes)
    Max growth (FBA): 0.874 /h

    Top 10 overexpression targets for EX_succ_e:
     reaction                             name   slope  final_flux
         CO2t         CO2 transporter via diff.  22.98        2.79
         H2Ot         H2O transport via diff.    14.86      -12.60
         FRD7         fumarate reductase         10.85       10.85
          PPC         PEP carboxylase             7.35       11.11
       SUCOAS         succinyl-CoA synthetase     4.96        0.00

The production envelope shows the growth–production trade-off:

![Production envelope](docs/example_envelope.png)

## How it works

- **FSEOF (Flux Scanning with Enforced Objective Flux):** product formation is enforced at increasing levels while biomass is maximized; reactions whose flux rises across the scan are overexpression candidates.
- **Production envelope:** maximum and minimum product flux computed across the feasible range of growth rates.

## Testing

    pytest -v

## Notes

- Transporters can rank high because they carry co-product flux; the biologically meaningful targets are the gene-associated metabolic reactions (PPC, FRD, glyoxylate shunt).
- FBA/FSEOF are stoichiometric predictions — hypotheses for the bench, not guarantees. A ranked target is a starting point for experimental validation.

## Tech

Python · COBRApy · pandas · matplotlib · pytest
