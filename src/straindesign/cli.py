"""Command-line interface for the strain-design pipeline."""
import argparse

from .model_io import load_model, model_summary
from .analysis import run_fba, rank_targets
from .report import save_production_envelope


def main():
    parser = argparse.ArgumentParser(
        description="In-silico strain design: rank overexpression targets for a product."
    )
    parser.add_argument("--model", required=True,
                        help="Path to an SBML genome-scale model (.xml)")
    parser.add_argument("--product", required=True,
                        help="Exchange reaction ID of the target product (e.g. EX_succ_e)")
    parser.add_argument("--top", type=int, default=10,
                        help="Number of top targets to show (default: 10)")
    parser.add_argument("--output",
                        help="Optional path to save the full ranked targets as CSV")
    parser.add_argument("--figure",
                        help="Optional path to save a production-envelope PNG")
    args = parser.parse_args()

    model = load_model(args.model)
    summary = model_summary(model)
    print(f"Model: {summary['id']}  "
          f"({summary['reactions']} reactions, {summary['genes']} genes)")
    print(f"Max growth (FBA): {run_fba(model):.3f} /h\n")

    targets = rank_targets(model, args.product)
    print(f"Top {args.top} overexpression targets for {args.product}:")
    print(targets.head(args.top).to_string(index=False))

    if args.output:
        targets.to_csv(args.output, index=False)
        print(f"\nFull ranked targets ({len(targets)} reactions) saved to {args.output}")

    if args.figure:
        save_production_envelope(model, args.product, args.figure)
        print(f"Production envelope saved to {args.figure}")


if __name__ == "__main__":
    main()
