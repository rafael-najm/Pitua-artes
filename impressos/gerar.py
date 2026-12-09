"""
Impressos da Pituá para eventos: catálogo do acervo (A4), tag de embalagem (5 x 9 cm),
cartão de visita (9 x 5 cm) e letreiros (banner 60 x 90 cm, testeira 100 x 40 cm e display A4 de mesa).

Uso (na pasta do projeto):   python3 impressos/gerar.py
Precisa de: Pillow, segno e Playwright com Chromium. Os PDFs saem em impressos/saida/.
"""
import json
import re
import subprocess
import urllib.parse
from html import escape
from pathlib import Path

import segno
from PIL import Image, ImageFilter, ImageOps

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / 'impressos'
BUILD = PASTA / '.build'
SAIDA = PASTA / 'saida'
ASSETS = RAIZ / 'src' / 'assets'
FONTES = RAIZ / 'node_modules' / '@fontsource-variable'

WHATSAPP = '5521968843029'
WHATSAPP_TXT = '(21) 96884-3029'
INSTAGRAM = 'pituaartes'
SITE = 'pituaartes.com.br'
MSG = 'Olá! Conheci a Pituá no evento e quero saber mais sobre encomendas e oficinas.'
ZAP = f'https://wa.me/{WHATSAPP}?text={urllib.parse.quote(MSG)}'

CATEGORIAS = {'decoracao': 'Decoração', 'mesa': 'Mesa posta', 'judaica': 'Judaica', 'placas': 'Placas',
              'sob-medida': 'Sob medida'}


# ————————————————————————————————————————————————— dados e fotos

def pecas():
    s = (RAIZ / 'src/data/pecas.ts').read_text(encoding='utf-8')
    s = s[s.index('export const pecas'):]
    achadas = re.findall(r"slug: '([^']+)',\s*nome: '([^']+)',\s*categoria: '([^']+)',\s*resumo:\s*'((?:[^'\\]|\\.)*)'", s)
    return [dict(slug=a, nome=b, cat=c, resumo=d.replace("\\'", "'")) for a, b, c, d in achadas]


def foto(origem: Path, nome: str, largura=1000, proporcao=None, foco=(0.5, 0.5)) -> str:
    BUILD.mkdir(parents=True, exist_ok=True)
    destino = BUILD / f'{nome}.jpg'
    if not destino.exists():
        im = ImageOps.exif_transpose(Image.open(origem)).convert('RGB')
        if proporcao:
            im = ImageOps.fit(im, (largura, round(largura / proporcao)), Image.LANCZOS, centering=foco)
        else:
            im.thumbnail((largura, largura * 2), Image.LANCZOS)
        im.save(destino, quality=88, optimize=True)
    return destino.as_uri()


def peca(slug, n=1, **kw):
    return foto(ASSETS / 'pecas' / slug / f'{n:02d}.jpg', f'{slug}-{n}', **kw)


def logo(escuro=False, grande=False):
    """O logo do site tem 790 px; para o letreiro, ampliamos 4x com nitidez (o ideal é o arquivo original do logo)."""
    nome = 'pitua-logo-escuro' if escuro else 'pitua-logo'
    if not grande:
        return (ASSETS / 'marca' / f'{nome}.png').as_uri()
    destino = BUILD / f'{nome}-4x.png'
    if not destino.exists():
        BUILD.mkdir(parents=True, exist_ok=True)
        im = Image.open(ASSETS / 'marca' / f'{nome}.png').convert('RGBA')
        im = im.resize((im.width * 4, im.height * 4), Image.LANCZOS)
        r, g, b, a = im.split()
        rgb = Image.merge('RGB', (r, g, b)).filter(ImageFilter.UnsharpMask(radius=3, percent=70, threshold=2))
        Image.merge('RGBA', (*rgb.split(), a)).save(destino)
    return destino.as_uri()


def qr(cor='#174b83'):
    return segno.make(ZAP, error='m').svg_inline(dark=cor, scale=10, border=0, omitsize=True)


# ————————————————————————————————————————————————— catálogo: livro de arte A4, uma peça por página

BEBE = ['conjunto-quarto-do-bebe-menino-rafa', 'abajur-menino-rafa', 'conjunto-quarto-do-bebe-abelha-mel',
        'moringa-abelha-mel', 'potinhos-coruja', 'trio-de-corujas']
JUDAICA_EXTRA = ['casticais-turquesa']


