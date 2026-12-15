"""Loading and basic inspection of genome-scale metabolic models."""
from pathlib import Path
import cobra


def load_model(path: str) -> cobra.Model:
    """Load an SBML genome-scale metabolic model from a file path."""
    model_path = Path(path)
    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found: {model_path}")
    return cobra.io.read_sbml_model(str(model_path))


def model_summary(model: cobra.Model) -> dict:
    """Return a small summary of a model's size."""
    return {
        "id": model.id,
        "reactions": len(model.reactions),
        "metabolites": len(model.metabolites),
        "genes": len(model.genes),
    }
