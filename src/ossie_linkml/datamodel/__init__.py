"""Data model package for ossie-linkml."""

from pathlib import Path
from .ossie_linkml import *  # noqa: F403

THIS_PATH = Path(__file__).parent

SCHEMA_DIRECTORY = THIS_PATH.parent / "schema"
MAIN_SCHEMA_PATH = SCHEMA_DIRECTORY / "ossie_linkml.yaml"
