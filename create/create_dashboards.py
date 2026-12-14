import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import yaml

from tool.helper import *
from tool import DashboardValidator
from tool import PanelBuilder, FilterBuilder, InputBuilder, DashboardBuilder, ComponentsLookUpFormBuilder, HexmapPlotsBuilder, OffsetPlotsBuilder, GeneralInfoBuilder, ModuleAssemblyBuilder, XMLSuccessBuilder, ModuleGradesBuilder, MMTSLoggingBuilder, MMTSBatchLoggingBuilder, AllDataBuilder, MMTSIVGradesBuilder, WelcomeBuilder

"""
This script generates all the dashboards json_file, saves them to a folder under `grafana_hgcdb_dashboard`, and uploads them to grafana.
    - The folders would have same names as the files in `config_folders`.
"""

# Get the filelist from the config folder
filelist = os.listdir(CONFIG_FOLDER_PATH)

# Define the builder
panel_builder = PanelBuilder(GF_DS_UID)
filter_builder = FilterBuilder(GF_DS_UID)
dashboard_builder = DashboardBuilder()
components_form_builder = ComponentsLookUpFormBuilder(GF_DS_UID)
hexmap_plots_builder = HexmapPlotsBuilder(GF_DS_UID)
offset_plots_builder = OffsetPlotsBuilder(GF_DS_UID, TIME_ZONE)
general_info_builder = GeneralInfoBuilder(GF_DS_UID, TIME_ZONE)
module_assembly_builder = ModuleAssemblyBuilder(GF_DS_UID, TIME_ZONE)
xml_success_builder = XMLSuccessBuilder(GF_DS_UID, TIME_ZONE)
module_grades_builder = ModuleGradesBuilder(GF_DS_UID, TIME_ZONE)
mmts_logging_builder = MMTSLoggingBuilder(GF_DS_UID, TIME_ZONE)
mmts_batch_logging_builder = MMTSBatchLoggingBuilder(GF_DS_UID, TIME_ZONE)
all_data_builder = AllDataBuilder(GF_DS_UID)
mmts_iv_grades_builder = MMTSIVGradesBuilder(GF_DS_UID, TIME_ZONE)
welcome_builder = WelcomeBuilder(GF_DS_UID, TIME_ZONE)

# Check if succeed:
succeed = True      # assert every file generated successfully
failed_count = 0

