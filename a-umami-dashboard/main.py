# ================================
# Name: 'a-umami-dashboard'/a-umami-dashboard/main.py
# Source: https://github.com/a-mcorp/a-umami-dashboard
# SPDX-License-Identifier: AGPL-3.0-or-later
# Year: 2026
# Comments: No LLMs were used for the prototypes (<1.0.0). Version 1.0.0 has been slightly refactored using an LLM assistant.
# I originally wrote this prototype on the night of the 5th of June as a simple dashboard 'concept' and then ran out of energy and tea.
# Apparently the original version stopped working, because Umami Cloud's API now requires a Pro plan. Guess why the self-hosted option was added :)
# This was my AppImage playground project, where I built my first (?) AppImage by hand.
#
# Quick references:
# https://docs.umami.is/docs/cloud/api-key
# https://docs.umami.is/docs/api/authentication
# https://stackoverflow.com/questions/24518944/try-except-when-using-python-requests-module # exception handling of 'requests' as proposed by the library maintainer
# ================================

from collections.abc import Callable
from datetime import date, datetime, timedelta
from typing import Any

import matplotlib
import requests
from environs import env

matplotlib.use("qtagg")

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

# Hardcoded time spans
LAST_30D = (
    int(
        datetime(
            (date.today() - timedelta(days=30)).year,
            (date.today() - timedelta(days=30)).month,
            (date.today() - timedelta(days=30)).day,
        ).timestamp()
        * 1000
    ),
    int(
        datetime(date.today().year, date.today().month, date.today().day).timestamp()
        * 1000
    )
    - 1,
)
LAST_7D = (
    int(
        datetime(
            (date.today() - timedelta(days=7)).year,
            (date.today() - timedelta(days=7)).month,
            (date.today() - timedelta(days=7)).day,
        ).timestamp()
        * 1000
    ),
    int(
        datetime(date.today().year, date.today().month, date.today().day).timestamp()
        * 1000
    )
    - 1,
)
LAST_24H = (
    int(
        datetime(
            (date.today() - timedelta(days=1)).year,
            (date.today() - timedelta(days=1)).month,
            (date.today() - timedelta(days=1)).day,
        ).timestamp()
        * 1000
    ),
    int(
        datetime(date.today().year, date.today().month, date.today().day).timestamp()
        * 1000
    )
    - 1,
)
TODAY = (
    int(
        datetime(date.today().year, date.today().month, date.today().day).timestamp()
        * 1000
    ),
    int(
        datetime(
            (date.today() + timedelta(days=1)).year,
            (date.today() + timedelta(days=1)).month,
            (date.today() + timedelta(days=1)).day,
        ).timestamp()
        * 1000
    )
    - 1,
)

# Selectable time ranges, the first one is the default
TIME_RANGES = {
    "Last 7 days": LAST_7D,
    "Last 30 days": LAST_30D,
    "Yesterday": LAST_24H,
    "Today": TODAY,
}

# Umami instances: the suffix of their names in '.env' and the route of their API
INSTANCES = {
    "Self-hosted": ("SELFHOSTED", "/api"),
    "Umami Cloud": ("CLOUD", "/v1"),
}

# Colours of my websites
COLOUR_PAGE = "#c6c2b6"
COLOUR_PANEL = "#d9d5ca"
COLOUR_LINE = "#a39c8f"
COLOUR_TEXT = "#2e211b"
COLOUR_ACCENT = "#491e3c"
COLOUR_ACCENT_TEXT = "#ece2cc"

STYLE_SHEET = f"""
    QWidget {{ background: {COLOUR_PAGE}; color: {COLOUR_TEXT}; font-size: 14px; }}
    QStackedWidget, QStackedWidget QWidget {{ background: {COLOUR_PANEL}; }}
    QPushButton, QComboBox {{
        background: {COLOUR_PANEL};
        border: 2px solid {COLOUR_TEXT};
        border-radius: 10px;
        padding: 6px 16px;
    }}
    QPushButton:hover {{ background: {COLOUR_ACCENT}; color: {COLOUR_ACCENT_TEXT}; }}
    QComboBox QAbstractItemView {{
        selection-background-color: {COLOUR_ACCENT};
        selection-color: {COLOUR_ACCENT_TEXT};
    }}
"""

