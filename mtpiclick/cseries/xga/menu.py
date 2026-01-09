class menu:
    a = "B1"
    b = "B2"
    c = "B3"
    d = "B4"
    e = "B5"
    down = "ButtonDown"
    options = [a, b, c, d, e]

    def __init__(self):
        self.description = "interface to the menu dialog"


    '''
    BUTTON BINDS
    '''
    ## Main buttons
    menu_screen = "Menu"
    home_screen = "Home"

    '''
    1ST LEVEL PANE BINDS
    '''
    information = "Information"
    production_data = "Production Data"
    packages = "Packages"
    actions = "Actions"
    setup = "Setup"
    maintenance = "Maintenance"
    
    '''
    2ND LEVEL PANE BINDS
    '''

    # Information
    messages = "Messages"
    state = "State"
    ccore4 = "CCore4"
    system_information = "System Information"
    stored_printouts = "Stored Printouts"

    # Production data
    zone_classification = "Zone Classification"
    statistics = "Statistics"
    charts = "Charts"
    large_weight_display = "Large Weight Display"
    dynamic_verification_test = "Dynamic Verification Test"
    mid_oiml_info = "MID OIML Info"

    # Packages
    active_package = "Active Package"
    package_maintenance = "Package Maintenance"
    package_export_and_import = "Package Export And Import"
    zone_calculation_setup = "Zone Calculation Setup"
    rejector_allocations = "Rejector Allocations"

    # Actions
    login = "Login"
    service_login = "Service Login"
    display_cleaning_mode = "Display Cleaning Mode"
    final_evaluation = "Final Evaluation"
    batch = "Batch"
    tare_weight = "Tare Weight"
    reset_packml_operation_timers = "Reset PackML Operation Timers"
    dynamic_weight_check = "Dynamic Weight Check"
    peripherals_control_panel = "Peripherals Control Panel"
    precision_spectrum = "Precision Spectrum"
    perform_awicc_test = "Perform AWICC Test"
    
    # Setup
    users = "Users"
    general = "General" 
    system = "System"

    # Maintenance 
    updates = "Updates"
    data_backup = "Data Backup"
    pc_system = "PC System"
    manufacturing_data = "Manufacturing Data"
    export_support_data = "Export Support Data"
    file_copy = "File Copy"
    shutdown = "Shutdown"

    '''
    3RD LEVEL PANE BINDS
    '''

    # Information > State
    packml_machine_status = "PackML Machine Status"
    component_status = "Component Status"
    machine_conditions_report = "Machine Conditions Report"
    output_info = "Output Info"
    input_info = "Input Info"
    allocated_actions = "Allocated Actions"
    positions = "Positions"

    # Information > CCore4 
    ccore4_log_selection = "CCore4: Log Selection"
    ccore4_log_message = "CCore4: Log Message"
    ccore4_motor_io = "CCore4: Motor and IO"
    ccore4_oscilloscope = "CCore4: Oscilloscope"
    line_analyzer = "Line Analyzer"

    # Production Data > Statistics
    total_statistics = "Total Statistics"
    current_hour = "Current Hour"
    interval_statistics = "Interval Statistics"
    batch_statistics = "Batch Statistics"
    records_table = "Records Table"
    records_graphics = "Records Graphics"

    # Production Data > Charts
    items = "Items"
    histogram = "Histogram"
    mixed_item_chart = "Mixed Item Chart"

    # Packages > Active Package
    main_package_setup = "Main Package Setup"
    add_package_setup = "Add. Package Setup"
    zone_limit_setup = "Zone Limit Setup"
    statistical_limits_setup = "Statistical Limits Setup"
    interval_setup = "Interval Setup"
    rejector_adjustment = "Rejector Adjustment"
    dynamic_adjustment = "Dynamic Adjustment"

    # Packages > Package Maintenance 
    package_changeover = "Package Changeover"
    create_new_package = "Create New Package"
    edit_package = "Edit Package"
    delete_package = "Delete Package"
    copy_package = "Copy Package"
    print_package = "Print Package"

    # Setup > Users
    edit_users = "Edit Users"
    edit_profiles = "Edit Profiles"
    assign_rights_to_profiles = "Assign Rights to Profiles"
    quick_access_setup = "Quick Access Setup"
    users_export_and_import = "Users Export and Import"

    # Setup > General
    time_and_date = "Time and Date"
    rejector_settings = "Rejector Settings"
    zone_actions = "Zone Actions"
    miscellaneous_setup = "Miscellaneous Setup"
    customer_special_code = "Customer Special Code"
    mid = "MID"
    # Arrow Down
    verification_text = "Verification Text"
    final_evaluation_setup = "Final Evaluation Setup"

    # Setup > System
    interfaces = "Interfaces"
    motor = "Motor"
    functions = "Functions"
    performance_verification = "Performance Verification (PV)"
    lane_setup = "Lane Setup"
    load_cell_setup = "Load Cell Setup"
    # Arrow Down
    load_cell_adjustment = "Load Cell Adjustment"
    load_cell_advanced_setup = "Load Cell Advanced Setup"
    filter_curve = "Filter Curve"
    fft = "FFT"
    load_cell_core_data = "Load Cell Core Data"

    # Maintenance > Data Backup
    backup_internally = "Backup Internally"
    backup_to_usb_stick = "Backup to USB Stick"
    restore_internally = "Restore Internally"
    restore_from_usb_stick = "Restore From USB Stick"

    '''
    4TH LEVEL PANE BINDS
    '''

    # Setup > System > Interfaces
    printer_setup = "Printer Setup"
    network = "Network"
    serial_setup_pc = "Serial Setup PC"
    serial_setup_ccore4 = "Serial Setup CCore4"
    ethernet_weight_data_format = "Ethernet Weight Data Format"

    # Setup > System > Motor
    speed = "Speed"
    motor_basic_setup = "Motor Basic Setup"
    motor_setup = "Motor Setup"
    motor_calibration = "Motor Calibration"
    motor_tick_size_setup = "Motor Tick Size Setup"
    motor_option_setup = "Motor Option Setup"
    # Arrow Down
    motor_analysis = "Motor Analysis"

    # Setup > System > Functions
    function_allocations = "Function Allocations"
    logic_outputs = "Logic Outputs"
    logic_inputs = "Logic Inputs"
    output_actions = "Output Actions"
    extra_counter_actions = "Extra Counter: Actions"
    message_actions = "Message Actions"

    '''
    Arrow Down Buttons
    '''

    second_pane_down = "Pane3"
    third_pane_down = ""