def descricoes():
    s = (RAIZ / 'src/data/pecas.ts').read_text(encoding='utf-8')
    s = s[s.index('export const pecas'):]
    out = {}
    for b in re.split(r"\n  \{\n", s)[1:]:
        m = re.search(r"slug: '([^']+)'", b)
        d = re.search(r"descricao: \[(.*?)\]", b, re.S)
        if m and d:
            out[m.group(1)] = [x.replace("\\'", "'") for x in re.findall(r"'((?:[^'\\]|\\.)*)'", d.group(1))]
    return out


def n_fotos(slug):
    return len(list((ASSETS / 'pecas' / slug).glob('*.jpg')))


def abertura(img, eyebrow, titulo, texto, foco=(0.5, 0.5)):
    return f'''
    <section class="pg a4 abertura"><img class="cheia" src="{img}" alt="">
      <div class="bloco"><p class="eyebrow">{eyebrow}</p><h2 class="titulo">{titulo}</h2><p class="texto">{texto}</p></div>
    </section>'''


def catalogo():
    lista = pecas()
    desc = descricoes()
    por = {p['slug']: p for p in lista}
    paginas = []
    A4 = 210 / 297

    def ed(nome, foco=(0.5, 0.5)):
        return foto(ASSETS / 'editorial' / f'{nome}.jpg', f'ed-{nome}', largura=1700, proporcao=A4, foco=foco)

    def pc(slug, n=1, foco=(0.5, 0.5)):
        return foto(ASSETS / 'pecas' / slug / f'{n:02d}.jpg', f'pg-{slug}-{n}', largura=1700, proporcao=A4, foco=foco)

    # capa
    paginas.append(f'''
    <section class="pg a4 abertura capa-livro"><img class="cheia" src="{ed('hero-tucano', (0.45, 0.5))}" alt="">
      <div class="faixa-logo"><img src="{logo()}" alt="Pituá"></div>
      <div class="bloco"><p class="eyebrow">Acervo · Arte sob encomenda</p>
      <h1 class="titulo">Porcelana<br><em>pintada à mão</em></h1>
      <p class="texto">Peças únicas que inspiram a sua.</p></div>
    </section>''')

    # a artista
    paginas.append(abertura(ed('0Q2A5605', (0.5, 0.35)), 'A artista',
        'Uma vida inteira <em>com o pincel na mão</em>',
        'A avó pintava porcelana, a mãe também. Nathaly começou junto com elas e, aos 11 anos, nas aulas, nunca mais '
        'parou. Cada peça deste livro foi pintada à mão por ela, camada por camada, com tempo e paciência.'))

    # como encomendar
    passos = [
        ('Escolha a inspiração', 'Folheie este livro e anote o número das peças de que mais gostou.'),
        ('Conte a sua ideia', 'Cores, tamanho, um nome, uma data, a decoração da casa: a gente conversa pelo WhatsApp.'),
        ('Aprove o desenho', 'A artista cria o desenho e te mostra antes. A pintura só começa quando estiver do seu jeito.'),
        ('Pintada à mão para você', 'Cor por cor, a peça vai ao forno até ficar pronta para durar uma vida.'),
    ]
    li = ''.join(f'<li><span class="num">0{i}</span><h3>{escape(t)}</h3><p>{escape(d)}</p></li>'
                 for i, (t, d) in enumerate(passos, 1))
    paginas.append(f'''
    <section class="pg a4 como livro-como">
      <p class="eyebrow">Como encomendar</p>
      <h2 class="titulo">Uma peça que só existe <em>na sua casa.</em></h2>
      <p class="lede">As peças deste livro fazem parte do acervo da artista e não estão à venda: elas mostram o que a
      pintura à mão é capaz de fazer. A partir delas, a gente cria a sua, do jeito que você sempre sonhou.</p>
      <ol class="passos">{li}</ol>
    </section>''')

    num = [0]

    def pagina_peca(p, fundo):
        num[0] += 1
        n = num[0]
        cat = CATEGORIAS[p['cat']] if p['slug'] not in BEBE else 'Quarto do bebê'
        paginas.append(f'''
    <section class="pg a4 peca-pg {fundo}"><img class="principal" src="{peca(p['slug'], 1, largura=1700, proporcao=0.8)}" alt="">
      <div class="leg"><span class="num">nº {n}</span>
        <div class="nome"><h2>{escape(p['nome'])}</h2><p>{escape(p['resumo'])}</p></div>
        <p class="eyebrow">{cat}</p></div>
    </section>''')
        return n

    def pagina_detalhe(p, n):
        fotos = ''.join(f'<img src="{peca(p["slug"], k, largura=1100, proporcao=0.56)}" alt="">' for k in (2, 3))
        txt = ''.join(f'<p>{escape(t)}</p>' for t in desc.get(p['slug'], []))
        paginas.append(f'''
    <section class="pg a4 detalhe-pg"><div class="duas">{fotos}</div>
      <div class="texto-det"><p class="eyebrow">nº {n} · Detalhes</p><h2 class="titulo">{escape(p['nome'])}</h2>{txt}
      <p class="cta">Gostou? Ela pode inspirar a sua, com as cores e o desenho que você quiser.</p></div>
    </section>''')

    def secao(slugs, detalhes):
        for k, slug in enumerate(slugs):
            p = por[slug]
            n = pagina_peca(p, 'creme' if k % 2 else '')
            if detalhes and n_fotos(slug) >= 3:
                pagina_detalhe(p, n)

    mesa = [p['slug'] for p in lista if p['cat'] == 'mesa' and p['slug'] not in BEBE]
    decor = [p['slug'] for p in lista if p['cat'] == 'decoracao' and p['slug'] not in BEBE + JUDAICA_EXTRA]
    judaica = [p['slug'] for p in lista if p['cat'] == 'judaica'] + [s for s in JUDAICA_EXTRA if s in por]
    parede = [p['slug'] for p in lista if p['cat'] in ('placas', 'sob-medida')]

    paginas.append(abertura(ed('oficina-aulas-travessa', (0.5, 0.5)), 'Cozinha e mesa posta',
        'Arte para usar <em>todo dia</em>',
        'Pratos, travessas, manteigueiras, queijeiras, potes e jarras, pintados com o desenho que combina com a sua casa.'))
    secao(mesa, True)

    paginas.append(abertura(pc('conjunto-quarto-do-bebe-menino-rafa', 2), 'Quarto do bebê',
        'Lembranças que <em>crescem junto</em>',
        'Abajur, potinhos, moringa e conjuntos completos, com o nome, as cores e a história do seu bebê. '
        'Um presente que vira herança.'))
    secao([s for s in BEBE if s in por], True)

    paginas.append(abertura(pc('casticais-shabat-shalom', 1), 'Judaica',
        'Peças que reúnem <em>a família</em>',
        'Castiçais, kos de kidush, pratos de Shabat e chanukiás, pintados à mão com a história da sua família.'))
    secao(judaica, False)

    paginas.append(abertura(ed('hero-araras', (0.55, 0.5)), 'Decoração',
        'Para a sua <em>casa</em>', 'Vasos, cachepôs, esculturas e peças de coleção, cada uma única.'))
    secao(decor, False)

    paginas.append(abertura(pc('painel-orquideas', 1), 'Na parede e sob medida',
        'Arte que vai <em>além da mesa</em>', 'Quadros, painéis de azulejos, placas e projetos sob medida.'))
    secao(parede, False)

    # oficinas
    paginas.append(f'''
    <section class="pg a4 abertura oficinas-pg"><img class="cheia" src="{ed('oficina-tematica-prato')}" alt="">
      <div class="bloco"><p class="eyebrow">Oficinas</p><h2 class="titulo">Pintar também <em>é para você</em></h2>
      <ul class="lista-of"><li><b>Aulas de pintura em porcelana</b> · turmas semanais, do primeiro traço ao acabamento</li>
      <li><b>Oficina criativa</b> · um projeto novo a cada encontro</li>
      <li><b>Workshops</b> · um projeto do começo ao fim, em 2 a 4 aulas</li>
      <li><b>Oficinas temáticas</b> · aniversários, grupos e empresas</li>
      <li><b>Kit de Arte Kids</b> · 3 aulas em vídeo e todo o material, de 7 a 12 anos</li></ul></div>
    </section>''')

    # notas até completar múltiplo de 4 (com a contracapa)
    while (len(paginas) + 1) % 4:
        paginas.append('''<section class="pg a4 notas"><p class="eyebrow">Minhas ideias</p>
          <h2 class="titulo">Anote aqui os números <em>que você amou</em></h2><div class="linhas"></div></section>''')

    paginas.append(f'''
    <section class="pg a4 contra">
      <img class="logo" src="{logo(escuro=True)}" alt="Pituá">
      <h2 class="titulo">Encomendas <em>&amp; Oficinas</em></h2>
      <p class="texto">Conte a sua ideia ou escolha uma peça deste livro como inspiração. A gente responde com
      o desenho, o prazo e o orçamento.</p>
      <div class="linha">
        <dl>
          <div><dt>WhatsApp</dt><dd>{WHATSAPP_TXT}</dd></div>
          <div><dt>Instagram</dt><dd>@{INSTAGRAM}</dd></div>
          <div><dt>Site</dt><dd>{SITE}</dd></div>
        </dl>
        <div><div class="qr">{qr()}</div><p class="qr-leg">Aponte a câmera e<br>fale com a gente</p></div>
      </div>
    </section>''')
    print('páginas do catálogo:', len(paginas))
    return paginas, ('210mm', '297mm')


