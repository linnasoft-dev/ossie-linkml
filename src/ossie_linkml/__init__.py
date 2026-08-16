"""ossie-linkml.

A LinkML metamodel for the Apache Ossie core metadata specification
"""

try:
    from ossie_linkml._version import __version__, __version_tuple__
except ImportError:  # pragma: no cover
    __version__ = "0.0.0"
    __version_tuple__ = (0, 0, 0)
