"""Run a single boundary experiment or the complete collection."""

from . import geometry, information, networks, tensors
from .evolution import evolution


CASES = {
    "r01": geometry.r01, "r02": geometry.r02, "r03": geometry.r03,
    "r04": networks.r04, "r05": networks.r05, "r06": tensors.r06,
    "r07": networks.r07, "r08": information.r08, "r09": information.r09,
    "r10": information.r10,
}


def report(selection="all", large=False):
    if selection not in ("all", "evolution", *CASES):
        raise ValueError(f"Unknown boundary experiment: {selection}")
    if large and selection not in ("all", "r06"):
        raise ValueError("--large applies to r06 or all")
    results = {}
    for name, experiment in CASES.items():
        if selection not in ("all", name):
            continue
        result = experiment(large=large) if name == "r06" else experiment()
        mutation = result["mutation"]
        if mutation["control"] != mutation["oracle"]:
            status = "invalid control"
        elif mutation["mutant"] == mutation["oracle"]:
            status = "survived"
        else:
            status = "detected"
        results[name] = {**result, "mutation_status": status}
    if selection in ("all", "evolution"):
        results["evolution"] = evolution()
    return {"design": "boundary-experiments-v1", "results": results}