# ————————————————————————————————————————————————— tag e cartão

def tag_frente():
    return f'''<section class="pg tag frente"><span class="furo"></span>
      <div class="conteudo"><img class="logo" src="{logo()}" alt="Pituá"><p class="assina">Pintado à mão</p>
      <p class="eyebrow">Arte sob encomenda</p></div>
      <p class="obrigada">Obrigada por levar<br>um pedacinho da Pituá.</p></section>'''


def tag_verso():
    return f'''<section class="pg tag verso"><span class="furo"></span>
      <div class="conteudo"><p class="eyebrow">Encomendas &amp; Oficinas</p><h3>Vamos criar <em>a próxima?</em></h3>
      <ul><li><b>Instagram</b>@{INSTAGRAM}</li><li><b>Site</b>{SITE}</li><li><b>WhatsApp</b>{WHATSAPP_TXT}</li></ul></div>
      <div class="qrmini">{qr()}</div></section>'''


def cartao_frente():
    return f'''<section class="pg cartao frente"><div class="conteudo"><img class="logo" src="{logo()}" alt="Pituá">
      <p class="assina">Arte sob encomenda</p><p class="eyebrow">Porcelana pintada à mão</p></div></section>'''


def cartao_verso():
    return f'''<section class="pg cartao verso"><div class="conteudo"><div>
      <p class="eyebrow">Encomendas &amp; Oficinas</p><h3>Nathaly <em>· Pituá</em></h3>
      <ul><li><span>Instagram</span>@{INSTAGRAM}</li><li><span>Site</span>{SITE}</li><li><span>WhatsApp</span>{WHATSAPP_TXT}</li></ul></div>
      <div><div class="qrmini">{qr()}</div><p class="qrleg">Fale com a gente</p></div></div></section>'''


