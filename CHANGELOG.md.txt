# Changelog

All notable changes to Project Sentinel will be documented in this file.

The format follows a simple version-based release history.

---

# v0.1.0 — Genesis

Release Date: TBD

## Added

- Initial project structure.
- Project documentation.
- Git repository initialized.
- Version tracking established.
- Roadmap planning started.

## Changed

- None

## Removed

- None

## Fixed

- None

---

Future versions will be appended below this section.




## v0.4.8

### Added
- Implemented dynamic GitHub query engine.
- Collector now loads search queries from YAML configuration.
- Added support for multiple search strategies.
- Externalized GitHub result count (`per_query`) into configuration.
- Removed dependency on hardcoded GitHub search terms.

### Result
- Project Sentinel now executes multiple GitHub searches using configuration-driven queries instead of a single hardcoded search.








## v0.4.9

### Added
- Completed the first production-ready GitHub collector.
- Implemented JSON → SentinelNews normalization.
- Added support for collecting multiple configured search queries.
- Collector now returns a unified list of SentinelNews objects.

### Result
- Project Sentinel now produces normalized intelligence objects independent of the source API.
- The collector fully complies with ADR-002 (Standardized Information Contract).