# crimebrasil

Python client for the [Crime Brasil](https://crimebrasil.com.br) public API.

Crime Brasil provides 3M+ geocoded crime records from Brazilian states (RS, MG, RJ and more), updated daily from official SSP sources.

## Installation

```bash
pip install crimebrasil
```

## Quick start

```python
from crimebrasil import CrimeBrasilClient

client = CrimeBrasilClient()

# Crime stats for Porto Alegre, last 12 months
data = client.get_city("rs", "porto-alegre", months=12)

# Neighborhood breakdown
bairros = client.get_neighborhoods("rs", "porto-alegre")

# State overview
rs = client.get_state("rs")
```

## Data coverage

| State | Records | Period |
|-------|---------|--------|
| Rio Grande do Sul | 3M+ | 2022–2025 |
| Minas Gerais | 965K | 2019–2026 |
| Rio de Janeiro | 37K | recent |

Full datasets on [Zenodo](https://zenodo.org/records/19712036) and [Kaggle](https://www.kaggle.com/datasets/valdovaldo/minas-gerais-violent-crime-2019-2026).

## Links

- Platform: [crimebrasil.com.br](https://crimebrasil.com.br)
- Press/API docs: [crimebrasil.com.br/imprensa](https://crimebrasil.com.br/imprensa)
- Dataset DOI: [10.5281/zenodo.19712036](https://doi.org/10.5281/zenodo.19712036)
