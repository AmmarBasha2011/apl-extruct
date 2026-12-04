# مكتبة extruct للغة APL

مكتبة extruct للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `extruct`.

## التثبيت

```
عمار مكتبة تحميل extruct
```

أو من داخل مشروعك:

```apl
استورد extruct
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `extruct`، فلازم تكون متسطبة:

```
pip install extruct
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 41، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكستروكت_تول_ميتاداتا_فروم_ورل` | `extruct.tool.metadata_from_url` | دالة |
| `يكستروكت_تول_مين` | `extruct.tool.main` | دالة |
| `يكستروكت_جسونلد_جسون_لد_يكستراكتور` | `extruct.jsonld.JsonLdExtractor` | دالة |
| `يكستروكت_جسونلد_جسون_لد_يكستراكتور_يكستراكت` | `extruct.jsonld.JsonLdExtractor.extract` | دالة |
| `يكستروكت_جسونلد_جسون_لد_يكستراكتور_يكستراكت_عناصر` | `extruct.jsonld.JsonLdExtractor.extract_items` | دالة |
| `يكستروكت_دوبلينكور_جلب_لوير_اتريب` | `extruct.dublincore.get_lower_attrib` | دالة |
| `يكستروكت_دوبلينكور_دوبلين_كور_يكستراكتور` | `extruct.dublincore.DublinCoreExtractor` | دالة |
| `يكستروكت_دوبلينكور_دوبلين_كور_يكستراكتور_يكستراكت` | `extruct.dublincore.DublinCoreExtractor.extract` | دالة |
| `يكستروكت_دوبلينكور_دوبلين_كور_يكستراكتور_يكستراكت_عناصر` | `extruct.dublincore.DublinCoreExtractor.extract_items` | دالة |
| `يكستروكت_ردفا_RD_فا_يكستراكتور` | `extruct.rdfa.RDFaExtractor` | دالة |
| `يكستروكت_ردفا_RD_فا_يكستراكتور_يكستراكت` | `extruct.rdfa.RDFaExtractor.extract` | دالة |
| `يكستروكت_ردفا_RD_فا_يكستراكتور_يكستراكت_عناصر` | `extruct.rdfa.RDFaExtractor.extract_items` | دالة |
| `يكستروكت_كسملدوم_دوم_نص_نود` | `extruct.xmldom.DomTextNode` | دالة |
| `يكستروكت_كسملدوم_دوم_هتمل_ميكسين` | `extruct.xmldom.DomHtmlMixin` | دالة |
| `يكستروكت_كسملدوم_دوم_هتمل_ميكسين_توكسمل` | `extruct.xmldom.DomHtmlMixin.toxml` | دالة |
| `يكستروكت_كسملدوم_دوم_هتمل_ميكسين_جلب_اتريبوت` | `extruct.xmldom.DomHtmlMixin.getAttribute` | دالة |
| `يكستروكت_كسملدوم_دوم_هتمل_ميكسين_جلب_يليمينت_حسب_يد` | `extruct.xmldom.DomHtmlMixin.getElementById` | دالة |
| `يكستروكت_كسملدوم_دوم_هتمل_ميكسين_جلب_يليمينتس_حسب_تاج_اسم` | `extruct.xmldom.DomHtmlMixin.getElementsByTagName` | دالة |
| `يكستروكت_كسملدوم_دوم_هتمل_ميكسين_ضبط_اتريبوت` | `extruct.xmldom.DomHtmlMixin.setAttribute` | دالة |
| `يكستروكت_كسملدوم_دوم_هتمل_ميكسين_كلون_نود` | `extruct.xmldom.DomHtmlMixin.cloneNode` | دالة |
| `يكستروكت_كسملدوم_دوم_هتمل_ميكسين_يملك_اتريبوت` | `extruct.xmldom.DomHtmlMixin.hasAttribute` | دالة |
| `يكستروكت_كسملدوم_دوم_هتمل_يليمينت_كلاس_لوكوب` | `extruct.xmldom.DomHtmlElementClassLookup` | دالة |
| `يكستروكت_كسملدوم_دوم_هتمل_يليمينت_كلاس_لوكوب_لوكوب` | `extruct.xmldom.DomHtmlElementClassLookup.lookup` | دالة |
| `يكستروكت_كسملدوم_دوم_يليمينت_ونيكود_نتيجة` | `extruct.xmldom.DomElementUnicodeResult` | دالة |
| `يكستروكت_كسملدوم_كسمل_دوم_HTML_بارسير` | `extruct.xmldom.XmlDomHTMLParser` | دالة |
| `يكستروكت_كسملدوم_لكسمل_دوم_نود_نوع` | `extruct.xmldom.lxmlDomNodeType` | دالة |
| `يكستروكت_ميكروفورمات_ميكروفورمات_يكستراكتور` | `extruct.microformat.MicroformatExtractor` | دالة |
| `يكستروكت_ميكروفورمات_ميكروفورمات_يكستراكتور_يكستراكت` | `extruct.microformat.MicroformatExtractor.extract` | دالة |
| `يكستروكت_ميكروفورمات_ميكروفورمات_يكستراكتور_يكستراكت_عناصر` | `extruct.microformat.MicroformatExtractor.extract_items` | دالة |
| `يكستروكت_و_3_كميكروداتا_لكسمل_ميكروداتا_يكستراكتور` | `extruct.w3cmicrodata.LxmlMicrodataExtractor` | دالة |
| `يكستروكت_و_3_كميكروداتا_لكسمل_ميكروداتا_يكستراكتور_جلب_دوسيد` | `extruct.w3cmicrodata.LxmlMicrodataExtractor.get_docid` | دالة |
| `يكستروكت_و_3_كميكروداتا_لكسمل_ميكروداتا_يكستراكتور_يكستراكت` | `extruct.w3cmicrodata.LxmlMicrodataExtractor.extract` | دالة |
| `يكستروكت_و_3_كميكروداتا_لكسمل_ميكروداتا_يكستراكتور_يكستراكت_عناصر` | `extruct.w3cmicrodata.LxmlMicrodataExtractor.extract_items` | دالة |
| `يكستروكت_وبينجراف_افتح_جراف_يكستراكتور` | `extruct.opengraph.OpenGraphExtractor` | دالة |
| `يكستروكت_وبينجراف_افتح_جراف_يكستراكتور_جلب_ناميسباسيس` | `extruct.opengraph.OpenGraphExtractor.get_namespaces` | دالة |
| `يكستروكت_وبينجراف_افتح_جراف_يكستراكتور_يكستراكت` | `extruct.opengraph.OpenGraphExtractor.extract` | دالة |
| `يكستروكت_وبينجراف_افتح_جراف_يكستراكتور_يكستراكت_عناصر` | `extruct.opengraph.OpenGraphExtractor.extract_items` | دالة |
| `يكستروكت_وتيلس_بارس_كسملدوم_هتمل` | `extruct.utils.parse_xmldom_html` | دالة |
| `يكستروكت_وتيلس_بارس_هتمل` | `extruct.utils.parse_html` | دالة |
| `يكستروكت_ونيفورم_سطّح_قاموس` | `extruct.uniform.flatten_dict` | دالة |
| `يكستروكت_ونيفورم_ينفير_كونتيكست` | `extruct.uniform.infer_context` | دالة |
| `يكستروكت_كسملدوم_دوم_نص_نود_CDATA_سيكتيون_NODE` | `extruct.xmldom.DomTextNode.CDATA_SECTION_NODE` | ثابت |
| `يكستروكت_كسملدوم_دوم_نص_نود_TEXT_NODE` | `extruct.xmldom.DomTextNode.TEXT_NODE` | ثابت |
| `يكستروكت_كسملدوم_دوم_نص_نود_يليمينت_NODE` | `extruct.xmldom.DomTextNode.ELEMENT_NODE` | ثابت |
| `يكستروكت_كسملدوم_دوم_هتمل_ميكسين_CDATA_سيكتيون_NODE` | `extruct.xmldom.DomHtmlMixin.CDATA_SECTION_NODE` | ثابت |
| `يكستروكت_كسملدوم_دوم_هتمل_ميكسين_TEXT_NODE` | `extruct.xmldom.DomHtmlMixin.TEXT_NODE` | ثابت |
| `يكستروكت_كسملدوم_دوم_هتمل_ميكسين_يليمينت_NODE` | `extruct.xmldom.DomHtmlMixin.ELEMENT_NODE` | ثابت |
| `يكستروكت_كسملدوم_دوم_يليمينت_ونيكود_نتيجة_CDATA_سيكتيون_NODE` | `extruct.xmldom.DomElementUnicodeResult.CDATA_SECTION_NODE` | ثابت |
| `يكستروكت_كسملدوم_دوم_يليمينت_ونيكود_نتيجة_TEXT_NODE` | `extruct.xmldom.DomElementUnicodeResult.TEXT_NODE` | ثابت |
| `يكستروكت_كسملدوم_دوم_يليمينت_ونيكود_نتيجة_يليمينت_NODE` | `extruct.xmldom.DomElementUnicodeResult.ELEMENT_NODE` | ثابت |