def folha(peca_html, larg, alt, cols, rows, espelhar=False, aviso=''):
    """Folha A4 com várias cópias (larg x alt mm, já sem sangria) e marcas de corte. espelhar: para o verso."""
    gap = 0
    tw, th = cols * larg + (cols - 1) * gap, rows * alt + (rows - 1) * gap
    x0, y0 = (210 - tw) / 2, (297 - th) / 2
    itens = ''
    for r in range(rows):
        for c in range(cols):
            cc = cols - 1 - c if espelhar else c
            x, y = x0 + cc * (larg + gap), y0 + r * (alt + gap)
            itens += (f'<div class="peca" style="left:{x}mm;top:{y}mm;width:{larg}mm;height:{alt}mm">'
                      f'<div style="position:absolute;left:-2mm;top:-2mm">{peca_html}</div></div>')
    marcas = ''
    for c in range(cols + 1):
        x = x0 + c * larg
        marcas += f'<div class="corte" style="left:{x}mm;top:{y0 - 7}mm;width:0.2mm;height:5mm"></div>'
        marcas += f'<div class="corte" style="left:{x}mm;top:{y0 + th + 2}mm;width:0.2mm;height:5mm"></div>'
    for r in range(rows + 1):
        y = y0 + r * alt
        marcas += f'<div class="corte" style="top:{y}mm;left:{x0 - 7}mm;height:0.2mm;width:5mm"></div>'
        marcas += f'<div class="corte" style="top:{y}mm;left:{x0 + tw + 2}mm;height:0.2mm;width:5mm"></div>'
    return f'<section class="pg folha">{itens}{marcas}<p class="aviso">{aviso}</p></section>'


# ————————————————————————————————————————————————— letreiros

def banner():
    fotos = ''.join(f'<img src="{peca(s, 1, largura=1600, proporcao=0.8)}" alt="">'
                    for s in ('elefante-real', 'vaso-peixes', 'jardineira-mata-atlantica'))
    return f'''<section class="pg banner">
      <div class="topo"><img class="logo" src="{logo(grande=True)}" alt="Pituá"><p class="assina">Arte sob encomenda</p>
      <p class="sub">Porcelana pintada à mão</p></div>
      <div class="fotos">{fotos}</div>
      <div class="base"><div><p class="eyebrow">Encomendas &amp; Oficinas</p><h3>@{INSTAGRAM}</h3>
      <p>{SITE}<br>WhatsApp {WHATSAPP_TXT}</p></div>
      <div><div class="qr">{qr()}</div><p class="qr-leg">Aponte a câmera</p></div></div></section>'''


