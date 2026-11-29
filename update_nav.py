import os
import re

files = [
    "Inicio.html",
    "sobre mi.html",
    "asesoria.html",
    "Curso.html"
]

menu_items = [
    ("https://www.finanzascondiego.co/", "Inicio"),
    ("https://www.finanzascondiego.co/sobremi", "Mi historia"),
    ("https://www.finanzascondiego.co/curso", "Curso")
]

cta_url = "https://www.finanzascondiego.co/asesorias"
cta_name = "Quiero agendar mi asesoría"

for filename in files:
    if not os.path.exists(filename):
        continue
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.read()
    
    desktop_links = []
    mobile_links = []
    
    for link, name in menu_items:
        desktop_links.append(f'                        <a href="{link}" class="nav-link text-slate-300 hover:text-white px-1 py-1 text-sm font-medium transition-colors border-b-2 border-transparent">{name}</a>')
        mobile_links.append(f'                <a href="{link}" class="nav-link text-slate-300 hover:text-white block px-3 py-3 rounded-lg text-base font-medium hover:bg-white/5 transition-colors">{name}</a>')

    desktop_links.append(f'                        <a href="{cta_url}" class="nav-link btn-header-cta px-5 py-2.5 rounded-xl text-sm uppercase tracking-wide inline-flex items-center gap-2"><span>{cta_name}</span><i class="fas fa-arrow-right text-xs"></i></a>')
    mobile_links.append(f'                <a href="{cta_url}" class="nav-link btn-header-cta block text-center px-5 py-3.5 rounded-xl text-base uppercase tracking-wide">{cta_name}</a>')
    
    desktop_html = "\n".join(desktop_links)
    mobile_html = "\n".join(mobile_links)

    pattern_desktop = re.compile(r'(<div class="ml-10 flex items-center space-x-8" id="desktop-menu-links">)(.*?)(</div>)', re.DOTALL)
    if pattern_desktop.search(content):
        content = pattern_desktop.sub(r'\1\n' + desktop_html + r'\n                    \3', content)

    pattern_mobile = re.compile(r'(<div id="mobile-menu".*?>)(.*?)(</div>\n</nav>)', re.DOTALL)
    if pattern_mobile.search(content):
        content = pattern_mobile.sub(r'\1\n' + mobile_html + r'\n\3', content)

    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)

print("Nav script aligned with clean architecture.")

