"""مولّد تلقائياً — مكتبة aerich لـ APL.

مكتبة aerich للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aerich، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AERICH_FUNCS = {
    "ايريتش_تورتويس_كونتيكست": "aerich.TortoiseContext",
    "ايريتش_تورتويس_كونتيكست_اكلوس": "aerich.TortoiseContext.aclose",
    "ايريتش_تورتويس_كونتيكست_ينيت": "aerich.TortoiseContext.init",
    "ايريتش_دل_أساس_DDL": "aerich.ddl.BaseDDL",
    "ايريتش_دل_أساس_DDL_أسقط_تابل": "aerich.ddl.BaseDDL.drop_table",
    "ايريتش_دل_أساس_DDL_أسقط_فريد_كونسترينت": "aerich.ddl.BaseDDL.drop_unique_constraint",
    "ايريتش_دل_أساس_DDL_أسقط_فك": "aerich.ddl.BaseDDL.drop_fk",
    "ايريتش_دل_أساس_DDL_أسقط_فهرس": "aerich.ddl.BaseDDL.drop_index",
    "ايريتش_دل_أساس_DDL_أسقط_فهرس_حسب_اسم": "aerich.ddl.BaseDDL.drop_index_by_name",
    "ايريتش_دل_أساس_DDL_أسقط_كولومن": "aerich.ddl.BaseDDL.drop_column",
    "ايريتش_دل_أساس_DDL_أسقط_م_2_م": "aerich.ddl.BaseDDL.drop_m2m",
    "ايريتش_دل_أساس_DDL_أضف_فك": "aerich.ddl.BaseDDL.add_fk",
    "ايريتش_دل_أساس_DDL_أضف_فهرس": "aerich.ddl.BaseDDL.add_index",
    "ايريتش_دل_أساس_DDL_أضف_كولومن": "aerich.ddl.BaseDDL.add_column",
    "ايريتش_دل_أساس_DDL_إنشاء_تابل": "aerich.ddl.BaseDDL.create_table",
    "ايريتش_دل_أساس_DDL_إنشاء_م_2_م": "aerich.ddl.BaseDDL.create_m2m",
    "ايريتش_دل_أساس_DDL_التير_كولومن_افتراضي": "aerich.ddl.BaseDDL.alter_column_default",
    "ايريتش_دل_أساس_DDL_التير_كولومن_نول": "aerich.ddl.BaseDDL.alter_column_null",
    "ايريتش_دل_أساس_DDL_التير_ينديكسيد_كولومن_فريد": "aerich.ddl.BaseDDL.alter_indexed_column_unique",
    "ايريتش_دل_أساس_DDL_تشانج_كولومن": "aerich.ddl.BaseDDL.change_column",
    "ايريتش_دل_أساس_DDL_جلب_تابل_اسم": "aerich.ddl.BaseDDL.get_table_name",
    "ايريتش_دل_أساس_DDL_رينام_تابل": "aerich.ddl.BaseDDL.rename_table",
    "ايريتش_دل_أساس_DDL_رينام_كولومن": "aerich.ddl.BaseDDL.rename_column",
    "ايريتش_دل_أساس_DDL_شاولد_أضف_فريد_فهرس_وهين_ادينج_كولومن": "aerich.ddl.BaseDDL.should_add_unique_index_when_adding_column",
    "ايريتش_دل_أساس_DDL_ضبط_كومينت": "aerich.ddl.BaseDDL.set_comment",
    "ايريتش_دل_أساس_DDL_موديفي_كولومن": "aerich.ddl.BaseDDL.modify_column",
    "ايريتش_دل_بوستجريس_بوستجريس_DDL": "aerich.ddl.postgres.PostgresDDL",
    "ايريتش_دل_بوستجريس_بوستجريس_DDL_أسقط_فريد_فهرس": "aerich.ddl.postgres.PostgresDDL.drop_unique_index",
    "ايريتش_دل_بوستجريس_بوستجريس_DDL_التير_كولومن_نول": "aerich.ddl.postgres.PostgresDDL.alter_column_null",
    "ايريتش_دل_بوستجريس_بوستجريس_DDL_ضبط_كومينت": "aerich.ddl.postgres.PostgresDDL.set_comment",
    "ايريتش_دل_بوستجريس_بوستجريس_DDL_موديفي_كولومن": "aerich.ddl.postgres.PostgresDDL.modify_column",
    "ايريتش_دل_سقليت_سقليت_DDL": "aerich.ddl.sqlite.SqliteDDL",
    "ايريتش_دل_سقليت_سقليت_DDL_التير_كولومن_افتراضي": "aerich.ddl.sqlite.SqliteDDL.alter_column_default",
    "ايريتش_دل_سقليت_سقليت_DDL_التير_كولومن_نول": "aerich.ddl.sqlite.SqliteDDL.alter_column_null",
    "ايريتش_دل_سقليت_سقليت_DDL_ضبط_كومينت": "aerich.ddl.sqlite.SqliteDDL.set_comment",
    "ايريتش_دل_سقليت_سقليت_DDL_موديفي_كولومن": "aerich.ddl.sqlite.SqliteDDL.modify_column",
    "ايريتش_دل_ميسقل_ميسقل_DDL": "aerich.ddl.mysql.MysqlDDL",
    "ايريتش_دل_ميسقل_ميسقل_DDL_التير_ينديكسيد_كولومن_فريد": "aerich.ddl.mysql.MysqlDDL.alter_indexed_column_unique",
    "ايريتش_كلي_مين": "aerich.cli.main",
    "ايريتش_كودير_جسون_ينكودير": "aerich.coder.JsonEncoder",
    "ايريتش_كودير_جسون_ينكودير_افتراضي": "aerich.coder.JsonEncoder.default",
    "ايريتش_كودير_حمّل_فهرس": "aerich.coder.load_index",
    "ايريتش_كودير_ديكودير": "aerich.coder.decoder",
    "ايريتش_كودير_وبجيكت_هوك": "aerich.coder.object_hook",
    "ايريتش_كودير_ينكودير": "aerich.coder.encoder",
    "ايريتش_كوماند": "aerich.Command",
    "ايريتش_كوماند_أغلق": "aerich.Command.close",
    "ايريتش_كوماند_جلب_ابليد_ميجراتيونس": "aerich.Command.get_applied_migrations",
    "ايريتش_كوماند_دونجراد": "aerich.Command.downgrade",
    "ايريتش_كوماند_فيكس_ميجراتيونس": "aerich.Command.fix_migrations",
    "ايريتش_كوماند_قائمة_ابليد": "aerich.Command.list_applied",
    "ايريتش_كوماند_ميجرات": "aerich.Command.migrate",
    "ايريتش_كوماند_هيدس": "aerich.Command.heads",
    "ايريتش_كوماند_هيستوري": "aerich.Command.history",
    "ايريتش_كوماند_وبجراد": "aerich.Command.upgrade",
    "ايريتش_كوماند_ينسبيكتدب": "aerich.Command.inspectdb",
    "ايريتش_كوماند_ينيت": "aerich.Command.init",
    "ايريتش_كوماند_ينيت_دب": "aerich.Command.init_db",
    "ايريتش_كوماند_ينيت_ميجراتيونس": "aerich.Command.init_migrations",
    "ايريتش_موديلس_ايريتش": "aerich.models.Aerich",
    "ايريتش_ميجرات_ميجرات": "aerich.migrate.Migrate",
    "ايريتش_ميجرات_ميجرات_أسقط_م_2_م": "aerich.migrate.Migrate.drop_m2m",
    "ايريتش_ميجرات_ميجرات_أسقط_موديل": "aerich.migrate.Migrate.drop_model",
    "ايريتش_ميجرات_ميجرات_أضف_موديل": "aerich.migrate.Migrate.add_model",
    "ايريتش_ميجرات_ميجرات_إنشاء_م_2_م": "aerich.migrate.Migrate.create_m2m",
    "ايريتش_ميجرات_ميجرات_بويلد_ميجراتيون_ملف_نص": "aerich.migrate.Migrate.build_migration_file_text",
    "ايريتش_ميجرات_ميجرات_جلب_آخر_فيرسيون": "aerich.migrate.Migrate.get_last_version",
    "ايريتش_ميجرات_ميجرات_جلب_آخر_فيرسيون_ملف": "aerich.migrate.Migrate.get_last_version_file",
    "ايريتش_ميجرات_ميجرات_جلب_آخر_فيرسيون_مودول": "aerich.migrate.Migrate.get_last_version_module",
    "ايريتش_ميجرات_ميجرات_جلب_فيلد_حسب_اسم": "aerich.migrate.Migrate.get_field_by_name",
    "ايريتش_ميجرات_ميجرات_جلب_كل_فيرسيون_فيليس": "aerich.migrate.Migrate.get_all_version_files",
    "ايريتش_ميجرات_ميجرات_جلب_كل_فيرسيون_مودوليس": "aerich.migrate.Migrate.get_all_version_modules",
    "ايريتش_ميجرات_ميجرات_جلب_ميجراتيون_دير": "aerich.migrate.Migrate.get_migration_dir",
    "ايريتش_ميجرات_ميجرات_جلب_ميجراتيون_معلومات_فور_ملف": "aerich.migrate.Migrate.get_migration_info_for_file",
    "ايريتش_ميجرات_ميجرات_جينيرات_فيرسيون": "aerich.migrate.Migrate.generate_version",
    "ايريتش_ميجرات_ميجرات_حمّل_دل_كلاس": "aerich.migrate.Migrate.load_ddl_class",
    "ايريتش_ميجرات_ميجرات_ديف_موديلس": "aerich.migrate.Migrate.diff_models",
    "ايريتش_ميجرات_ميجرات_رينام_تابل": "aerich.migrate.Migrate.rename_table",
    "ايريتش_ميجرات_ميجرات_سيتشو_وارنينج": "aerich.migrate.Migrate.secho_warning",
    "ايريتش_ميجرات_ميجرات_فيكس_ميجراتيونس": "aerich.migrate.Migrate.fix_migrations",
    "ايريتش_ميجرات_ميجرات_ميجرات": "aerich.migrate.Migrate.migrate",
    "ايريتش_ميجرات_ميجرات_يتشو_عند_احذف_يجنور": "aerich.migrate.Migrate.echo_on_delete_ignore",
    "ايريتش_ميجرات_ميجرات_ينيت": "aerich.migrate.Migrate.init",
    "ايريتش_ميجرات_ميجراتيون_ملف": "aerich.migrate.MigrationFile",
    "ايريتش_وتيلس_أضف_سرك_مسار": "aerich.utils.add_src_path",
    "ايريتش_وتيلس_بي_مودول_مسار": "aerich.utils.py_module_path",
    "ايريتش_وتيلس_جلب_اب_كونيكتيون": "aerich.utils.get_app_connection",
    "ايريتش_وتيلس_جلب_اب_كونيكتيون_اسم": "aerich.utils.get_app_connection_name",
    "ايريتش_وتيلس_جلب_تورتويس_إعداد": "aerich.utils.get_tortoise_config",
    "ايريتش_وتيلس_جلب_فورماتيد_كومبريسيد_بيانات": "aerich.utils.get_formatted_compressed_data",
    "ايريتش_وتيلس_جلب_قاموس_ديف_حسب_مفتاح": "aerich.utils.get_dict_diff_by_key",
    "ايريتش_وتيلس_جلب_موديلس_ديسكريب": "aerich.utils.get_models_describe",
    "ايريتش_وتيلس_حمّل_تورتويس_إعداد": "aerich.utils.load_tortoise_config",
    "ايريتش_وتيلس_ديكومبريس_قاموس": "aerich.utils.decompress_dict",
    "ايريتش_وتيلس_شغّل_اسينك": "aerich.utils.run_async",
    "ايريتش_وتيلس_كومبريس_قاموس": "aerich.utils.compress_dict",
    "ايريتش_وتيلس_ملف_مودول_معلومات": "aerich.utils.file_module_info",
    "ايريتش_وتيلس_هل_افتراضي_فونكتيون": "aerich.utils.is_default_function",
    "ايريتش_وتيلس_يمبورت_بي_ملف": "aerich.utils.import_py_file",
    "ايريتش_وتيلس_يمبورت_بي_مودول": "aerich.utils.import_py_module",
    "ايريتش_يكسيبتيونس_ايريتش_خطأ": "aerich.exceptions.AerichError",
    "ايريتش_يكسيبتيونس_دونجراد_خطأ": "aerich.exceptions.DowngradeError",
    "ايريتش_يكسيبتيونس_نوت_سوبورت_خطأ": "aerich.exceptions.NotSupportError",
    "ايريتش_يكسيبتيونس_نوت_ينيتيد_خطأ": "aerich.exceptions.NotInitedError",
    "ايريتش_ينسبيكتدب_بوستجريس_ينسبيكت_بوستجريس": "aerich.inspectdb.postgres.InspectPostgres",
    "ايريتش_ينسبيكتدب_بوستجريس_ينسبيكت_بوستجريس_جلب_كل_تابليس": "aerich.inspectdb.postgres.InspectPostgres.get_all_tables",
    "ايريتش_ينسبيكتدب_بوستجريس_ينسبيكت_بوستجريس_جلب_كولومنس": "aerich.inspectdb.postgres.InspectPostgres.get_columns",
    "ايريتش_ينسبيكتدب_سقليت_ينسبيكت_SQ_ليت": "aerich.inspectdb.sqlite.InspectSQLite",
    "ايريتش_ينسبيكتدب_سقليت_ينسبيكت_SQ_ليت_جلب_كل_تابليس": "aerich.inspectdb.sqlite.InspectSQLite.get_all_tables",
    "ايريتش_ينسبيكتدب_سقليت_ينسبيكت_SQ_ليت_جلب_كولومنس": "aerich.inspectdb.sqlite.InspectSQLite.get_columns",
    "ايريتش_ينسبيكتدب_كولومن": "aerich.inspectdb.Column",
    "ايريتش_ينسبيكتدب_كولومن_ترانس_افتراضي": "aerich.inspectdb.Column.trans_default",
    "ايريتش_ينسبيكتدب_كولومن_ترانسلات": "aerich.inspectdb.Column.translate",
    "ايريتش_ينسبيكتدب_كولومن_معلومات_قاموس": "aerich.inspectdb.ColumnInfoDict",
    "ايريتش_ينسبيكتدب_ميسقل_ينسبيكت_مي_SQL": "aerich.inspectdb.mysql.InspectMySQL",
    "ايريتش_ينسبيكتدب_ميسقل_ينسبيكت_مي_SQL_جلب_كل_تابليس": "aerich.inspectdb.mysql.InspectMySQL.get_all_tables",
    "ايريتش_ينسبيكتدب_ميسقل_ينسبيكت_مي_SQL_جلب_كولومنس": "aerich.inspectdb.mysql.InspectMySQL.get_columns",
    "ايريتش_ينسبيكتدب_ينسبيكت": "aerich.inspectdb.Inspect",
    "ايريتش_ينسبيكتدب_ينسبيكت_بيجينت_فيلد": "aerich.inspectdb.Inspect.bigint_field",
    "ايريتش_ينسبيكتدب_ينسبيكت_بيناري_فيلد": "aerich.inspectdb.Inspect.binary_field",
    "ايريتش_ينسبيكتدب_ينسبيكت_تاريخ_فيلد": "aerich.inspectdb.Inspect.date_field",
    "ايريتش_ينسبيكتدب_ينسبيكت_تاريخ_ووقت_فيلد": "aerich.inspectdb.Inspect.datetime_field",
    "ايريتش_ينسبيكتدب_ينسبيكت_جسون_فيلد": "aerich.inspectdb.Inspect.json_field",
    "ايريتش_ينسبيكتدب_ينسبيكت_جلب_فيلد_نص": "aerich.inspectdb.Inspect.get_field_string",
    "ايريتش_ينسبيكتدب_ينسبيكت_جلب_كل_تابليس": "aerich.inspectdb.Inspect.get_all_tables",
    "ايريتش_ينسبيكتدب_ينسبيكت_جلب_كولومنس": "aerich.inspectdb.Inspect.get_columns",
    "ايريتش_ينسبيكتدب_ينسبيكت_حرف_فيلد": "aerich.inspectdb.Inspect.char_field",
    "ايريتش_ينسبيكتدب_ينسبيكت_ديسيمال_فيلد": "aerich.inspectdb.Inspect.decimal_field",
    "ايريتش_ينسبيكتدب_ينسبيكت_سمالينت_فيلد": "aerich.inspectdb.Inspect.smallint_field",
    "ايريتش_ينسبيكتدب_ينسبيكت_صحيح_فيلد": "aerich.inspectdb.Inspect.int_field",
    "ايريتش_ينسبيكتدب_ينسبيكت_عشري_فيلد": "aerich.inspectdb.Inspect.float_field",
    "ايريتش_ينسبيكتدب_ينسبيكت_منطقي_فيلد": "aerich.inspectdb.Inspect.bool_field",
    "ايريتش_ينسبيكتدب_ينسبيكت_نص_فيلد": "aerich.inspectdb.Inspect.text_field",
    "ايريتش_ينسبيكتدب_ينسبيكت_وقت_فيلد": "aerich.inspectdb.Inspect.time_field",
    "ايريتش_ينسبيكتدب_ينسبيكت_ويد_فيلد": "aerich.inspectdb.Inspect.uuid_field",
    "ايريتش_ينسبيكتدب_ينسبيكت_ينسبيكت": "aerich.inspectdb.Inspect.inspect",
    "ايريتش_ينومس_كولور": "aerich.enums.Color",
}

AERICH_CONSTS = {
    "ايريتش_TYPE_تشيكينج": "aerich.TYPE_CHECKING",
    "ايريتش_دل_TYPE_تشيكينج": "aerich.ddl.TYPE_CHECKING",
    "ايريتش_دل_أساس_DDL_دياليكت": "aerich.ddl.BaseDDL.DIALECT",
    "ايريتش_دل_بوستجريس_بوستجريس_DDL_دياليكت": "aerich.ddl.postgres.PostgresDDL.DIALECT",
    "ايريتش_دل_سقليت_سقليت_DDL_دياليكت": "aerich.ddl.sqlite.SqliteDDL.DIALECT",
    "ايريتش_دل_ميسقل_TYPE_تشيكينج": "aerich.ddl.mysql.TYPE_CHECKING",
    "ايريتش_دل_ميسقل_ميسقل_DDL_دياليكت": "aerich.ddl.mysql.MysqlDDL.DIALECT",
    "ايريتش_موديلس_MAX_APP_طول": "aerich.models.MAX_APP_LENGTH",
    "ايريتش_موديلس_MAX_فيرسيون_طول": "aerich.models.MAX_VERSION_LENGTH",
    "ايريتش_ميجرات_MAX_فيرسيون_طول": "aerich.migrate.MAX_VERSION_LENGTH",
    "ايريتش_ميجرات_TYPE_تشيكينج": "aerich.migrate.TYPE_CHECKING",
    "ايريتش_ميجرات_ميجرات_تيمبلات": "aerich.migrate.MIGRATE_TEMPLATE",
    "ايريتش_ينسبيكتدب_بوستجريس_TYPE_تشيكينج": "aerich.inspectdb.postgres.TYPE_CHECKING",
}

IMPORT_MODULES = ['aerich', 'aerich.cli', 'aerich.coder', 'aerich.ddl', 'aerich.ddl.mysql', 'aerich.ddl.postgres', 'aerich.ddl.sqlite', 'aerich.enums', 'aerich.exceptions', 'aerich.inspectdb', 'aerich.inspectdb.mysql', 'aerich.inspectdb.postgres', 'aerich.inspectdb.sqlite', 'aerich.migrate', 'aerich.models', 'aerich.utils']
IMPORT_CHECK = r"(?<![\w.])(?:aerich)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AERICH_HELP = [
    "# aerich - مكتبة aerich للغة APL",
]

_AERICH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aerich_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AERICH_CONSTS:
        return AERICH_CONSTS[word]
    if word in AERICH_FUNCS:
        return AERICH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AERICH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AERICH_TOKEN.sub(_aerich_replace, text)
