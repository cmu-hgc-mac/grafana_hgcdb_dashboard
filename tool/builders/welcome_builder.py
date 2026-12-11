import copy
import os

import yaml

from tool.helper import *
from tool.builders.general_info_builder import GeneralInfoBuilder

"""
This file defines the class for building the "Welcome" dashboard in Grafana.
    - A landing page that links to every dashboard, grouped by Grafana folder.
    - The links are read from `config_folders/*.yaml`, so a new dashboard added
      to a config file shows up here after the next run, with no change needed here.
"""

WELCOME_TITLE = "Welcome"

# config file (folder) -> section title, in the order the sections are shown.
# `General.yaml` dashboards are not inside a Grafana folder (they sit at the root).
# Config files not listed here are appended at the end, using their file name.
SECTION_TITLES = {
    "General": "General Info",
    "Components_Inventory": "Components Inventory",
    "Modules_Assembly_and_Inventory": "Modules Assembly and Inventory",
    "Modules_QC_Summary": "Module QC",
    "MMTS": "MMTS",
    "Environment_Monitoring": "Environment Monitoring",
}

# Dashboards listed under a different section than the folder they live in:
# dashboard title -> config file (section) to list it under.
SECTION_OVERRIDES = {
    "Components Look-up Form": "Components_Inventory",
}

# Module Assembly Trends panels that are not shown on the Welcome page
EXCLUDED_PANELS = ["Count for bad cells"]

# Links from the Welcome page open in kiosk mode, keeping the filters, time picker and links visible
KIOSK_QUERY = "kiosk&_dash.hideVariables=false&_dash.hideTimePicker=false&_dash.hideLinks=false"

COLUMNS = 3             # sections are laid out in this many columns
GRID_WIDTH = 24         # Grafana grid width
HEADER_HEIGHT = 2


class WelcomeBuilder:
    def __init__(self, datasource_uid=None, timezone=None):
        self.datasource_uid = datasource_uid
        self.timezone = timezone or TIME_ZONE
        self.dashboard_uid = create_uid(WELCOME_TITLE)

    def get_sections(self) -> list:
        """Return [(section_title, [(dashboard_title, dashboard_uid), ...]), ...]."""
        config_names = sorted(
            os.path.splitext(f)[0] for f in os.listdir(CONFIG_FOLDER_PATH) if f.endswith(".yaml")
        )
        ordered = [n for n in SECTION_TITLES if n in config_names]
        ordered += [n for n in config_names if n not in SECTION_TITLES]

        links_by_section = {name: [] for name in ordered}
        for name in ordered:
            with open(os.path.join(CONFIG_FOLDER_PATH, f"{name}.yaml"), mode="r") as file:
                dashboards = (yaml.safe_load(file) or {}).get("dashboards") or []

            for d in dashboards:
                if d.get("title") and d["title"] != WELCOME_TITLE:
                    target = SECTION_OVERRIDES.get(d["title"], name)
                    links_by_section.setdefault(target, []).append((d["title"], create_uid(d["title"])))

        sections = []
        for name in ordered:
            if links_by_section[name]:
                title = SECTION_TITLES.get(name, name.replace("_", " "))
                sections.append((title, links_by_section[name]))
        return sections

    def generate_dashboard_json(self) -> dict:
        panels = [
            {
                "type": "text",
                "title": "",
                "gridPos": {"h": HEADER_HEIGHT, "w": GRID_WIDTH, "x": 0, "y": 0},
                "options": {
                    "mode": "markdown",
                    "content": "<h1 style=\"text-align: center;\">Welcome to the HGCDB MAC Dashboards</h1>",
                },
            }
        ]

        # Every section panel gets the same size (tall enough for the longest list),
        # laid out left to right, COLUMNS per row.
        sections = self.get_sections()
        col_width = GRID_WIDTH // COLUMNS
        height = max((len(links) for _, links in sections), default=1)
        for i, (title, links) in enumerate(sections):
            row, col = divmod(i, COLUMNS)
            content = "\n".join(f"- [{t}](/d/{uid}?{KIOSK_QUERY})" for t, uid in links)
            panels.append({
                "id": i + 2,
                "type": "text",
                "title": title,
                "gridPos": {"h": height, "w": col_width, "x": col * col_width, "y": HEADER_HEIGHT + row * height},
                "options": {"mode": "markdown", "content": content},
            })

        panels[0]["id"] = 1

        # Show everything from the Module Assembly Trends dashboard below the sections:
        # all its panels (shifted down) and all its dashboard variables (hidden ones stay hidden).
        general = GeneralInfoBuilder(self.datasource_uid, self.timezone).generate_dashboard_json()
        base_y = HEADER_HEIGHT + ((len(sections) + COLUMNS - 1) // COLUMNS) * height
        # also skip the empty spacer panel sitting directly above an excluded panel
        excluded_tops = [p["gridPos"]["y"] for p in general["panels"] if p.get("title") in EXCLUDED_PANELS]
        for general_panel in general["panels"]:
            is_spacer = (
                general_panel["type"] == "text"
                and not general_panel.get("title")
                and not general_panel["options"].get("content")
            )
            if general_panel.get("title") in EXCLUDED_PANELS or (
                is_spacer and general_panel["gridPos"]["y"] + general_panel["gridPos"]["h"] in excluded_tops
            ):
                continue
            panel = copy.deepcopy(general_panel)
            panel["id"] = len(panels) + 1
            panel["gridPos"] = {**panel["gridPos"], "y": panel["gridPos"]["y"] + base_y}
            panels.append(panel)

        variables = general["templating"]["list"]

        return {
            "annotations": {"list": []},
            "editable": True,
            "fiscalYearStartMonth": 0,
            "graphTooltip": 0,
            "id": None,
            "links": [],
            "panels": panels,
            "refresh": "",
            "schemaVersion": 39,
            "tags": [],
            "templating": {"list": variables},
            "time": general["time"],
            "timepicker": {},
            "timezone": "browser",
            "title": WELCOME_TITLE,
            "uid": self.dashboard_uid,
            "version": 1,
        }
