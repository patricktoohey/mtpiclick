from mtpiclick.cseries.xga.menu import menu

class menu_navigation:
    
    m = menu()

    # Graph mapping of all buttons for searching algorithm
    button_mapping = {

        # MAIN MENU BUTTON
        m.menu_screen: [
            m.information,
            m.production_data,
            m.packages,
            m.actions,
            m.setup,
            m.maintenance
        ],


        # 1ST LEVEL PANE BUTTONS
        m.information: [
            m.messages,
            m.state,
            m.ccore4,
            m.system_information,
            m.stored_printouts
        ],

        m.production_data: [
            m.zone_classification,
            m.statistics,
            m.charts,
            m.large_weight_display,
            m.dynamic_verification_test,
            m.mid_oiml_info
        ],

        m.packages: [
            m.active_package,
            m.package_maintenance,
            m.package_export_and_import,
            m.zone_calculation_setup,
            m.rejector_allocations
        ],

        m.actions: [
            m.login,
            m.service_login,
            m.display_cleaning_mode,
            m.final_evaluation,
            m.batch,
            m.tare_weight
            
            # Need to implent down arrow button
        ],

        m.setup: [
            m.users,
            m.general,
            m.system
        ],

        m.maintenance: [
            m.updates,
            m.data_backup,
            m.pc_system,
            m.manufacturing_data,
            m.export_support_data,
            m.file_copy,
            
            # Need to implement down arrow button
        ],

        
        # 2ND LEVEL PANE BUTTONS
        m.state: [
            m.packml_machine_status,
            m.component_status,
            m.machine_conditions_report,
            m.output_info,
            m.input_info,
            m.allocated_actions

            # Need to implement down arrow button
        ],

        m.ccore4: [
            m.ccore4_log_selection,
            m.ccore4_log_message,
            m.ccore4_motor_io,
            m.ccore4_oscilloscope,
            m.line_analyzer
        ],

        m.statistics: [
            m.total_statistics,
            m.current_hour,
            m.interval_statistics,
            m.batch_statistics,
            m.records_table,
            m.records_graphics
        ],

        m.charts: [
            m.items,
            m.histogram,
            m.mixed_item_chart
        ],

        m.active_package: [
            m.main_package_setup,
            m.add_package_setup,
            m.zone_limit_setup,
            m.statistical_limits_setup,
            m.interval_setup,
            m.rejector_adjustment

            # Need to implement down arrow button
        ],

        m.package_maintenance: [
            m.package_changeover,
            m.create_new_package,
            m.edit_package,
            m.delete_package,
            m.copy_package,
            m.print_package
        ],

        m.users: [
            m.edit_users,
            m.edit_profiles,
            m.assign_rights_to_profiles,
            m.quick_access_setup,
            m.users_export_and_import
        ],

        m.general: [
            m.time_and_date,
            m.rejector_settings,
            m.zone_actions,
            m.miscellaneous_setup,
            m.customer_special_code,
            m.mid

            # Need to implement down arrow
        ],

        m.system: [
            m.interfaces,
            m.motor,
            m.functions,
            m.performance_verification,
            m.lane_setup,
            m.load_cell_setup

            # Need to implement down arrow button
        ],

        m.data_backup: [
            m.backup_internally,
            m.backup_to_usb_stick,
            m.restore_internally,
            m.restore_from_usb_stick
        ],

        
        # 3RD LEVEL PANE BUTTONS
        m.interfaces: [
            m.printer_setup,
            m.network,
            m.serial_setup_pc,
            m.serial_setup_ccore4,
            m.ethernet_weight_data_format
        ],

        m.motor: [
            m.speed,
            m.motor_basic_setup,
            m.motor_setup,
            m.motor_calibration,
            m.motor_tick_size_setup,
            m.motor_option_setup

            # Need to implemet down arrow button
        ],

        m.function_allocations: [
            m.function_allocations,
            m.logic_outputs,
            m.logic_inputs,
            m.output_actions,
            m.extra_counter_actions,
            m.message_actions
        ]
    }