"""Armador de blogs AmazingCare (formato Advanz 2026).

Uso: from blog_builder import *  ->  arma el body con css + bloques y ld().
Las imágenes se suben a Shopify Files antes; aquí solo se insertan por URL de CDN.
"""
import json

CDN = "https://cdn.shopify.com/s/files/1/0903/3092/3304/files/"
BASE = "https://amazingcare.cl/blogs/noticias/"

CSS = """<style>
.h2-mark { background:#0C2340; color:#fff !important; padding:0.12em 0.35em; box-decoration-break:clone; -webkit-box-decoration-break:clone; line-height:1.35; }
.intro-lede { font-size:1.12em !important; line-height:1.7 !important; background:#E6F7FD !important; border-left:4px solid #0CB7F2 !important; padding:22px 26px !important; border-radius:8px !important; margin:1rem 0 2rem 0 !important; color:#0C2340 !important; opacity:1 !important; }
.intro-lede strong { font-weight:600 !important; color:#0A4A66 !important; }
.lede-answer { font-size:1.06em !important; line-height:1.7 !important; background:#E6F7FD !important; border-left:3px solid #0CB7F2 !important; padding:20px 24px !important; border-radius:6px !important; margin:1.5rem 0 2rem 0 !important; color:#0C2340 !important; opacity:1 !important; }
.lede-answer strong { font-weight:600 !important; color:#0A4A66 !important; }
.article-content h2, .rte h2, article h2 { margin-top:3rem !important; margin-bottom:1.25rem !important; }
.article-content ul, .article-content ol, .rte ul, .rte ol, article ul, article ol { margin-top:1rem !important; margin-bottom:1.75rem !important; padding-left:1.75rem !important; }
.article-content li, .rte li, article li { margin-bottom:0.6rem !important; line-height:1.7 !important; }
.toc { background:#FAFAFA; padding:22px 30px; border-radius:12px; margin:2rem 0 3rem 0; border-left:3px solid #0CB7F2; }
.toc h3 { margin-top:0 !important; margin-bottom:1rem !important; font-size:1.05em; color:#0C2340 !important; opacity:1 !important; }
.toc ul { list-style:none !important; padding-left:0 !important; margin:0 !important; }
.toc li { padding:0.6rem 0 !important; border-bottom:1px solid #E5E5E5; margin-bottom:0 !important; }
.toc li:last-child { border-bottom:none; }
.toc a { color:#0A4A66 !important; text-decoration:none; opacity:1 !important; }
.cta-product { background:linear-gradient(135deg,#E6F7FD 0%,#F0FCFE 100%); padding:2rem 2.5rem; border-radius:16px; text-align:center; margin:2rem 0 3rem 0; border:1px solid #B8E7F5; }
.cta-product h3 { margin-top:0 !important; margin-bottom:0.75rem !important; color:#0A4A66 !important; opacity:1 !important; }
.cta-product p { font-size:1.02em !important; line-height:1.7 !important; margin-bottom:1.25rem !important; color:#0C2340 !important; opacity:1 !important; }
.btn-goal { display:inline-block; padding:0.9rem 1.6rem; background:#0CB7F2; color:#fff !important; border-radius:999px; text-decoration:none; font-weight:600; font-size:0.98em; opacity:1 !important; margin:0.35rem; }
.related-posts { margin:2.5rem 0; padding:1.75rem 2rem; background:#FAFAFA; border-radius:12px; }
.related-posts h3 { margin:0 0 1rem 0 !important; color:#0C2340 !important; opacity:1 !important; font-size:1.1em; }
.related-posts ul { list-style:none !important; padding-left:0 !important; margin:0 !important; }
.related-posts li { padding:0.75rem 0 !important; border-bottom:1px solid #E5E5E5; margin-bottom:0 !important; line-height:1.6 !important; }
.related-posts li:last-child { border-bottom:none; }
.related-posts a { color:#0A4A66 !important; opacity:1 !important; text-decoration:none; font-weight:600; }
.faq-section { background:#FAFAFA; border-radius:12px; padding:1.75rem 2rem; margin:2.5rem 0; }
.faq-section h2 { margin-top:0 !important; margin-bottom:1rem !important; }
.faq-item { border-bottom:1px solid #E5E5E5; padding:1.2rem 0; }
.faq-item:last-child { border-bottom:none; padding-bottom:0; }
.faq-item h3 { margin:0 0 0.5rem 0 !important; font-size:1.05em !important; color:#0A4A66 !important; opacity:1 !important; }
.faq-item p { margin:0 !important; line-height:1.7 !important; color:#0C2340 !important; opacity:1 !important; }
.author-box { background:#E6F7FD; border-radius:12px; padding:1.4rem 1.6rem; margin:2rem 0; }
.author-box p { margin:0 !important; line-height:1.6 !important; color:#0C2340 !important; opacity:1 !important; }
.author-box .author-name { font-weight:700; color:#0A4A66 !important; }
.medical-disclaimer { background:#FFF8E1; border-left:4px solid #FFA000; padding:1.35rem 1.6rem; border-radius:8px; font-size:0.95em; margin:2rem 0; }
.medical-disclaimer p { margin:0 !important; font-size:0.95em !important; line-height:1.65 !important; color:#5C4500 !important; opacity:1 !important; }
.medical-disclaimer strong { color:#5C4500 !important; }
.biblio { font-size:0.92em !important; color:#445468 !important; line-height:1.6 !important; }
@media (max-width:749px){
  .intro-lede { font-size:1.02em !important; padding:16px 18px !important; margin:0.75rem 0 1.5rem 0 !important; }
  .lede-answer { font-size:1em !important; padding:15px 17px !important; margin:1rem 0 1.25rem 0 !important; }
  .cta-product { padding:1.5rem 1.3rem !important; margin:1.25rem 0 2rem 0 !important; }
  .toc,.faq-section,.related-posts { padding:1.3rem 1.4rem !important; }
  .article-content h2,.rte h2,article h2 { margin-top:2.25rem !important; margin-bottom:0.9rem !important; }
}
</style>
"""