BARS_LIMIT = 10
REQUEST_TIMEOUT = 10  # seconds

env.read_env()
DEBUG = env.bool("DEBUG", default=False)


class ApiError(Exception):
    """
    Failed request, with a message to display
    """


def instances_get() -> dict[str, tuple[str, dict]]:  # Name: (API endpoint, headers)
    """
    Read the instances with both an address and a key
    """
    instances = {}
    for name, (suffix, api_route) in INSTANCES.items():
        url = env.str(f"API_ENDPOINT_URL_{suffix}", default="").rstrip("/")
        key = env.str(f"API_ENDPOINT_KEY_{suffix}", default="")
        if url and key:
            headers = {"Accept": "application/json", "Authorization": f"Bearer {key}"}
            instances[name] = (f"{url}{api_route}", headers)
    return instances


def response_get(url: str, request_headers: dict, parameters: dict) -> Any:
    """
    Send REST API request
    """
    if DEBUG:
        print(f"response_get|Sent request: {url} {parameters}")
    try:
        response = requests.get(
            url, headers=request_headers, params=parameters, timeout=REQUEST_TIMEOUT
        )
        if response.status_code in (401, 403):
            raise ApiError(
                f"Umami rejected the API key ({response.status_code}).\n"
                "It may be wrong or expired. Umami Cloud requires a Pro plan for its API."
            )
        response.raise_for_status()
        json_response = response.json()
    except requests.exceptions.RequestException as e:
        # Auto-generated: The library's own message may contain the API key, so only its type is shown.
        raise ApiError(
            f"No valid answer from Umami ({type(e).__name__}).\n"
            "Check the address in '.env' and the network."
        ) from e
    if DEBUG:
        print(f"response_get|Response: {json_response}")
    return json_response


def websites_get(
    api_endpoint: str, api_route: str, request_headers: dict
) -> list[tuple]:  # ID, name, domain
    """
    Send REST API request for all list of pages
    """
    json_response = response_get(
        f"{api_endpoint}{api_route}", request_headers, {"pageSize": 100}
    )
    return [
        (site["id"], site["name"], site["domain"]) for site in json_response["data"]
    ]


def website_metrics_get(
    api_endpoint: str,
    api_route: str,
    metric_type: str,
    time: tuple,
    request_headers: dict,
) -> tuple[list, str]:  # Metrics value, Metrics type
    """
    Send REST API request for page metrics
    """
    json_response = response_get(
        f"{api_endpoint}{api_route}",
        request_headers,
        {"type": metric_type, "startAt": time[0], "endAt": time[1]},
    )
    return (json_response, metric_type)


def page_switch(widget: QStackedWidget, offset: int, modulo_space: int) -> None:
    """
    Switch stack layout elements
    """
    index = (widget.currentIndex() + offset) % modulo_space
    widget.setCurrentIndex(index)


def message_build(text: str) -> QWidget:
    """
    Build a page with a message only
    """
    label = QLabel(text)
    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    return label


def page_build(page: tuple, metrics: tuple[list, str]) -> QWidget:
    """
    Build page layouts
    """
    widget_page = QWidget()
    layout_page = QVBoxLayout(widget_page)  # Page layout
    site_id, site_name, site_domain = page
    json_website_metrics, metric_type = metrics
    items = sorted(json_website_metrics, key=lambda item: item["y"], reverse=True)
    items = items[:BARS_LIMIT]
    metric = [str(item["x"]) for item in items]
    metric = [name if len(name) <= 40 else f"{name[:39]}…" for name in metric]
    values = [item["y"] for item in items]
    figure = Figure(figsize=(10, 5), layout="constrained", facecolor=COLOUR_PANEL)
    axes = figure.subplots()
    axes.set_facecolor(COLOUR_PANEL)
    bars = axes.barh(range(len(items)), values, height=0.55, color=COLOUR_ACCENT)
    axes.bar_label(bars, padding=6, color=COLOUR_TEXT)
    axes.yaxis.set_ticks(list(range(len(items))), labels=metric)
    axes.set_ylim(BARS_LIMIT - 0.5, -0.5)  # Same thickness for any number of bars
    axes.tick_params(axis="y", length=0, labelcolor=COLOUR_TEXT)
    axes.xaxis.set_visible(False)
    for side in ("top", "right", "bottom"):
        axes.spines[side].set_visible(False)
    axes.spines["left"].set_color(COLOUR_LINE)
    title = site_name if site_name == site_domain else f"{site_name} ({site_domain})"
    figure.suptitle(
        f"{title} - {metric_type if items else 'no data'}", color=COLOUR_TEXT
    )
    layout_page.addWidget(FigureCanvas(figure))
    return widget_page


