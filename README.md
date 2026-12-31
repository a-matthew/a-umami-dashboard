<sup>This project has been generated using ['A-Python-Template' (APT)](https://github.com/a-mcorp/a-python-template).</sup>

# A Umami Dashboard

## Metadata
<!-- - Author: {author-name}/{author-alias}. -->
- Name: 'a-umami-dashboard' (AUD).
- Purpose: Display (a) Umami dashboard.
- Format: CLI.
- License:
  - This project's license: [GNU Affero General Public License v3.0](LICENSE), with additional terms (attribution, name) in [NOTICE](NOTICE); Copyright © 2026 Mateusz Adamczyk (M.A.)
  - PySide6: [GNU General Public License v3.0](https://www.qt.io/development/qt-framework/qt-licensing)

## Features
<table>
<tr>
<th colspan="2">Features</th>
</tr>
<tr>
<td colspan="2">

- Shows the 10 most visited paths of each website, one page per website.
- Works with self-hosted Umami and with Umami Cloud, with a selector between the two.
- Time ranges: today, yesterday, the last 7 days and the last 30 days.
- Can be built locally as an AppImage, then integrated through the .desktop file.

</td>
</tr>
<tr>
<th>Dashboard (example data)</th>
<th>AppImage</th>
</tr>
<tr>
<td align="center"><img src="docs/metric.png" alt="Dashboard with example data" width="480"></td>
<td align="center"><img src="docs/desktop.png" alt="AppImage in the application launcher" width="250"><br><sub>~300MiB in size is an acceptable sacrifice for running an app with one click of a button</sub></td>
</tr>
</table>

### The Prototype
The original version (0.2.0), running with Umami Cloud in June 2026. This is a prototype I wrote in 2 days just to develop my skills and see how the AppImage building process looks like firsthand.

<img src="docs/appimage.png" alt="The original prototype running as an AppImage" width="800">

## Setup
<table>
<tr>
<th>Dependencies</th>
<th>Usage</th>
</tr>
<tr>
<td valign="top">

  - Version: __3.14__
  - Manager: [__pip__](https://docs.python.org/3/installing/index.html)
  - Toolset:
    - [pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)
    - [venv](https://docs.python.org/3/library/venv.html)
    - [pre-commit](https://github.com/pre-commit/pre-commit) (hooks)
      - [ruff](https://github.com/astral-sh/ruff)
      - [mypy](https://github.com/python/mypy)
    - [python-appimage](https://github.com/niess/python-appimage)

</td>
<td valign="top">

  - project
    - `python a-umami-dashboard/main.py`
      - configured using '.env' file, see Configuration
  - local tests
    - none
  - local CI
    - `pre-commit run --all-files`
      - Files must be first added by `git add` for `pre-commit run` to detect.
      - `pre-commit run` will install a .venv inside `~/.cache/pre-commit/`
  - local CD
    - AppImage deployment
      - See [AppImage/README.md](AppImage/README.md)

</td>
</tr>
</table>

### Installation
<!-- Venv -->
  - Windows
    - `cd "C:\Users\{User}\AppData\Local\Programs\Python\Launcher"`
    - `.\py.exe -3.14 -m venv "{path}/a-umami-dashboard/venv-3.14"` <sub>suggested</sub>
    - everything below
  - Linux
    - `python3.14 -m venv {path}/a-umami-dashboard/venv-3.14` <sub>suggested</sub>
    - everything below
  1. `cd {path}/a-umami-dashboard`
  2. `source venv-3.14/bin/activate`
  3. `pip install --upgrade pip`
  4. `pip install .`
  5. double-check with `which python` (Linux)

### Configuration
Copy `a-umami-dashboard/env.sample` to `a-umami-dashboard/.env`, then fill in one instance or both:

| Instance | Address | API key |
|---|---|---|
| Self-hosted | `API_ENDPOINT_URL_SELFHOSTED` | `API_ENDPOINT_KEY_SELFHOSTED` |
| Umami Cloud | `API_ENDPOINT_URL_CLOUD` | `API_ENDPOINT_KEY_CLOUD` (requires a Pro plan, as of 31.12.2026) |

The address goes without `/api` or `/v1`, as the app adds them itself. An instance without a key is left out of the selector.

### Repository structure
```
.
├── .github
│   ├── CHANGELOG_TEMPLATE         # Template for CHANGELOG.md
│   ├── CODEOWNERS_TEMPLATE        # Template for CODEOWNERS
│   ├── PULL_REQUEST_TEMPLATE      # Additional pull request templates
│   ├── CODEOWNERS                 # Code owners
│   └── pull_request_template.md   # Default pull request template
├── AppImage                       # AppImage recipe and build guide
├── a-umami-dashboard              # Project source code
├── docs                           # Documentation assets
├── .pre-commit-config.yaml        # pre-commit hooks (local CI)
├── CHANGELOG.md                   # Project changelog
├── LICENSE                        # Project license (AGPL-3.0)
├── NOTICE                         # Copyright and additional terms
├── pyproject.toml                 # Project metadata and tool configuration
├── README.md                      # Project documentation
└── TO-DO.md                       # Planned changes
```
