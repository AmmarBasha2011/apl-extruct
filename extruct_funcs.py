"""مولّد تلقائياً — مكتبة extruct لـ APL.

مكتبة extruct للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية extruct، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EXTRUCT_FUNCS = {
    "يكستروكت_تول_ميتاداتا_فروم_ورل": "extruct.tool.metadata_from_url",
    "يكستروكت_تول_مين": "extruct.tool.main",
    "يكستروكت_جسونلد_جسون_لد_يكستراكتور": "extruct.jsonld.JsonLdExtractor",
    "يكستروكت_جسونلد_جسون_لد_يكستراكتور_يكستراكت": "extruct.jsonld.JsonLdExtractor.extract",
    "يكستروكت_جسونلد_جسون_لد_يكستراكتور_يكستراكت_عناصر": "extruct.jsonld.JsonLdExtractor.extract_items",
    "يكستروكت_دوبلينكور_جلب_لوير_اتريب": "extruct.dublincore.get_lower_attrib",
    "يكستروكت_دوبلينكور_دوبلين_كور_يكستراكتور": "extruct.dublincore.DublinCoreExtractor",
    "يكستروكت_دوبلينكور_دوبلين_كور_يكستراكتور_يكستراكت": "extruct.dublincore.DublinCoreExtractor.extract",
    "يكستروكت_دوبلينكور_دوبلين_كور_يكستراكتور_يكستراكت_عناصر": "extruct.dublincore.DublinCoreExtractor.extract_items",
    "يكستروكت_ردفا_RD_فا_يكستراكتور": "extruct.rdfa.RDFaExtractor",
    "يكستروكت_ردفا_RD_فا_يكستراكتور_يكستراكت": "extruct.rdfa.RDFaExtractor.extract",
    "يكستروكت_ردفا_RD_فا_يكستراكتور_يكستراكت_عناصر": "extruct.rdfa.RDFaExtractor.extract_items",
    "يكستروكت_كسملدوم_دوم_نص_نود": "extruct.xmldom.DomTextNode",
    "يكستروكت_كسملدوم_دوم_هتمل_ميكسين": "extruct.xmldom.DomHtmlMixin",
    "يكستروكت_كسملدوم_دوم_هتمل_ميكسين_توكسمل": "extruct.xmldom.DomHtmlMixin.toxml",
    "يكستروكت_كسملدوم_دوم_هتمل_ميكسين_جلب_اتريبوت": "extruct.xmldom.DomHtmlMixin.getAttribute",
    "يكستروكت_كسملدوم_دوم_هتمل_ميكسين_جلب_يليمينت_حسب_يد": "extruct.xmldom.DomHtmlMixin.getElementById",
    "يكستروكت_كسملدوم_دوم_هتمل_ميكسين_جلب_يليمينتس_حسب_تاج_اسم": "extruct.xmldom.DomHtmlMixin.getElementsByTagName",
    "يكستروكت_كسملدوم_دوم_هتمل_ميكسين_ضبط_اتريبوت": "extruct.xmldom.DomHtmlMixin.setAttribute",
    "يكستروكت_كسملدوم_دوم_هتمل_ميكسين_كلون_نود": "extruct.xmldom.DomHtmlMixin.cloneNode",
    "يكستروكت_كسملدوم_دوم_هتمل_ميكسين_يملك_اتريبوت": "extruct.xmldom.DomHtmlMixin.hasAttribute",
    "يكستروكت_كسملدوم_دوم_هتمل_يليمينت_كلاس_لوكوب": "extruct.xmldom.DomHtmlElementClassLookup",
    "يكستروكت_كسملدوم_دوم_هتمل_يليمينت_كلاس_لوكوب_لوكوب": "extruct.xmldom.DomHtmlElementClassLookup.lookup",
    "يكستروكت_كسملدوم_دوم_يليمينت_ونيكود_نتيجة": "extruct.xmldom.DomElementUnicodeResult",
    "يكستروكت_كسملدوم_كسمل_دوم_HTML_بارسير": "extruct.xmldom.XmlDomHTMLParser",
    "يكستروكت_كسملدوم_لكسمل_دوم_نود_نوع": "extruct.xmldom.lxmlDomNodeType",
    "يكستروكت_ميكروفورمات_ميكروفورمات_يكستراكتور": "extruct.microformat.MicroformatExtractor",
    "يكستروكت_ميكروفورمات_ميكروفورمات_يكستراكتور_يكستراكت": "extruct.microformat.MicroformatExtractor.extract",
    "يكستروكت_ميكروفورمات_ميكروفورمات_يكستراكتور_يكستراكت_عناصر": "extruct.microformat.MicroformatExtractor.extract_items",
    "يكستروكت_و_3_كميكروداتا_لكسمل_ميكروداتا_يكستراكتور": "extruct.w3cmicrodata.LxmlMicrodataExtractor",
    "يكستروكت_و_3_كميكروداتا_لكسمل_ميكروداتا_يكستراكتور_جلب_دوسيد": "extruct.w3cmicrodata.LxmlMicrodataExtractor.get_docid",
    "يكستروكت_و_3_كميكروداتا_لكسمل_ميكروداتا_يكستراكتور_يكستراكت": "extruct.w3cmicrodata.LxmlMicrodataExtractor.extract",
    "يكستروكت_و_3_كميكروداتا_لكسمل_ميكروداتا_يكستراكتور_يكستراكت_عناصر": "extruct.w3cmicrodata.LxmlMicrodataExtractor.extract_items",
    "يكستروكت_وبينجراف_افتح_جراف_يكستراكتور": "extruct.opengraph.OpenGraphExtractor",
    "يكستروكت_وبينجراف_افتح_جراف_يكستراكتور_جلب_ناميسباسيس": "extruct.opengraph.OpenGraphExtractor.get_namespaces",
    "يكستروكت_وبينجراف_افتح_جراف_يكستراكتور_يكستراكت": "extruct.opengraph.OpenGraphExtractor.extract",
    "يكستروكت_وبينجراف_افتح_جراف_يكستراكتور_يكستراكت_عناصر": "extruct.opengraph.OpenGraphExtractor.extract_items",
    "يكستروكت_وتيلس_بارس_كسملدوم_هتمل": "extruct.utils.parse_xmldom_html",
    "يكستروكت_وتيلس_بارس_هتمل": "extruct.utils.parse_html",
    "يكستروكت_ونيفورم_سطّح_قاموس": "extruct.uniform.flatten_dict",
    "يكستروكت_ونيفورم_ينفير_كونتيكست": "extruct.uniform.infer_context",
}

EXTRUCT_CONSTS = {
    "يكستروكت_كسملدوم_دوم_نص_نود_CDATA_سيكتيون_NODE": "extruct.xmldom.DomTextNode.CDATA_SECTION_NODE",
    "يكستروكت_كسملدوم_دوم_نص_نود_TEXT_NODE": "extruct.xmldom.DomTextNode.TEXT_NODE",
    "يكستروكت_كسملدوم_دوم_نص_نود_يليمينت_NODE": "extruct.xmldom.DomTextNode.ELEMENT_NODE",
    "يكستروكت_كسملدوم_دوم_هتمل_ميكسين_CDATA_سيكتيون_NODE": "extruct.xmldom.DomHtmlMixin.CDATA_SECTION_NODE",
    "يكستروكت_كسملدوم_دوم_هتمل_ميكسين_TEXT_NODE": "extruct.xmldom.DomHtmlMixin.TEXT_NODE",
    "يكستروكت_كسملدوم_دوم_هتمل_ميكسين_يليمينت_NODE": "extruct.xmldom.DomHtmlMixin.ELEMENT_NODE",
    "يكستروكت_كسملدوم_دوم_يليمينت_ونيكود_نتيجة_CDATA_سيكتيون_NODE": "extruct.xmldom.DomElementUnicodeResult.CDATA_SECTION_NODE",
    "يكستروكت_كسملدوم_دوم_يليمينت_ونيكود_نتيجة_TEXT_NODE": "extruct.xmldom.DomElementUnicodeResult.TEXT_NODE",
    "يكستروكت_كسملدوم_دوم_يليمينت_ونيكود_نتيجة_يليمينت_NODE": "extruct.xmldom.DomElementUnicodeResult.ELEMENT_NODE",
}

IMPORT_MODULES = ['extruct', 'extruct.dublincore', 'extruct.jsonld', 'extruct.microformat', 'extruct.opengraph', 'extruct.rdfa', 'extruct.tool', 'extruct.uniform', 'extruct.utils', 'extruct.w3cmicrodata', 'extruct.xmldom']
IMPORT_CHECK = r"(?<![\w.])(?:extruct)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EXTRUCT_HELP = [
    "# extruct - مكتبة extruct للغة APL",
]

_EXTRUCT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _extruct_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EXTRUCT_CONSTS:
        return EXTRUCT_CONSTS[word]
    if word in EXTRUCT_FUNCS:
        return EXTRUCT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EXTRUCT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EXTRUCT_TOKEN.sub(_extruct_replace, text)