def testeira():
    return f'''<section class="pg testeira"><img class="logo" src="{logo(grande=True)}" alt="Pituá">
      <div class="meio"><p class="assina">Arte sob encomenda</p><p class="sub">Porcelana pintada à mão · Encomendas &amp; Oficinas</p>
      <p class="contatos"><b>@</b>{INSTAGRAM} &nbsp;·&nbsp; {SITE}</p></div>
      <div><div class="qrb">{qr()}</div><p class="qr-leg">Fale com a gente</p></div></section>'''


def mesa():
    return f'''<section class="pg mesa"><img class="logo" src="{logo()}" alt="Pituá"><p class="assina">Arte sob encomenda</p>
      <p class="sub">Encomendas &amp; Oficinas</p><div class="qrb">{qr()}</div>
      <p class="qr-leg">Aponte a câmera do celular<br>e fale com a gente no WhatsApp</p>
      <p class="contatos"><b>@</b>{INSTAGRAM}<br>{SITE}<br>{WHATSAPP_TXT}</p></section>'''


# ————————————————————————————————————————————————— PDF

def pdf(nome, paginas, largura, altura):
    fontes = f'''
    @font-face {{ font-family: 'Newsreader'; font-style: normal; font-weight: 200 800;
      src: url('{(FONTES / 'newsreader/files/newsreader-latin-wght-normal.woff2').as_uri()}') format('woff2'); }}
    @font-face {{ font-family: 'Newsreader'; font-style: italic; font-weight: 200 800;
      src: url('{(FONTES / 'newsreader/files/newsreader-latin-wght-italic.woff2').as_uri()}') format('woff2'); }}
    @font-face {{ font-family: 'Jost'; font-style: normal; font-weight: 100 900;
      src: url('{(FONTES / 'jost/files/jost-latin-wght-normal.woff2').as_uri()}') format('woff2'); }}'''
    css = (PASTA / 'estilo.css').read_text(encoding='utf-8')
    html = (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>{fontes}{css}'
            f'@page {{ size: {largura} {altura}; margin: 0; }}</style></head><body>{"".join(paginas)}</body></html>')
    arq = BUILD / f'{nome}.html'
    arq.write_text(html, encoding='utf-8')
    saida = SAIDA / f'{nome}.pdf'
    script = f'''
const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto({json.dumps(arq.as_uri())}, {{ waitUntil: 'load' }});
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({{ path: {json.dumps(str(saida))}, width: {json.dumps(largura)}, height: {json.dumps(altura)},
                 printBackground: true, preferCSSPageSize: true, margin: {{ top: 0, right: 0, bottom: 0, left: 0 }} }});
  await b.close();
}})();'''
    subprocess.run(['node', '-e', script], check=True, cwd=BUILD)
    print(f'{saida.name}: {saida.stat().st_size / 1e6:.1f} MB')


if __name__ == '__main__':
    BUILD.mkdir(parents=True, exist_ok=True)
    SAIDA.mkdir(parents=True, exist_ok=True)
    paginas, (w, h) = catalogo()
    pdf('1-catalogo-acervo-A4', paginas, w, h)
    pdf('2-tag-5x9cm-grafica', [tag_frente(), tag_verso()], '54mm', '94mm')
    pdf('2-tag-folha-A4', [folha(tag_frente(), 50, 90, 4, 3, aviso='Frente · 12 tags de 5 x 9 cm · imprima em 100%, sem ajustar à página'),
                           folha(tag_verso(), 50, 90, 4, 3, espelhar=True, aviso='Verso · imprima no verso da mesma folha')], '210mm', '297mm')
    pdf('3-cartao-9x5cm-grafica', [cartao_frente(), cartao_verso()], '94mm', '54mm')
    pdf('3-cartao-folha-A4', [folha(cartao_frente(), 90, 50, 2, 5, aviso='Frente · 10 cartões de 9 x 5 cm · imprima em 100%'),
                              folha(cartao_verso(), 90, 50, 2, 5, espelhar=True, aviso='Verso · imprima no verso da mesma folha')], '210mm', '297mm')
    pdf('4-banner-60x90cm', [banner()], '600mm', '900mm')
    pdf('4-testeira-mesa-100x40cm', [testeira()], '1000mm', '400mm')
    pdf('4-display-mesa-A4', [mesa()], '210mm', '297mm')
