"""Autonomous Computational Physics Research Laboratory (Project Alcubierre)."""

import os

__version__ = "0.1.0"

# MLflow reports usage to its vendor by default. Section 29 allows no such outbound traffic, so this
# overrides the caller's environment. It must run before any dependency is imported.
os.environ["DO_NOT_TRACK"] = "true"
os.environ["MLFLOW_DISABLE_TELEMETRY"] = "true"
