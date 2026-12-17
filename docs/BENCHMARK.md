# Catalog scale trial

Run on standard GitHub-hosted Ubuntu for issue #7. The job writes deterministic synthetic records to temporary storage, cycling through the market's real metadata shapes. Synthetic IDs and dependency chains never enter the library. No model copies are created.

The job reports median results over five fresh Python processes per size. Load time includes file reading and JSON decoding. A fresh process does not flush the operating system's disk cache. Peak RSS includes interpreter memory. Search uses the production CLI to match only the final record, including process startup and catalog parsing. Resolution uses the production dependency walker on a ten-record chain. Payload bytes sum the selected GLBs before compression and exclude the manifest.

These are observations on a shared runner, not guarantees. Measure representative collections again before choosing a database. Use the issue for observed values and decisions.