# Loop for every config files
for config in filelist:

    # skip non-yaml files
    if not config.endswith(".yaml"):
        continue

    # Validate the config file
    config_path = os.path.join(CONFIG_FOLDER_PATH, config)

    # try:
    #     validator = DashboardValidator(config_path)
    #     print(f"\n[VALIDATING] Checking if the config file: <{config}> is valid...")
    # except FileNotFoundError as e:
    #     print(f"[ERROR] {e}")
    #     continue

    # ok = validator.run_all_checks()

    # if not ok:  # skip invalid config file
    #     print(f"[WARNING] Validation failed for config: <{config}>. Skipping this file.\n")
    #     succeed = False
    #     failed_count += 1
    #     continue

    # Load the dashboards
    with open(config_path, mode = 'r') as file:
        dashboards = yaml.safe_load(file)["dashboards"]

    # Loop for every dashboard in a config file
    for dashboard in dashboards:
        config_panels = dashboard["panels"]
        dashboard_title = dashboard["title"]

        # Initialize setting
        panels_array = []
        template_list = []
        exist_filter = set()    # avoid adding same filters

        # special case for components look-up form
        if dashboard_title == "Components Look-up Form":
            dashboard_json = components_form_builder.generate_dashboard_json()
            # Export the dashboard json to a file
            file_name = config.split(".")[0]
            dashboard_builder.save_dashboard_json(dashboard, dashboard_json, file_name)
            continue
        
        elif dashboard_title == "Hexmap Plots":
            dashboard_json = hexmap_plots_builder.generate_dashboard_json()
            # Export the dashboard json to a file
            file_name = config.split(".")[0]
            dashboard_builder.save_dashboard_json(dashboard, dashboard_json, file_name)
            continue

        elif dashboard_title == "(Proto)Module Assembly Offsets":
            dashboard_json = offset_plots_builder.generate_dashboard_json()
            # Export the dashboard json to a file
            file_name = config.split(".")[0]
            dashboard_builder.save_dashboard_json(dashboard, dashboard_json, file_name)
            continue

        elif dashboard_title == "Module Assembly Trends":
            dashboard_json = general_info_builder.generate_dashboard_json()
            # Export the dashboard json to a file
            file_name = config.split(".")[0]
            dashboard_builder.save_dashboard_json(dashboard, dashboard_json, file_name)
            continue
        
        elif dashboard_title == "Module Assembly, Testing, & Shipping (table)":
            dashboard_json = module_assembly_builder.generate_dashboard_json()
            # Export the dashboard json to a file
            file_name = config.split(".")[0]
            dashboard_builder.save_dashboard_json(dashboard, dashboard_json, file_name)
            continue

        elif dashboard_title == "XML Upload Status (table)":
            dashboard_json = xml_success_builder.generate_dashboard_json()
            # Export the dashboard json to a file
            file_name = config.split(".")[0]
            dashboard_builder.save_dashboard_json(dashboard, dashboard_json, file_name)
            continue

        elif dashboard_title == "Module Grades post-final-grading (table)":
            dashboard_json = module_grades_builder.generate_dashboard_json()
            # Export the dashboard json to a file
            file_name = config.split(".")[0]
            dashboard_builder.save_dashboard_json(dashboard, dashboard_json, file_name)
            continue

        elif dashboard_title == "MMTS Environment Logging":
            dashboard_json = mmts_logging_builder.generate_dashboard_json()
            # Export the dashboard json to a file
            file_name = config.split(".")[0]
            dashboard_builder.save_dashboard_json(dashboard, dashboard_json, file_name)
            continue

        elif dashboard_title == "MMTS Batch Logging":
            dashboard_json = mmts_batch_logging_builder.generate_dashboard_json()
            # Export the dashboard json to a file
            file_name = config.split(".")[0]
            dashboard_builder.save_dashboard_json(dashboard, dashboard_json, file_name)
            continue

        elif dashboard_title == "SQL Searcher":
            dashboard_json = all_data_builder.generate_dashboard_json()
            # Export the dashboard json to a file
            file_name = config.split(".")[0]
            dashboard_builder.save_dashboard_json(dashboard, dashboard_json, file_name)
            continue

        elif dashboard_title == "Welcome":
            dashboard_json = welcome_builder.generate_dashboard_json()
            # Export the dashboard json to a file
            file_name = config.split(".")[0]
            dashboard_builder.save_dashboard_json(dashboard, dashboard_json, file_name)
            continue

        elif dashboard_title == "MMTS IV Grades by Position":
            dashboard_json = mmts_iv_grades_builder.generate_dashboard_json()
            # Export the dashboard json to a file
            file_name = config.split(".")[0]
            dashboard_builder.save_dashboard_json(dashboard, dashboard_json, file_name)
            continue

        # Loop for every panel in a dashboard
        for panel in config_panels:
            special_chart_type = ["text", "xychart"]    # skip `text` and `xychart` panels
            chart_type = panel["chart_type"]

            # Generate the template json
            if chart_type not in special_chart_type:
                filters = panel["filters"]
                inputs = panel.get("inputs", None)
                contains_inputs = panel.get("contains_inputs", None)
                if filters:
                    filter_json = filter_builder.build_template_list(filters, exist_filter)
                    template_list.extend(filter_json)
                if inputs:
                    input_builder = InputBuilder()
                    input_json = input_builder.build_template_list(inputs, exist_filter)
                    template_list.extend(input_json)
                if contains_inputs:
                    input_builder = InputBuilder()
                    input_json = input_builder.build_template_list(contains_inputs, exist_filter)
                    template_list.extend(input_json)

            elif chart_type == "xychart":
                filters = panel["filters"]
                contains_inputs = panel.get("contains_inputs", None)
                # special case for IV curve
                is_mmts_iv_page = dashboard_title == "MMTS IV_Curve Plot"
                module_num_input = filter_builder.build_iv_curve_filters(
                    exist_filter,
                    include_best_only=not is_mmts_iv_page,
                    include_module_show=not is_mmts_iv_page,
                )
                template_list.extend(module_num_input)
                # regular filters
                filter_json = filter_builder.build_template_list(filters, exist_filter)
                template_list.extend(filter_json)
                # textbox contains-inputs (e.g. batch_name, iteration, station_name)
                if contains_inputs:
                    input_builder = InputBuilder()
                    input_json = input_builder.build_template_list(contains_inputs, exist_filter)
                    template_list.extend(input_json)
            
        panels_array = panel_builder.generate_panels_json(dashboard_title, config_panels)
        if dashboard_title == "MMTS IV_Curve Plot":
            grade_h = 10
            # shift the IV curve panels down to make room for temperature and dewpoint panels
            for panel in panels_array:
                panel["gridPos"]["y"] += 12 + grade_h
            
            panels_array.insert(0, mmts_logging_builder.temperature_dewpoint_panel({"h": 12, "w": 24, "x": 0, "y": 0}, batch_only=True))
            panels_array.insert(1, mmts_logging_builder.iv_grade_matrix_panel({"h": grade_h, "w": 24, "x": 0, "y": 12}, batch_only=True))
            
        # Generate the dashboard json
        dashboard_json = dashboard_builder.build_dashboard(dashboard_title, panels_array, template_list)
        
        # Export the dashboard json to a file
        file_name = config.split(".")[0]
        dashboard_builder.save_dashboard_json(dashboard, dashboard_json, file_name)

