from tool.helper import *

class MMTSLoggingBuilder:
    def __init__(self, datasource_uid, timezone='America/New_York'):
        self.datasource_uid = datasource_uid
        self.dashboard_uid = create_uid("MMTS Environment Logging")
        self.timezone = f"{timezone}"

    def generate_dashboard_json(self):
        dashboard_json = {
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
            "links": [],
            "panels": [
                self.temperature_dewpoint_panel({"h": 12, "w": 24, "x": 0, "y": 0}, batch_only=False),
                self.absolute_humidity_panel({"h": 9, "w": 24, "x": 0, "y": 12}),
                {
                    "datasource": {
                        "type": "grafana-postgresql-datasource",
                        "uid": self.datasource_uid
                    },
                    "id": 3,
                    "title": "Status",
                    "description": "",
                    "links": [],
                    "gridPos": {
                        "h": 9,
                        "w": 24,
                        "x": 0,
                        "y": 21
                    },
                    "fieldConfig": {
                        "defaults": {
                            "custom": {
                                "drawStyle": "line",
                                "lineInterpolation": "linear",
                                "barAlignment": 0,
                                "barWidthFactor": 0.6,
                                "lineWidth": 1,
                                "fillOpacity": 0,
                                "gradientMode": "none",
                                "spanNulls": False,
                                "insertNulls": False,
                                "showPoints": "auto",
                                "showValues": False,
                                "pointSize": 5,
                                "stacking": {
                                    "mode": "none",
                                    "group": "A"
                                },
                                "axisPlacement": "auto",
                                "axisLabel": "",
                                "axisColorMode": "text",
                                "axisBorderShow": False,
                                "scaleDistribution": {
                                    "type": "linear"
                                },
                                "axisCenteredZero": False,
                                "hideFrom": {
                                    "tooltip": False,
                                    "viz": False,
                                    "legend": False
                                },
                                "thresholdsStyle": {
                                    "mode": "off"
                                }
                            },
                            "color": {
                                "mode": "palette-classic"
                            },
                            "mappings": [
                                {
                                    "type": "value",
                                    "options": {
                                        "0": {
                                            "text": "Door Open",
                                            "index": 0
                                        },
                                        "1": {
                                            "text": "Standby",
                                            "index": 1
                                        },
                                        "2": {
                                            "text": "Countdown-Warming",
                                            "index": 2
                                        },
                                        "3": {
                                            "text": "Warming-up",
                                            "index": 3
                                        },
                                        "4": {
                                            "text": "Countdown-cooling",
                                            "index": 4
                                        },
                                        "5": {
                                            "text": "Cooling Down",
                                            "index": 5
                                        }
                                    }
                                }
                            ],
                            "thresholds": {
                                "mode": "absolute",
                                "steps": [
                                    {
                                        "value": None,
                                        "color": "green"
                                    }
                                ]
                            }
                        },
                        "overrides": []
                    },
                    "options": {
                        "tooltip": {
                            "mode": "single",
                            "sort": "none",
                            "hideZeros": False
                        },
                        "legend": {
                            "showLegend": True,
                            "displayMode": "list",
                            "placement": "bottom",
                            "calcs": []
                        },
                        "annotations": {
                            "multiLane": False,
                            "clustering": -1
                        }
                    },
                    "pluginVersion": "12.0.0",
                    "type": "timeseries",
                    "targets": [
                        {
                            "datasource": {
                                "type": "grafana-postgresql-datasource",
                                "uid": self.datasource_uid
                            },
                            "editorMode": "code",
                            "format": "time_series",
                            "rawQuery": True,
                            "rawSql": f"""SELECT
  log_timestamp AT TIME ZONE '{self.timezone}' AS "time",
  value::int AS "System Status"
FROM mmts_sensors_logging
WHERE
  $__timeFilter(log_timestamp AT TIME ZONE '{self.timezone}')
  AND device_name IN ('System Status')
  AND mmts_sensors_logging.metric = 'system_C'
ORDER BY 1;""",
                            "refId": "A",
                            "hidden": False,
                            "sql": {
                                "columns": [
                                    {
                                        "parameters": [],
                                        "type": "function"
                                    }
                                ],
                                "groupBy": [
                                    {
                                        "property": {
                                            "type": "string"
                                        },
                                        "type": "groupBy"
                                    }
                                ],
                                "limit": 50
                            }
                        }
                    ]
                },
                {
                    "datasource": {
                        "type": "grafana-postgresql-datasource",
                        "uid": self.datasource_uid
                    },
                    "id": 4,
                    "title": "Cycle Count by Batch",
                    "description": "",
                    "links": [],
                    "gridPos": {
                        "h": 9,
                        "w": 24,
                        "x": 0,
                        "y": 30
                    },
                    "fieldConfig": {
                        "defaults": {
                            "custom": {
                                "show": "points",
                                "pointSize": {
                                    "fixed": 5,
                                    "min": 16,
                                    "max": 60
                                },
                                "pointShape": "circle",
                                "pointStrokeWidth": 1,
                                "fillOpacity": 50,
                                "axisPlacement": "auto",
                                "axisLabel": "",
                                "axisColorMode": "text",
                                "axisBorderShow": False,
                                "scaleDistribution": {
                                    "type": "linear"
                                },
                                "axisCenteredZero": False,
                                "hideFrom": {
                                    "tooltip": False,
                                    "viz": False,
                                    "legend": False
                                }
                            },
                            "color": {
                                "mode": "palette-classic"
                            },
                            "mappings": []
                        },
                        "overrides": [
                            {
                                "matcher": {
                                    "id": "byName",
                                    "options": "time"
                                },
                                "properties": [
                                    {
                                        "id": "custom.axisLabel",
                                        "value": "Batch Time"
                                    }
                                ]
                            },
                            {
                                "matcher": {
                                    "id": "byName",
                                    "options": "cycle_count"
                                },
                                "properties": [
                                    {
                                        "id": "custom.axisLabel",
                                        "value": "Cycle Count"
                                    }
                                ]
                            },
                            {
                                "matcher": {
                                    "id": "byName",
                                    "options": "module_size"
                                },
                                "properties": [
                                    {
                                        "id": "custom.hideFrom",
                                        "value": {
                                            "tooltip": True,
                                            "viz": False,
                                            "legend": True
                                        }
                                    },
                                    {
                                        "id": "min",
                                        "value": 1
                                    },
                                    {
                                        "id": "max",
                                        "value": 8
                                    }
                                ]
                            }
                        ]
                    },
                    "transformations": [],
                    "options": {
                        "mapping": "auto",
                        "series": [
                            {
                                "x": {
                                    "matcher": {
                                        "id": "byName",
                                        "options": "time"
                                    }
                                },
                                "y": {
                                    "matcher": {
                                        "id": "byName",
                                        "options": "cycle_count"
                                    }
                                },
                                "size": {
                                    "matcher": {
                                        "id": "byName",
                                        "options": "module_size"
                                    }
                                }
                            }
                        ],
                        "tooltip": {
                            "mode": "all",
                            "sort": "none",
                            "hideZeros": False
                        },
                        "legend": {
                            "showLegend": True,
                            "displayMode": "list",
                            "placement": "bottom",
                            "calcs": []
                        }
                    },
                    "pluginVersion": "12.0.0",
                    "type": "xychart",
                    "targets": [
                        {
                            "datasource": {
                                "type": "grafana-postgresql-datasource",
                                "uid": self.datasource_uid
                            },
                            "editorMode": "code",
                            "format": "table",
                            "rawQuery": True,
                            "rawSql": f"""WITH filtered AS (
  SELECT
    to_timestamp(t.batch_name, 'YYYYMMDD-HH24MISS') AS "time",
    cycle_count,
    cardinality(module_names) AS module_count,
    sqrt(cardinality(module_names)) AS module_size
  FROM mmts_batch_logging t
  WHERE
    $__timeFilter(t.log_timestamp)
    AND t.batch_name ~ '^[0-9]{{8}}-[0-9]{{6}}$'
)
SELECT "time", cycle_count, module_count, module_size
FROM filtered
UNION ALL
SELECT $__timeFrom() AS "time", NULL, NULL, NULL
UNION ALL
SELECT $__timeTo() AS "time", NULL, NULL, NULL
UNION ALL
SELECT NULL, NULL, NULL, 0
ORDER BY 1;""",
                            "refId": "A",
                            "hidden": False,
                            "sql": {
                                "columns": [
                                    {
                                        "parameters": [],
                                        "type": "function"
                                    }
                                ],
                                "groupBy": [
                                    {
                                        "property": {
                                            "type": "string"
                                        },
                                        "type": "groupBy"
                                    }
                                ],
                                "limit": 50
                            }
                        }
                    ]
                }
            ],
            "refresh": "5m",
            "schemaVersion": 41,
            "tags": [],
            "templating": {
                "list": []
            },
            "time": {
                "from": "now-7d",
                "to": "now"
            },
            "timepicker": {},
            "timezone": "browser",
            "title": "MMTS Environment Logging",
            "uid": self.dashboard_uid,
            "version": 1
        }

        return dashboard_json

    def temperature_panel(self, gridPos: dict, batch_only: bool) -> dict:
        if batch_only:
            time_condition = f"""
                                AND ('${{batch_name}}' = '' OR log_timestamp BETWEEN
                                      (SELECT MIN(log_timestamp) FROM mmts_batch_logging WHERE batch_name = '${{batch_name}}') - INTERVAL '30 minutes'
                                AND (SELECT MAX(date_test + time_test) FROM module_iv_test WHERE batch_name = '${{batch_name}}') + INTERVAL '30 minutes') """
        else:
            time_condition = ""

        return {
                            "datasource": {
                                "type": "grafana-postgresql-datasource",
                                "uid": self.datasource_uid
                            },
                            "id": 1,
                            "title": "RTD-01 ~ RTD-08 Temperature",
                            "description": "",
                            "links": [],
                            "gridPos": gridPos,
                            "fieldConfig": {
                                "defaults": {
                                    "custom": {
                                        "drawStyle": "line",
                                        "lineInterpolation": "linear",
                                        "barAlignment": 0,
                                        "barWidthFactor": 0.6,
                                        "lineWidth": 2,
                                        "fillOpacity": 0,
                                        "gradientMode": "none",
                                        "spanNulls": False,
                                        "insertNulls": False,
                                        "showPoints": "auto",
                                        "showValues": False,
                                        "pointSize": 5,
                                        "stacking": {
                                            "mode": "none",
                                            "group": "A"
                                        },
                                        "axisPlacement": "auto",
                                        "axisLabel": "Temperature (°C)",
                                        "axisColorMode": "text",
                                        "axisBorderShow": False,
                                        "scaleDistribution": {
                                            "type": "linear"
                                        },
                                        "axisCenteredZero": False,
                                        "hideFrom": {
                                            "tooltip": False,
                                            "viz": False,
                                            "legend": False
                                        },
                                        "thresholdsStyle": {
                                            "mode": "off"
                                        }
                                    },
                                    "color": {
                                        "mode": "palette-classic"
                                    },
                                    "thresholds": {
                                        "mode": "absolute",
                                        "steps": [
                                            {
                                                "value": None,
                                                "color": "green"
                                            },
                                            {
                                                "value": 80,
                                                "color": "red"
                                            }
                                        ]
                                    }
                                },
                                "overrides": [
                                    {
                                        "matcher": {
                                            "id": "byName",
                                            "options": "RTD-01"
                                        },
                                        "properties": [
                                            {
                                                "id": "color",
                                                "value": {
                                                    "fixedColor": "red",
                                                    "mode": "fixed"
                                                }
                                            }
                                        ]
                                    },
                                    {
                                        "matcher": {
                                            "id": "byName",
                                            "options": "RTD-02"
                                        },
                                        "properties": [
                                            {
                                                "id": "color",
                                                "value": {
                                                    "fixedColor": "orange",
                                                    "mode": "fixed"
                                                }
                                            }
                                        ]
                                    },
                                    {
                                        "matcher": {
                                            "id": "byName",
                                            "options": "RTD-03"
                                        },
                                        "properties": [
                                            {
                                                "id": "color",
                                                "value": {
                                                    "fixedColor": "yellow",
                                                    "mode": "fixed"
                                                }
                                            }
                                        ]
                                    },
                                    {
                                        "matcher": {
                                            "id": "byName",
                                            "options": "RTD-04"
                                        },
                                        "properties": [
                                            {
                                                "id": "color",
                                                "value": {
                                                    "fixedColor": "green",
                                                    "mode": "fixed"
                                                }
                                            }
                                        ]
                                    },
                                    {
                                        "matcher": {
                                            "id": "byName",
                                            "options": "RTD-05"
                                        },
                                        "properties": [
                                            {
                                                "id": "color",
                                                "value": {
                                                    "fixedColor": "blue",
                                                    "mode": "fixed"
                                                }
                                            }
                                        ]
                                    },
                                    {
                                        "matcher": {
                                            "id": "byName",
                                            "options": "RTD-06"
                                        },
                                        "properties": [
                                            {
                                                "id": "color",
                                                "value": {
                                                    "fixedColor": "purple",
                                                    "mode": "fixed"
                                                }
                                            }
                                        ]
                                    },
                                    {
                                        "matcher": {
                                            "id": "byName",
                                            "options": "RTD-07"
                                        },
                                        "properties": [
                                            {
                                                "id": "color",
                                                "value": {
                                                    "fixedColor": "cyan",
                                                    "mode": "fixed"
                                                }
                                            }
                                        ]
                                    },
                                    {
                                        "matcher": {
                                            "id": "byName",
                                            "options": "RTD-08"
                                        },
                                        "properties": [
                                            {
                                                "id": "color",
                                                "value": {
                                                    "fixedColor": "pink",
                                                    "mode": "fixed"
                                                }
                                            }
                                        ]
                                    },
                                    {
                                        "matcher": {
                                            "id": "byName",
                                            "options": "Chiller-01"
                                        },
                                        "properties": [
                                            {
                                                "id": "displayName",
                                                "value": "Chiller-ReadoutTemp"
                                            },
                                            {
                                                "id": "color",
                                                "value": {
                                                    "fixedColor": "dark-blue",
                                                    "mode": "fixed"
                                                }
                                            }
                                        ]
                                    },
                                    {
                                        "matcher": {
                                            "id": "byName",
                                            "options": "Chiller-T"
                                        },
                                        "properties": [
                                            {
                                                "id": "displayName",
                                                "value": "Target Temp"
                                            },
                                            {
                                                "id": "color",
                                                "value": {
                                                    "fixedColor": "dark-red",
                                                    "mode": "fixed"
                                                }
                                            }
                                        ]
                                    }
                                ]
                            },
                            "options": {
                                "tooltip": {
                                    "mode": "multi",
                                    "sort": "none",
                                    "hideZeros": False
                                },
                                "legend": {
                                    "showLegend": True,
                                    "displayMode": "list",
                                    "placement": "bottom",
                                    "calcs": []
                                },
                                "annotations": {
                                    "multiLane": False,
                                    "clustering": -1
                                }
                            },
                            "pluginVersion": "12.0.0",
                            "type": "timeseries",
                            "targets": [
                                {
                                    "datasource": {
                                        "type": "grafana-postgresql-datasource",
                                        "uid": self.datasource_uid
                                    },
                                    "editorMode": "code",
                                    "format": "time_series",
                                    "rawQuery": True,
                                    "rawSql": f"""SELECT
          log_timestamp AT TIME ZONE '{self.timezone}' AS "time",
          device_name::text AS metric,
          value
        FROM mmts_sensors_logging
        WHERE
          $__timeFilter(log_timestamp AT TIME ZONE '{self.timezone}')
          AND device_name IN ('RTD-01','RTD-02','RTD-03','RTD-04','RTD-05','RTD-06','RTD-07','RTD-08','Chiller-01','Chiller-T')
          AND mmts_sensors_logging.metric = 'temperature_C' """ + time_condition + """
        ORDER BY 1, 2;""",
                                    "refId": "A",
                                    "hidden": False,
                                    "sql": {
                                        "columns": [
                                            {
                                                "parameters": [],
                                                "type": "function"
                                            }
                                        ],
                                        "groupBy": [
                                            {
                                                "property": {
                                                    "type": "string"
                                                },
                                                "type": "groupBy"
                                            }
                                        ],
                                        "limit": 50
                                    },
                                    "table": "measurement"
                                }
                            ]
                        }

    def dewpoint_panel(self, gridPos: dict, batch_only: bool) -> dict:
        if batch_only:
            time_condition = f"""
                                AND ('${{batch_name}}' = '' OR log_timestamp BETWEEN
                                      (SELECT MIN(log_timestamp) FROM mmts_batch_logging WHERE batch_name = '${{batch_name}}') - INTERVAL '30 minutes'
                                AND (SELECT MAX(date_test + time_test) FROM module_iv_test WHERE batch_name = '${{batch_name}}') + INTERVAL '30 minutes') """
        else:
            time_condition = ""
        
        return {
                            "datasource": {
                                "type": "grafana-postgresql-datasource",
                                "uid": self.datasource_uid
                            },
                            "id": 2,
                            "title": "Dewpoint",
                            "description": "",
                            "links": [],
                            "gridPos": gridPos,
                            "fieldConfig": {
                                "defaults": {
                                    "custom": {
                                        "drawStyle": "line",
                                        "lineInterpolation": "linear",
                                        "barAlignment": 0,
                                        "barWidthFactor": 0.6,
                                        "lineWidth": 2,
                                        "fillOpacity": 0,
                                        "gradientMode": "none",
                                        "spanNulls": False,
                                        "insertNulls": False,
                                        "showPoints": "auto",
                                        "showValues": False,
                                        "pointSize": 1,
                                        "stacking": {
                                            "mode": "none",
                                            "group": "A"
                                        },
                                        "axisPlacement": "auto",
                                        "axisLabel": "Dewpoint (°C)",
                                        "axisColorMode": "text",
                                        "axisBorderShow": False,
                                        "scaleDistribution": {
                                            "type": "linear"
                                        },
                                        "axisCenteredZero": False,
                                        "hideFrom": {
                                            "tooltip": False,
                                            "viz": False,
                                            "legend": False
                                        },
                                        "thresholdsStyle": {
                                            "mode": "dashed"
                                        }
                                    },
                                    "color": {
                                        "mode": "palette-classic"
                                    },
                                    "thresholds": {
                                        "mode": "absolute",
                                        "steps": [
                                            {
                                                "value": None,
                                                "color": "green"
                                            },
                                            {
                                                "value": -40,
                                                "color": "dark-red"
                                            }
                                        ]
                                    }
                                },
                                "overrides": []
                            },
                            "options": {
                                "tooltip": {
                                    "mode": "single",
                                    "sort": "none",
                                    "hideZeros": False
                                },
                                "legend": {
                                    "showLegend": True,
                                    "displayMode": "list",
                                    "placement": "bottom",
                                    "calcs": []
                                },
                                "annotations": {
                                    "multiLane": False,
                                    "clustering": -1
                                }
                            },
                            "pluginVersion": "12.0.0",
                            "type": "timeseries",
                            "targets": [
                                {
                                    "datasource": {
                                        "type": "grafana-postgresql-datasource",
                                        "uid": self.datasource_uid
                                    },
                                    "editorMode": "code",
                                    "format": "time_series",
                                    "rawQuery": True,
                                    "rawSql": f"""SELECT
          log_timestamp AT TIME ZONE '{self.timezone}' AS "time",
          device_name::text AS metric,
          value
        FROM mmts_sensors_logging
        WHERE
          $__timeFilter(log_timestamp AT TIME ZONE '{self.timezone}')
          AND device_name IN ('DMT-01','DMT-02')
          AND metric = 'dewpoint_C' """ + time_condition + """
        ORDER BY 1, 2;""",
                                    "refId": "A",
                                    "hidden": False,
                                    "sql": {
                                        "columns": [
                                            {
                                                "parameters": [],
                                                "type": "function"
                                            }
                                        ],
                                        "groupBy": [
                                            {
                                                "property": {
                                                    "type": "string"
                                                },
                                                "type": "groupBy"
                                            }
                                        ],
                                        "limit": 50
                                    }
                                }
                            ]
                        }

    def temperature_dewpoint_panel(self, gridPos:dict, batch_only:bool = False) -> dict:
        panel  = self.temperature_panel(gridPos, batch_only=batch_only)
        dewpoint = self.dewpoint_panel(gridPos, batch_only=batch_only)

        panel["title"] = "Temperature and Dewpoint"

        dewpoint_target = dewpoint["targets"][0]
        dewpoint_target["refId"] = "B"
        panel["targets"].append(dewpoint_target)

        panel["fieldConfig"]["overrides"].append({
            "matcher": {"id": "byName", "options": "DMT-01"},
            "properties": [
                {"id": "color", "value": {
                    "mode": "fixed",
                    "fixedColor": "rgb(245, 77, 255)"
                }}
            ]
        })
        panel["fieldConfig"]["overrides"].append({
            "matcher": {"id": "byName", "options": "DMT-02"},
            "properties": [
                {"id": "color", "value": {
                    "mode": "fixed",
                    "fixedColor": "rgb(218, 255, 99)"
                }}
            ]
        })
        panel["fieldConfig"]["defaults"]["custom"]["axisLabel"] = "Temperature / Dewpoint (°C)"

        return panel

    def absolute_humidity_panel(self, gridPos: dict) -> dict:
        return {
                                "datasource": {
                                    "type": "grafana-postgresql-datasource",
                                    "uid": self.datasource_uid
                                },
                                "id": 5,
                                "title": "Absolute Humidity",
                                "description": "",
                                "links": [],
                                "gridPos": gridPos,
                                "fieldConfig": {
                                    "defaults": {
                                        "custom": {
                                            "drawStyle": "line",
                                            "lineInterpolation": "linear",
                                            "barAlignment": 0,
                                            "barWidthFactor": 0.6,
                                            "lineWidth": 2,
                                            "fillOpacity": 0,
                                            "gradientMode": "none",
                                            "spanNulls": False,
                                            "insertNulls": False,
                                            "showPoints": "auto",
                                            "showValues": False,
                                            "pointSize": 1,
                                            "stacking": {
                                                "mode": "none",
                                                "group": "A"
                                            },
                                            "axisPlacement": "auto",
                                            "axisLabel": "Absolute Humidity (g/m³)",
                                            "axisColorMode": "text",
                                            "axisBorderShow": False,
                                            "scaleDistribution": {
                                                "type": "linear"
                                            },
                                            "axisCenteredZero": False,
                                            "hideFrom": {
                                                "tooltip": False,
                                                "viz": False,
                                                "legend": False
                                            },
                                            "thresholdsStyle": {
                                                "mode": "off"
                                            }
                                        },
                                        "color": {
                                            "mode": "palette-classic"
                                        }
                                    },
                                    "overrides": []
                                },
                                "options": {
                                    "tooltip": {
                                        "mode": "single",
                                        "sort": "none",
                                        "hideZeros": False
                                    },
                                    "legend": {
                                        "showLegend": True,
                                        "displayMode": "list",
                                        "placement": "bottom",
                                        "calcs": []
                                    },
                                    "annotations": {
                                        "multiLane": False,
                                        "clustering": -1
                                    }
                                },
                                "pluginVersion": "12.0.0",
                                "type": "timeseries",
                                "targets": [
                                    {
                                        "datasource": {
                                            "type": "grafana-postgresql-datasource",
                                            "uid": self.datasource_uid
                                        },
                                        "editorMode": "code",
                                        "format": "time_series",
                                        "rawQuery": True,
                                        "rawSql": f"""
        WITH pairs AS (
            SELECT d.log_timestamp AT TIME ZONE '{self.timezone}' AS "time",
                   d.value AS td,
                   t.value AS t
            FROM mmts_sensors_logging d
            JOIN mmts_sensors_logging t ON d.log_timestamp = t.log_timestamp
            WHERE $__timeFilter(d.log_timestamp AT TIME ZONE '{self.timezone}')
              AND d.device_name = 'DMT-02' AND d.metric = 'dewpoint_C'
              AND t.device_name = 'Chiller-01' AND t.metric = 'temperature_C'
        ),
        rh AS (
            SELECT *,
                   exp(18.678 * td / (257.14 + td) + (t / 234.5 - 18.678) * (t / (257.14 + t))) AS h
            FROM pairs
        ),
        theta AS (
            SELECT *,
                   (t + 273.15)
                   - (0.49313580 * power(t + 273.15, 0)
                   + (-0.46094296e-2 * power(t + 273.15, 1))
                   + (0.13746454e-4 * power(t + 273.15, 2))
                   + (-0.12743214e-7 * power(t + 273.15, 3))) AS th
            FROM rh
        ),
        pws AS (
            SELECT *,
                   exp(-0.58002206e4 / th
                       + 0.13914993e1
                       + (-0.48640239e-1 * th)
                       + 0.41764768e-4 * power(th, 2)
                       + (-0.14452093e-7 * power(th, 3))
                       + 6.5459673 * ln(th)) AS p_ws
            FROM theta
        )
        SELECT "time",
               216.679 * (h * p_ws / 100) / (t + 273.15) AS value,
               'Absolute Humidity' AS metric
        FROM pws
        ORDER BY 1;""",
                                        "refId": "A",
                                        "hidden": False,
                                        "sql": {
                                            "columns": [
                                                {
                                                    "parameters": [],
                                                    "type": "function"
                                                }
                                            ],
                                            "groupBy": [
                                                {
                                                    "property": {
                                                        "type": "string"
                                                    },
                                                    "type": "groupBy"
                                                }
                                            ],
                                            "limit": 50
                                        }
                                    }
                                ]
                            }

    def iv_grade_matrix_panel(self, gridPos:dict, batch_only:bool) -> dict:
        """Show the grades after IV scans for each module in a master table format. Each row is a module, each column is a scan."""
        raw_sql = f"""
        WITH latest_per_iter AS (
            SELECT DISTINCT ON (module_name, iteration) module_name, station_name, iteration, grade
            FROM module_iv_test
            WHERE ((date_test + time_test) AT TIME ZONE '{TIME_ZONE}') BETWEEN $__timeFrom() AND $__timeTo()
                 AND iteration IS NOT NULL
                 AND ('${{batch_name}}' = '' OR batch_name ILIKE '%' || '${{batch_name}}' || '%')
                 AND ('${{module_name}}' = '' OR module_name ILIKE '%' || '${{module_name}}' || '%')
                 AND ('${{station_name}}' = '' OR station_name ILIKE '%' || '${{station_name}}' || '%')
            ORDER BY module_name, iteration, mod_ivtest_no DESC
        )
        SELECT
            station_name || '  ' || module_name AS module,
            iteration AS iteration,
            COALESCE(grade, '-') AS grade
        FROM latest_per_iter
        ORDER BY station_name, module_name, iteration;
        """

        grade_colors = {
            'A': 'green',
            'B': 'yellow',
            'C': 'orange',
            'F': 'red'
        }

        return {
            "type": "table",
            "title": "IV Grade after Each Scan",
            "gridPos": gridPos,
            "datasource": {
                "type": "grafana-postgresql-datasource",
                "uid": self.datasource_uid
            },
            "targets": [{
                "datasource":{
                    "type": "grafana-postgresql-datasource",
                    "uid": self.datasource_uid
                },
                "editorMode": "code",
                "format": "table",
                "rawQuery": True,
                "rawSql": raw_sql,
                "refId": "A",
            }],
            "fieldConfig": {
                "defaults": {
                    "custom": {
                        "align": "center",
                        "cellOptions": {
                            "type": "color-background"
                        }
                    },
                    "mappings": [{
                        "type": "value",
                        "options": {
                            g: {
                                "color":c,
                                "index": i
                            }
                            for i, (g, c) in enumerate(grade_colors.items())
                        }
                    }],
                    "color": {
                        "mode": "fixed",
                        "fixedColor": "transparent"
                    },
                },
                "overrides": [{
                    "matcher": {
                        "id": "byName",
                        "options": "module\\iteration"
                    },
                    "properties": [
                        {"id": "displayName", "value": "Station / Module"},
                        {"id": "custom.align", "value": {"type": "auto"}},
                        {"id": "custom.align", "value": "left"},
                        {"id": "custom.width", "value": 280},
                    ],
                }],
            },
            "options": {
                "showHeader": True,
                "cellHeight": "sm"
            },
        }