# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

<!--
Template
## [{version}] - {year-month-day}

### Added
### Changed
### Deprecated
### Removed
### Fixed
### Security
-->

## [1.0.0] - 2027-01-01
### Added
- Support for self-hosted Umami, with a selector between the self-hosted instance and Umami Cloud
- Time range selector: today, yesterday, the last 7 days (default) and the last 30 days
- "Refresh" button, which loads the data of the selected instance and time range again
- Readable messages when the API key is rejected or Umami does not answer, instead of a crash
- Additional licence terms (attribution, name) in `NOTICE`
- `TO-DO.md`, changelog and code owners templates

### Changed
- Licence changed from GPL-3.0-or-later to AGPL-3.0-or-later
- `.env` holds an address and a key per instance: `API_ENDPOINT_URL` and `API_ENDPOINT_KEY` are replaced by `API_ENDPOINT_URL_SELFHOSTED`, `API_ENDPOINT_KEY_SELFHOSTED`, `API_ENDPOINT_URL_CLOUD` and `API_ENDPOINT_KEY_CLOUD`
- API keys are sent as a Bearer token, which Umami documents for both kinds of instances
- Colours follow the author's websites, and charts show the first 10 paths as horizontal bars with their values
- Debug output is off by default (`DEBUG` in `.env`)
- Links point to the 'a-mcorp' organisation on GitHub
- Repository layout, `README.md`, pull request template and AppImage metadata follow 'A-Python-Template' 1.1.0

### Fixed
- "Next" and "Previous" buttons switch pages in the direction they name
- Code owners and the default pull request template are placed where GitHub reads them
- AppImage desktop entry carries the name its metadata refers to
- AppImage screenshot of the prototype, moved from `README.md` to `docs/Prototype.md`

## [0.2.0] - 2026-06-07
_Prototype, written by hand without an assistant._

### Added
- AppImage build workflow
- - including the necessary AppDir files
- Project's .svg icon
- AppImage build guide and example screenshots
- Keywords and classifiers in the package metadata

### Changed
- Shorter pull request template

### Fixed
- Installation paths in `README.md`

## [0.1.0] - 2026-06-06
_Prototype, written by hand without an assistant._

### Added
- Website data pulling
- Basic metrics support with plotting
- Qt based GUI prototype
- Configuration through an `.env` file
