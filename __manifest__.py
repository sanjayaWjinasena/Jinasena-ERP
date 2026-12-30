{
    "name": "Jinasena : Meta : ERP",
    "version": "17.0.1.0.52",
    "summary": "Meta-module: installing this pulls all 18 Jinasena companion modules; "
    "upgrading it cascades to every declared dep.",
    "author": "Jinasena Agricultural Machinery (Pvt) Ltd.",
    "category": "Extra Tools",
    "license": "LGPL-3",
    "depends": [
        "bank-data",
        "BugFix-Approvals",
        "BugFix-Analytics",
        "BugFix-HR",
        "BugFix-Maintenance",
        "BugFix-Accounting",
        "BugFix-Custom-Reports",
        "BugFix-Stock",
        "BugFix-Purchase",
        "BugFix-Sales",
        "BugFix-MRP",
        "BugFix-Project",
        "BugFix-Studio-Misc",
        "Fix-repair",
        "Fix-Repair-Wizard-Nav",
        # 'Fix-Repair-Clear_DB' — reference-only mini-module (same 'name'
        # as Fix-repair, only 1 view). Redundant with Fix-repair (full).
        "Jinasena_Local_Purchase",
        # transitively required by BugFix-Stock/Sales/MRP/Project
        "Jinasena_Masterdata_Reporting",
        "studio_usermodel_migration",
        # 3rd-party; needs `dropbox` Python pkg (shipped via sibling
        # requirements.txt). Depending on it here means a cascade upgrade
        # of Jinasena_All installs it + unblocks the dropbox.auth.code
        # model / view / ACL audit items.
        "auto_database_backup",
        # v17.0.1.0.46: the three apps added after the rename (functional, no
        # data). Upgrading this meta installs them where they are missing.
        "Jinasena_Transfer_Order",
        "Jinasena_Back_Date_Entries",
        "Jinasena_Payroll_Upgrade",
        # v17.0.1.0.47: Tour Recorder (guided tours / user guides, no data).
        "tour_recorder",
        # v17.0.1.0.48: access-right features (forbidden page, developer mode
        # only for "Developer Mode Allowed").
        "Jinasena_Access_Rights",
        # v17.0.1.0.52: Special Projects - the pieces the ported apps were missing
        # compared with the user manual (functional, no data).
        "Jinasena_Projects",
        # NOTE: Jinasena_TestDataMigration + Jinasena_MasterData_* are
        # test-env-only modules. Never depend on them from this meta.
    ],
    # v17.0.1.0.44: repair Studio server actions broken by the 15->17 migration
    # on install too (BugFix-Studio-Misc's repairs only ran on upgrade).
    # v17.0.1.0.50: forms - two field columns balanced by height (pilot; system
    # parameter Jinasena_All.balanced_form_models: empty = pilot forms, a list of
    # models, "all" or "off").
    "assets": {
        "web.assets_backend": [
            "Jinasena_All/static/src/form_balance/*",
        ],
    },
    "post_init_hook": "post_init_hook",
}
