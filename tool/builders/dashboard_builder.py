import html
import os

import json

from tool.helper import *

"""
This file defines the class for building the dashboard json file in Grafana and upload the dashboard.
"""

class DashboardBuilder:
    def __init__(self):
        pass

    def build_dashboard(self, dashboard_title: str, panels: list, template_list: list) -> dict:
        """Generates a Grafana dashboard json file based on the given panels.
        """
        # get dashboard_uid
        dashboard_uid = create_uid(dashboard_title)

        # define the time range
        if "Environment Monitoring" in dashboard_title:
            time_range = "now-24h"
        else:
            time_range = "now-30d"
        
        # generate the dashboard json
        dashboard = {
            "annotations": {
                "list": [
                    {
                        "builtIn": 1,
                        "datasource": {
                            "type": "grafana",
                            "uid": "-- Grafana --"
                        },
                        "enable": True,
                        "hide": True,
                        "iconColor": "rgba(0, 211, 255, 1)",
                        "name": "Annotations & Alerts",
                        "type": "dashboard"
                    }
                ]
            },
            "editable": True,
            "fiscalYearStartMonth": 0,
            "graphTooltip": 0,
            "id": None,
            "links": [],
            "panels": panels,
            "refresh": "5m",
            "schemaVersion": 41,
            "tags": [],
            "templating": {
                "list": template_list
            },
            "time": {
                "from": time_range,
                "to": "now"
            },
            "timepicker": {},
            "timezone": "browser",
            "title": dashboard_title,
            "uid": dashboard_uid,
            "version": 1
        }

        return dashboard

    def save_dashboard_json(self, dashboard: dict, dashboard_json: dict, folder: str):
        """Save a dashboard JSON into Dashboards/<folder>/<dashboard_title>.json.
        """
        # Add a link to the Welcome page at the top of every dashboard (including Welcome itself)
        welcome_link = {
            "title": "Welcome",
            "type": "link",
            "icon": "dashboard",
            "url": f"/d/{create_uid('Welcome')}?{KIOSK_QUERY}",
            "tooltip": "Back to the Welcome page",
            "asDropdown": False,
            "includeVars": False,
            "keepTime": False,
            "targetBlank": False,
        }
        links = dashboard_json.setdefault("links", [])
        if not any(l.get("url") == welcome_link["url"] for l in links):
            links.insert(0, welcome_link)

        # Page title box at the top of every dashboard except Welcome (which has its own header).
        # It is smaller than the Welcome header, and has a way back to Welcome since kiosk mode hides the menus.
        if dashboard["title"] != "Welcome":
            title_height = 2
            panels = dashboard_json.setdefault("panels", [])
            for panel in panels:
                panel["gridPos"]["y"] += title_height
            used_ids = [p["id"] for p in panels if isinstance(p.get("id"), int)]
            panels.insert(0, {
                "id": max(used_ids, default=0) + 1,
                "type": "text",
                "title": "",
                "gridPos": {"h": title_height, "w": 24, "x": 0, "y": 0},
                "options": {
                    "mode": "html",
                    "content": (
                        f'<a href="/d/{create_uid("Welcome")}?{KIOSK_QUERY}" style="float: left; font-size: 14px;">&larr; Welcome</a>'
                        f'<div style="text-align: center; font-size: 20px; font-weight: 600;">{html.escape(dashboard["title"])}</div>'
                    ),
                },
            })

        # Get the safe title for the filename
        safe_title = dashboard["title"].replace(" ", "_")
        filename = safe_title + ".json"

        # create path
        folder_path = os.path.join("Dashboards", folder)
        os.makedirs(folder_path, exist_ok=True)  # create the new Dashboards/folder

        path = os.path.join(folder_path, filename)

        # import file
        with open(path, "w", encoding="utf-8") as f:
            json.dump(dashboard_json, f, indent=2)
        
        print(f"[DASHBOARD] Saved to {path}")

    def upload_dashboards(self, file_path: str):
        """Upload one dashboard JSON file into Grafana folder.
        """
        # reload gf_conn.yaml
        gf_conn.reload()

        # get folder and file name
        folder_name = os.path.basename(os.path.dirname(file_path)).replace("_", " ")
        file_name = os.path.basename(file_path).split(".")[0].replace("_", " ")
        
        # get folder uid
        if folder_name == "General":  # main dashboards: empty uid
            folder_uid = ""
        else:
            folder_uid_map = gf_conn.get("GF_FOLDER_UIDS", {})
            if folder_name not in folder_uid_map:
                raise ValueError(f"Dashboard Folder '{folder_name}' not in GF_DASHBOARD_FOLDER_UIDS")
            folder_uid = folder_uid_map[folder_name]

        with open(file_path, 'r', encoding='utf-8') as file:
            dashboard_json = json.load(file)

        # upload dashboard
        try:
            client.upload_dashboard_json(dashboard_json, folder_uid)

        except requests.RequestException as e:
            print(f"[ERROR] Failed to upload dashboard '{file_name}': {e}")