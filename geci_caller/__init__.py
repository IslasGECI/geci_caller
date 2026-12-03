"""A template Python module"""

from importlib.metadata import version as metadata_version

__version__ = metadata_version("geci-caller")

from .cli import *  # noqa