if succeed:
    print("\n >>>> All Dashboards json generated successfully!\n")
else:
    print(f"\n >>>> {failed_count} Dashboards json failed to generate. \n")


# Upload dashboards
try: 
    folder_list = os.listdir("./Dashboards")
    for folder in folder_list:
        file_list = os.listdir(f"./Dashboards/{folder}")
        for file_name in file_list:
            if file_name.endswith(".json"):
                file_path = f"./Dashboards/{folder}/{file_name}"
                try:
                    dashboard_builder.upload_dashboards(file_path)
                except Exception as e:
                    print(f"[SKIPPED] Error uploading dashboard: {file_name} | Status: {e}")

    print("\n >>>> Dashboards uploaded!\n")

    # Remove dashboards that were renamed or removed. An old dashboard is only deleted
    # once its replacement exists in Grafana (replacement None = dashboard was removed).
    RETIRED_DASHBOARDS = {
        "all-data": "sql-searcher",
        "general-info": "module-assembly-trends",
        "module-assembly": create_uid("Module Assembly, Testing, & Shipping (table)"),
        "module-grades": create_uid("Module Grades post-final-grading (table)"),
        "xml-upload-status": "xml-upload-status-table",
        "module-info": "to-do-lists",
        "offset-plots": create_uid("(Proto)Module Assembly Offsets"),
        "module-inspect": None,
        "proto-inspect": None,
        # intermediate names from earlier renames
        "module-assembly-stages-table": create_uid("Module Assembly, Testing, & Shipping (table)"),
        "module-grades-table": create_uid("Module Grades post-final-grading (table)"),
        "module-inspection-statistics": None,
        "protomodule-inspection-statistics": None,
    }
    for old_uid, new_uid in RETIRED_DASHBOARDS.items():
        if client.dashboard_exists(old_uid) and (new_uid is None or client.dashboard_exists(new_uid)):
            client.delete_dashboard(old_uid)

    # Open the Welcome page by default when going to Grafana
    client.set_home_dashboard(create_uid("Welcome"))

except:
    print("\n >>>> Dashboards upload failed. \n")
    raise 


# Remove dashboards json files
remove_folder("Dashboards", DASHBOARDS_FOLDER_PATH)
print("\n >>>> Dashboards json files removed!\n")