import urllib.request
import json

BASE_URL = "https://crimebrasil.com.br/api"


class CrimeBrasilClient:
    """Client for the Crime Brasil public API."""

    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url.rstrip("/")

    def _get(self, path: str, params: dict = None) -> dict:
        url = f"{self.base_url}{path}"
        if params:
            qs = "&".join(f"{k}={v}" for k, v in params.items())
            url = f"{url}?{qs}"
        with urllib.request.urlopen(url) as resp:
            return json.loads(resp.read())

    def get_city(self, state: str, city: str, **params) -> dict:
        """Return crime statistics for a city.

        Args:
            state: Two-letter state code (e.g. 'rs', 'mg', 'rj')
            city: City slug (e.g. 'porto-alegre', 'belo-horizonte')
            **params: Optional query parameters (months, type, etc.)
        """
        return self._get(f"/city/{state}/{city}", params or None)

    def get_state(self, state: str, **params) -> dict:
        """Return crime statistics for a state."""
        return self._get(f"/state/{state}", params or None)

    def get_neighborhoods(self, state: str, city: str, **params) -> dict:
        """Return neighborhood-level breakdown for a city."""
        return self._get(f"/city/{state}/{city}/bairros", params or None)