ANTO = ('<img src="' + CDN + 'antonia-quezada-nutricionista-amazing-care.jpg?v=1795094235&width=300" '
        'alt="Antonia Quezada Zavala, nutricionista deportiva de Amazing Care" width="150" height="225" '
        'style="display:block;margin:0 auto 0.75rem auto;border-radius:12px;object-fit:cover;">')


def img(f, v, alt, w, h):
    return (f'<p><img src="{CDN}{f}?v={v}&width=1200" alt="{alt}" width="{w}" height="{h}" loading="lazy" '
            'style="display:block;margin:1.5rem auto;max-width:100%;height:auto;border-radius:12px;"></p>\n')


def h2(id_, t):
    return f'<h2 id="{id_}"><span class="h2-mark">{t}</span></h2>\n'


def faqblock(faqs):
    h = '<div class="faq-section">\n<h2 id="faq">Preguntas frecuentes</h2>\n'
    for q, a in faqs:
        h += f'<div class="faq-item">\n<h3>{q}</h3>\n<p>{a}</p>\n</div>\n'
    return h + '</div>\n'


def author(cargo="Nutricionista Deportiva"):
    return (f'<div class="author-box">\n<p style="text-align: center;"><span class="author-name">{ANTO}'
            f'<br>Nta. Antonia Quezada Zavala</span><br>{cargo} · Amazing Care</p>\n</div>\n')


def disclaimer(texto):
    return f'<div class="medical-disclaimer">\n<p><strong>Aviso importante:</strong> {texto}</p>\n</div>\n'


def related(items):
    return ('<div class="related-posts">\n<h3>Sigue leyendo</h3>\n<ul>\n'
            + ''.join(f'<li><a href="{BASE}{h}">{t}</a></li>\n' for h, t in items) + '</ul>\n</div>\n')


def cta(titulo, texto, botones):
    b = ' '.join(f'<a class="btn-goal" href="{u}">{l}</a>' for l, u in botones)
    return f'<div class="cta-product">\n<h3>{titulo}</h3>\n<p>{texto}</p>\n<p>{b}</p>\n</div>\n'


def ld(title, desc, handle, crumb, about, faqs, fecha, image=None):
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc,
           "datePublished": fecha, "dateModified": fecha, "inLanguage": "es-CL",
           "author": {"@type": "Person", "name": "Antonia Quezada Zavala", "jobTitle": "Nutricionista",
                      "worksFor": {"@type": "Organization", "name": "Amazing Care"}},
           "publisher": {"@type": "Organization", "name": "Amazing Care",
                         "logo": {"@type": "ImageObject", "url": "https://amazingcare.cl/cdn/shop/files/Logo_1_transparente.png"}},
           "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + handle},
           "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".intro-lede", ".lede-answer"]},
           "about": [{"@type": "Thing", "name": x} for x in about]}
    if image:
        art["image"] = image
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": "https://amazingcare.cl/"},
        {"@type": "ListItem", "position": 2, "name": "Blog", "item": "https://amazingcare.cl/blogs/noticias"},
        {"@type": "ListItem", "position": 3, "name": crumb, "item": BASE + handle}]}
    fq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    d = lambda o: '<script type="application/ld+json">\n' + json.dumps(o, ensure_ascii=False) + '\n</script>'
    return '<p>' + d(art) + ' ' + d(bc) + ' ' + d(fq) + '</p>'
