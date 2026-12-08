"""مولّد تلقائياً — مكتبة tablediff_cli لـ APL.

مكتبة tablediff للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tablediff، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TABLEDIFF_CLI_FUNCS = {
    "تابليديف_رينديريرس_ريندير_ستشيما_ديف": "tablediff.renderers.render_schema_diff",
    "تابليديف_رينديريرس_ريندير_سوماري": "tablediff.renderers.render_summary",
    "تابليديف_رينديريرس_ريندير_سوماري_تابل": "tablediff.renderers.render_summary_table",
    "تابليديف_رينديريرس_ريندير_يد_سامبليس": "tablediff.renderers.render_id_samples",
    "تابليديف_رينديريرس_ريندير_يكستينديد_تابل": "tablediff.renderers.render_extended_table",
    "تابليديف_كلي_بويلد_بارسير": "tablediff.cli.build_parser",
    "تابليديف_كلي_مين": "tablediff.cli.main",
    "تابليديف_موديلس_تابل_ميتا": "tablediff.models.TableMeta",
    "تابليديف_موديلس_ديف_نتيجة": "tablediff.models.DiffResult",
    "تابليديف_موديلس_ستشيما_ديف_نتيجة": "tablediff.models.SchemaDiffResult",
    "تابليديف_ينجين_تابل_ديف": "tablediff.engine.table_diff",
    "تابليديف_ينجين_جلب_ستشيما": "tablediff.engine.get_schema",
    "تابليديف_ينجين_حمّل_كسف_إلى_دوكدب": "tablediff.engine.load_csv_to_duckdb",
    "تابليديف_ينجين_ستشيما_ديف": "tablediff.engine.schema_diff",
    "تابليديف_ينجين_كالكولات_ديفيرينسيس": "tablediff.engine.calculate_differences",
    "تابليديف_ينجين_كويري_تابل": "tablediff.engine.query_table",
}

TABLEDIFF_CLI_CONSTS = {
}

IMPORT_MODULES = ['tablediff', 'tablediff.cli', 'tablediff.engine', 'tablediff.models', 'tablediff.renderers']
IMPORT_CHECK = r"(?<![\w.])(?:tablediff)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TABLEDIFF_CLI_HELP = [
    "# tablediff_cli - مكتبة tablediff للغة APL",
]

_TABLEDIFF_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tablediff_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TABLEDIFF_CLI_CONSTS:
        return TABLEDIFF_CLI_CONSTS[word]
    if word in TABLEDIFF_CLI_FUNCS:
        return TABLEDIFF_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TABLEDIFF_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TABLEDIFF_CLI_TOKEN.sub(_tablediff_cli_replace, text)
