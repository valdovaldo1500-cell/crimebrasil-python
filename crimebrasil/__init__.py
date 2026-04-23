"""
Crime Brasil Python SDK
=======================
Python client for the Crime Brasil API (https://crimebrasil.com.br).
Provides access to 3M+ geocoded crime records from Brazilian states.

Usage::

    from crimebrasil import CrimeBrasilClient

    client = CrimeBrasilClient()
    data = client.get_city("rs", "porto-alegre", months=12)
"""

__version__ = "0.1.0"
__author__ = "Crime Brasil"
__url__ = "https://crimebrasil.com.br"

from .client import CrimeBrasilClient

__all__ = ["CrimeBrasilClient"]