def pages_build(
    widget: QStackedWidget,
    instance: tuple[str, dict],
    time: tuple,
    lambda_call: Callable,
) -> None:
    """
    Build all pages of an instance, then replace the ones on display
    """
    index_current = max(widget.currentIndex(), 0)
    api_endpoint, headers = instance
    try:
        widget_pages = [
            page_build(page, lambda_call(api_endpoint, headers, page[0], time))
            for page in websites_get(api_endpoint, "/websites", headers)
        ] or [message_build("There are no websites in this Umami instance.")]
    except ApiError as e:
        widget_pages = [message_build(str(e))]
    while (widget_page_old := widget.widget(0)) is not None:
        widget.removeWidget(widget_page_old)
        widget_page_old.deleteLater()
    for widget_page in widget_pages:
        widget.addWidget(widget_page)
    widget.setCurrentIndex(min(index_current, len(widget_pages) - 1))


def window_build(
    instances: dict[str, tuple[str, dict]], lambda_call: Callable
) -> QWidget:
    """
    Build main window
    """
    widget_stack = QStackedWidget()  # Shared page layout
    combo_instance = QComboBox()
    combo_instance.addItems(list(instances))
    combo_time = QComboBox()
    combo_time.addItems(list(TIME_RANGES))
    button_refresh = QPushButton("Refresh")

    def pages_update() -> None:
        instance = instances[combo_instance.currentText()]
        time = TIME_RANGES[combo_time.currentText()]
        pages_build(widget_stack, instance, time, lambda_call)

    if instances:
        combo_instance.currentTextChanged.connect(pages_update)
        combo_time.currentTextChanged.connect(pages_update)
        button_refresh.clicked.connect(pages_update)
        pages_update()
    else:
        widget_stack.addWidget(
            message_build("Add an address and an API key to '.env' (see 'env.sample').")
        )
    button_previous = QPushButton("← Previous")
    button_previous.clicked.connect(
        lambda: page_switch(widget_stack, -1, widget_stack.count())
    )
    button_next = QPushButton("Next →")
    button_next.clicked.connect(
        lambda: page_switch(widget_stack, 1, widget_stack.count())
    )

    # Main Window
    widget_main = QWidget()
    widget_main.setStyleSheet(STYLE_SHEET)
    layout_selectors = QHBoxLayout()
    layout_selectors.addWidget(combo_instance, 1)
    layout_selectors.addWidget(combo_time, 1)
    layout_selectors.addWidget(button_refresh)
    layout_buttons = QHBoxLayout()
    layout_buttons.addWidget(button_previous)
    layout_buttons.addWidget(button_next)
    layout_main = QVBoxLayout(widget_main)
    layout_main.addLayout(layout_selectors)
    layout_main.addWidget(widget_stack, 1)
    layout_main.addLayout(layout_buttons)
    return widget_main


if __name__ == "__main__":
    """
    Initialize main window
    """
    # website_metrics_get lambda
    # More metrics (lambdas) can be defined, then passed over to the window builder to build different types of plots.
    # Not implemented
    lambda_metrics_get_path = lambda api_endpoint, headers, site_id, time: (  # noqa: E731
        website_metrics_get(
            api_endpoint, f"/websites/{site_id}/metrics", "path", time, headers
        )
    )
    # Build window
    app = QApplication([])
    matplotlib.rcParams["text.parse_math"] = False
    window = window_build(instances_get(), lambda_metrics_get_path)
    window.setWindowTitle("A Umami dashboard")
    window.resize(1000, 600)
    window.show()
    app.exec()
