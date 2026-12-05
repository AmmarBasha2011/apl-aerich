# مكتبة aerich للغة APL

مكتبة aerich للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aerich`.

## التثبيت

```
عمار مكتبة تحميل aerich
```

أو من داخل مشروعك:

```apl
استورد aerich
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aerich`، فلازم تكون متسطبة:

```
pip install aerich
```

## الكلمات اللي بتضيفها

**150 عنصراً عربياً** (الدوال: 137، الثوابت: 13).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ايريتش_تورتويس_كونتيكست` | `aerich.TortoiseContext` | دالة |
| `ايريتش_تورتويس_كونتيكست_اكلوس` | `aerich.TortoiseContext.aclose` | دالة |
| `ايريتش_تورتويس_كونتيكست_ينيت` | `aerich.TortoiseContext.init` | دالة |
| `ايريتش_دل_أساس_DDL` | `aerich.ddl.BaseDDL` | دالة |
| `ايريتش_دل_أساس_DDL_أسقط_تابل` | `aerich.ddl.BaseDDL.drop_table` | دالة |
| `ايريتش_دل_أساس_DDL_أسقط_فريد_كونسترينت` | `aerich.ddl.BaseDDL.drop_unique_constraint` | دالة |
| `ايريتش_دل_أساس_DDL_أسقط_فك` | `aerich.ddl.BaseDDL.drop_fk` | دالة |
| `ايريتش_دل_أساس_DDL_أسقط_فهرس` | `aerich.ddl.BaseDDL.drop_index` | دالة |
| `ايريتش_دل_أساس_DDL_أسقط_فهرس_حسب_اسم` | `aerich.ddl.BaseDDL.drop_index_by_name` | دالة |
| `ايريتش_دل_أساس_DDL_أسقط_كولومن` | `aerich.ddl.BaseDDL.drop_column` | دالة |
| `ايريتش_دل_أساس_DDL_أسقط_م_2_م` | `aerich.ddl.BaseDDL.drop_m2m` | دالة |
| `ايريتش_دل_أساس_DDL_أضف_فك` | `aerich.ddl.BaseDDL.add_fk` | دالة |
| `ايريتش_دل_أساس_DDL_أضف_فهرس` | `aerich.ddl.BaseDDL.add_index` | دالة |
| `ايريتش_دل_أساس_DDL_أضف_كولومن` | `aerich.ddl.BaseDDL.add_column` | دالة |
| `ايريتش_دل_أساس_DDL_إنشاء_تابل` | `aerich.ddl.BaseDDL.create_table` | دالة |
| `ايريتش_دل_أساس_DDL_إنشاء_م_2_م` | `aerich.ddl.BaseDDL.create_m2m` | دالة |
| `ايريتش_دل_أساس_DDL_التير_كولومن_افتراضي` | `aerich.ddl.BaseDDL.alter_column_default` | دالة |
| `ايريتش_دل_أساس_DDL_التير_كولومن_نول` | `aerich.ddl.BaseDDL.alter_column_null` | دالة |
| `ايريتش_دل_أساس_DDL_التير_ينديكسيد_كولومن_فريد` | `aerich.ddl.BaseDDL.alter_indexed_column_unique` | دالة |
| `ايريتش_دل_أساس_DDL_تشانج_كولومن` | `aerich.ddl.BaseDDL.change_column` | دالة |
| `ايريتش_دل_أساس_DDL_جلب_تابل_اسم` | `aerich.ddl.BaseDDL.get_table_name` | دالة |
| `ايريتش_دل_أساس_DDL_رينام_تابل` | `aerich.ddl.BaseDDL.rename_table` | دالة |
| `ايريتش_دل_أساس_DDL_رينام_كولومن` | `aerich.ddl.BaseDDL.rename_column` | دالة |
| `ايريتش_دل_أساس_DDL_شاولد_أضف_فريد_فهرس_وهين_ادينج_كولومن` | `aerich.ddl.BaseDDL.should_add_unique_index_when_adding_column` | دالة |
| `ايريتش_دل_أساس_DDL_ضبط_كومينت` | `aerich.ddl.BaseDDL.set_comment` | دالة |
| `ايريتش_دل_أساس_DDL_موديفي_كولومن` | `aerich.ddl.BaseDDL.modify_column` | دالة |
| `ايريتش_دل_بوستجريس_بوستجريس_DDL` | `aerich.ddl.postgres.PostgresDDL` | دالة |
| `ايريتش_دل_بوستجريس_بوستجريس_DDL_أسقط_فريد_فهرس` | `aerich.ddl.postgres.PostgresDDL.drop_unique_index` | دالة |
| `ايريتش_دل_بوستجريس_بوستجريس_DDL_التير_كولومن_نول` | `aerich.ddl.postgres.PostgresDDL.alter_column_null` | دالة |
| `ايريتش_دل_بوستجريس_بوستجريس_DDL_ضبط_كومينت` | `aerich.ddl.postgres.PostgresDDL.set_comment` | دالة |
| `ايريتش_دل_بوستجريس_بوستجريس_DDL_موديفي_كولومن` | `aerich.ddl.postgres.PostgresDDL.modify_column` | دالة |
| `ايريتش_دل_سقليت_سقليت_DDL` | `aerich.ddl.sqlite.SqliteDDL` | دالة |
| `ايريتش_دل_سقليت_سقليت_DDL_التير_كولومن_افتراضي` | `aerich.ddl.sqlite.SqliteDDL.alter_column_default` | دالة |
| `ايريتش_دل_سقليت_سقليت_DDL_التير_كولومن_نول` | `aerich.ddl.sqlite.SqliteDDL.alter_column_null` | دالة |
| `ايريتش_دل_سقليت_سقليت_DDL_ضبط_كومينت` | `aerich.ddl.sqlite.SqliteDDL.set_comment` | دالة |
| `ايريتش_دل_سقليت_سقليت_DDL_موديفي_كولومن` | `aerich.ddl.sqlite.SqliteDDL.modify_column` | دالة |
| `ايريتش_دل_ميسقل_ميسقل_DDL` | `aerich.ddl.mysql.MysqlDDL` | دالة |
| `ايريتش_دل_ميسقل_ميسقل_DDL_التير_ينديكسيد_كولومن_فريد` | `aerich.ddl.mysql.MysqlDDL.alter_indexed_column_unique` | دالة |
| `ايريتش_كلي_مين` | `aerich.cli.main` | دالة |
| `ايريتش_كودير_جسون_ينكودير` | `aerich.coder.JsonEncoder` | دالة |
| `ايريتش_كودير_جسون_ينكودير_افتراضي` | `aerich.coder.JsonEncoder.default` | دالة |
| `ايريتش_كودير_حمّل_فهرس` | `aerich.coder.load_index` | دالة |
| `ايريتش_كودير_ديكودير` | `aerich.coder.decoder` | دالة |
| `ايريتش_كودير_وبجيكت_هوك` | `aerich.coder.object_hook` | دالة |
| `ايريتش_كودير_ينكودير` | `aerich.coder.encoder` | دالة |
| `ايريتش_كوماند` | `aerich.Command` | دالة |
| `ايريتش_كوماند_أغلق` | `aerich.Command.close` | دالة |
| `ايريتش_كوماند_جلب_ابليد_ميجراتيونس` | `aerich.Command.get_applied_migrations` | دالة |
| `ايريتش_كوماند_دونجراد` | `aerich.Command.downgrade` | دالة |
| `ايريتش_كوماند_فيكس_ميجراتيونس` | `aerich.Command.fix_migrations` | دالة |
| `ايريتش_كوماند_قائمة_ابليد` | `aerich.Command.list_applied` | دالة |
| `ايريتش_كوماند_ميجرات` | `aerich.Command.migrate` | دالة |
| `ايريتش_كوماند_هيدس` | `aerich.Command.heads` | دالة |
| `ايريتش_كوماند_هيستوري` | `aerich.Command.history` | دالة |
| `ايريتش_كوماند_وبجراد` | `aerich.Command.upgrade` | دالة |
| `ايريتش_كوماند_ينسبيكتدب` | `aerich.Command.inspectdb` | دالة |
| `ايريتش_كوماند_ينيت` | `aerich.Command.init` | دالة |
| `ايريتش_كوماند_ينيت_دب` | `aerich.Command.init_db` | دالة |
| `ايريتش_كوماند_ينيت_ميجراتيونس` | `aerich.Command.init_migrations` | دالة |
| `ايريتش_موديلس_ايريتش` | `aerich.models.Aerich` | دالة |
| `ايريتش_ميجرات_ميجرات` | `aerich.migrate.Migrate` | دالة |
| `ايريتش_ميجرات_ميجرات_أسقط_م_2_م` | `aerich.migrate.Migrate.drop_m2m` | دالة |
| `ايريتش_ميجرات_ميجرات_أسقط_موديل` | `aerich.migrate.Migrate.drop_model` | دالة |
| `ايريتش_ميجرات_ميجرات_أضف_موديل` | `aerich.migrate.Migrate.add_model` | دالة |
| `ايريتش_ميجرات_ميجرات_إنشاء_م_2_م` | `aerich.migrate.Migrate.create_m2m` | دالة |
| `ايريتش_ميجرات_ميجرات_بويلد_ميجراتيون_ملف_نص` | `aerich.migrate.Migrate.build_migration_file_text` | دالة |
| `ايريتش_ميجرات_ميجرات_جلب_آخر_فيرسيون` | `aerich.migrate.Migrate.get_last_version` | دالة |
| `ايريتش_ميجرات_ميجرات_جلب_آخر_فيرسيون_ملف` | `aerich.migrate.Migrate.get_last_version_file` | دالة |
| `ايريتش_ميجرات_ميجرات_جلب_آخر_فيرسيون_مودول` | `aerich.migrate.Migrate.get_last_version_module` | دالة |
| `ايريتش_ميجرات_ميجرات_جلب_فيلد_حسب_اسم` | `aerich.migrate.Migrate.get_field_by_name` | دالة |
| `ايريتش_ميجرات_ميجرات_جلب_كل_فيرسيون_فيليس` | `aerich.migrate.Migrate.get_all_version_files` | دالة |
| `ايريتش_ميجرات_ميجرات_جلب_كل_فيرسيون_مودوليس` | `aerich.migrate.Migrate.get_all_version_modules` | دالة |
| `ايريتش_ميجرات_ميجرات_جلب_ميجراتيون_دير` | `aerich.migrate.Migrate.get_migration_dir` | دالة |
| `ايريتش_ميجرات_ميجرات_جلب_ميجراتيون_معلومات_فور_ملف` | `aerich.migrate.Migrate.get_migration_info_for_file` | دالة |
| `ايريتش_ميجرات_ميجرات_جينيرات_فيرسيون` | `aerich.migrate.Migrate.generate_version` | دالة |
| `ايريتش_ميجرات_ميجرات_حمّل_دل_كلاس` | `aerich.migrate.Migrate.load_ddl_class` | دالة |
| `ايريتش_ميجرات_ميجرات_ديف_موديلس` | `aerich.migrate.Migrate.diff_models` | دالة |
| `ايريتش_ميجرات_ميجرات_رينام_تابل` | `aerich.migrate.Migrate.rename_table` | دالة |
| `ايريتش_ميجرات_ميجرات_سيتشو_وارنينج` | `aerich.migrate.Migrate.secho_warning` | دالة |
| `ايريتش_ميجرات_ميجرات_فيكس_ميجراتيونس` | `aerich.migrate.Migrate.fix_migrations` | دالة |
| `ايريتش_ميجرات_ميجرات_ميجرات` | `aerich.migrate.Migrate.migrate` | دالة |
| `ايريتش_ميجرات_ميجرات_يتشو_عند_احذف_يجنور` | `aerich.migrate.Migrate.echo_on_delete_ignore` | دالة |
| `ايريتش_ميجرات_ميجرات_ينيت` | `aerich.migrate.Migrate.init` | دالة |
| `ايريتش_ميجرات_ميجراتيون_ملف` | `aerich.migrate.MigrationFile` | دالة |
| `ايريتش_وتيلس_أضف_سرك_مسار` | `aerich.utils.add_src_path` | دالة |
| `ايريتش_وتيلس_بي_مودول_مسار` | `aerich.utils.py_module_path` | دالة |
| `ايريتش_وتيلس_جلب_اب_كونيكتيون` | `aerich.utils.get_app_connection` | دالة |
| `ايريتش_وتيلس_جلب_اب_كونيكتيون_اسم` | `aerich.utils.get_app_connection_name` | دالة |
| `ايريتش_وتيلس_جلب_تورتويس_إعداد` | `aerich.utils.get_tortoise_config` | دالة |
| `ايريتش_وتيلس_جلب_فورماتيد_كومبريسيد_بيانات` | `aerich.utils.get_formatted_compressed_data` | دالة |
| `ايريتش_وتيلس_جلب_قاموس_ديف_حسب_مفتاح` | `aerich.utils.get_dict_diff_by_key` | دالة |
| `ايريتش_وتيلس_جلب_موديلس_ديسكريب` | `aerich.utils.get_models_describe` | دالة |
| `ايريتش_وتيلس_حمّل_تورتويس_إعداد` | `aerich.utils.load_tortoise_config` | دالة |
| `ايريتش_وتيلس_ديكومبريس_قاموس` | `aerich.utils.decompress_dict` | دالة |
| `ايريتش_وتيلس_شغّل_اسينك` | `aerich.utils.run_async` | دالة |
| `ايريتش_وتيلس_كومبريس_قاموس` | `aerich.utils.compress_dict` | دالة |
| `ايريتش_وتيلس_ملف_مودول_معلومات` | `aerich.utils.file_module_info` | دالة |
| `ايريتش_وتيلس_هل_افتراضي_فونكتيون` | `aerich.utils.is_default_function` | دالة |
| `ايريتش_وتيلس_يمبورت_بي_ملف` | `aerich.utils.import_py_file` | دالة |
| `ايريتش_وتيلس_يمبورت_بي_مودول` | `aerich.utils.import_py_module` | دالة |
| `ايريتش_يكسيبتيونس_ايريتش_خطأ` | `aerich.exceptions.AerichError` | دالة |
| `ايريتش_يكسيبتيونس_دونجراد_خطأ` | `aerich.exceptions.DowngradeError` | دالة |
| `ايريتش_يكسيبتيونس_نوت_سوبورت_خطأ` | `aerich.exceptions.NotSupportError` | دالة |
| `ايريتش_يكسيبتيونس_نوت_ينيتيد_خطأ` | `aerich.exceptions.NotInitedError` | دالة |
| `ايريتش_ينسبيكتدب_بوستجريس_ينسبيكت_بوستجريس` | `aerich.inspectdb.postgres.InspectPostgres` | دالة |
| `ايريتش_ينسبيكتدب_بوستجريس_ينسبيكت_بوستجريس_جلب_كل_تابليس` | `aerich.inspectdb.postgres.InspectPostgres.get_all_tables` | دالة |
| `ايريتش_ينسبيكتدب_بوستجريس_ينسبيكت_بوستجريس_جلب_كولومنس` | `aerich.inspectdb.postgres.InspectPostgres.get_columns` | دالة |
| `ايريتش_ينسبيكتدب_سقليت_ينسبيكت_SQ_ليت` | `aerich.inspectdb.sqlite.InspectSQLite` | دالة |
| `ايريتش_ينسبيكتدب_سقليت_ينسبيكت_SQ_ليت_جلب_كل_تابليس` | `aerich.inspectdb.sqlite.InspectSQLite.get_all_tables` | دالة |
| `ايريتش_ينسبيكتدب_سقليت_ينسبيكت_SQ_ليت_جلب_كولومنس` | `aerich.inspectdb.sqlite.InspectSQLite.get_columns` | دالة |
| `ايريتش_ينسبيكتدب_كولومن` | `aerich.inspectdb.Column` | دالة |
| `ايريتش_ينسبيكتدب_كولومن_ترانس_افتراضي` | `aerich.inspectdb.Column.trans_default` | دالة |
| `ايريتش_ينسبيكتدب_كولومن_ترانسلات` | `aerich.inspectdb.Column.translate` | دالة |
| `ايريتش_ينسبيكتدب_كولومن_معلومات_قاموس` | `aerich.inspectdb.ColumnInfoDict` | دالة |
| `ايريتش_ينسبيكتدب_ميسقل_ينسبيكت_مي_SQL` | `aerich.inspectdb.mysql.InspectMySQL` | دالة |
| `ايريتش_ينسبيكتدب_ميسقل_ينسبيكت_مي_SQL_جلب_كل_تابليس` | `aerich.inspectdb.mysql.InspectMySQL.get_all_tables` | دالة |
| `ايريتش_ينسبيكتدب_ميسقل_ينسبيكت_مي_SQL_جلب_كولومنس` | `aerich.inspectdb.mysql.InspectMySQL.get_columns` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت` | `aerich.inspectdb.Inspect` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_بيجينت_فيلد` | `aerich.inspectdb.Inspect.bigint_field` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_بيناري_فيلد` | `aerich.inspectdb.Inspect.binary_field` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_تاريخ_فيلد` | `aerich.inspectdb.Inspect.date_field` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_تاريخ_ووقت_فيلد` | `aerich.inspectdb.Inspect.datetime_field` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_جسون_فيلد` | `aerich.inspectdb.Inspect.json_field` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_جلب_فيلد_نص` | `aerich.inspectdb.Inspect.get_field_string` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_جلب_كل_تابليس` | `aerich.inspectdb.Inspect.get_all_tables` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_جلب_كولومنس` | `aerich.inspectdb.Inspect.get_columns` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_حرف_فيلد` | `aerich.inspectdb.Inspect.char_field` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_ديسيمال_فيلد` | `aerich.inspectdb.Inspect.decimal_field` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_سمالينت_فيلد` | `aerich.inspectdb.Inspect.smallint_field` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_صحيح_فيلد` | `aerich.inspectdb.Inspect.int_field` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_عشري_فيلد` | `aerich.inspectdb.Inspect.float_field` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_منطقي_فيلد` | `aerich.inspectdb.Inspect.bool_field` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_نص_فيلد` | `aerich.inspectdb.Inspect.text_field` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_وقت_فيلد` | `aerich.inspectdb.Inspect.time_field` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_ويد_فيلد` | `aerich.inspectdb.Inspect.uuid_field` | دالة |
| `ايريتش_ينسبيكتدب_ينسبيكت_ينسبيكت` | `aerich.inspectdb.Inspect.inspect` | دالة |
| `ايريتش_ينومس_كولور` | `aerich.enums.Color` | دالة |
| `ايريتش_TYPE_تشيكينج` | `aerich.TYPE_CHECKING` | ثابت |
| `ايريتش_دل_TYPE_تشيكينج` | `aerich.ddl.TYPE_CHECKING` | ثابت |
| `ايريتش_دل_أساس_DDL_دياليكت` | `aerich.ddl.BaseDDL.DIALECT` | ثابت |
| `ايريتش_دل_بوستجريس_بوستجريس_DDL_دياليكت` | `aerich.ddl.postgres.PostgresDDL.DIALECT` | ثابت |
| `ايريتش_دل_سقليت_سقليت_DDL_دياليكت` | `aerich.ddl.sqlite.SqliteDDL.DIALECT` | ثابت |
| `ايريتش_دل_ميسقل_TYPE_تشيكينج` | `aerich.ddl.mysql.TYPE_CHECKING` | ثابت |
| `ايريتش_دل_ميسقل_ميسقل_DDL_دياليكت` | `aerich.ddl.mysql.MysqlDDL.DIALECT` | ثابت |
| `ايريتش_موديلس_MAX_APP_طول` | `aerich.models.MAX_APP_LENGTH` | ثابت |
| `ايريتش_موديلس_MAX_فيرسيون_طول` | `aerich.models.MAX_VERSION_LENGTH` | ثابت |
| `ايريتش_ميجرات_MAX_فيرسيون_طول` | `aerich.migrate.MAX_VERSION_LENGTH` | ثابت |
| `ايريتش_ميجرات_TYPE_تشيكينج` | `aerich.migrate.TYPE_CHECKING` | ثابت |
| `ايريتش_ميجرات_ميجرات_تيمبلات` | `aerich.migrate.MIGRATE_TEMPLATE` | ثابت |
| `ايريتش_ينسبيكتدب_بوستجريس_TYPE_تشيكينج` | `aerich.inspectdb.postgres.TYPE_CHECKING` | ثابت |
