from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


BASE = Path(__file__).resolve().parent
ASSETS = BASE / "manual_assets"
OUT = BASE / "manual_tecnico_planejamento_educacional_territorial.docx"


COLORS = {
    "blue": "2E74B5",
    "dark_blue": "1F4D78",
    "ink": "1F2933",
    "muted": "5F6F7A",
    "teal": "087F78",
    "light_fill": "F2F4F7",
    "note_fill": "FFF2D2",
    "border": "D8E0DF",
}


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, v in [("top", top), ("start", start), ("bottom", bottom), ("end", end)]:
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")


def set_table_borders(table, color="D8E0DF", size="6"):
    tbl = table._tbl
    tbl_pr = tbl.tblPr
    borders = tbl_pr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        tbl_pr.append(borders)
    for edge in ["top", "left", "bottom", "right", "insideH", "insideV"]:
        tag = f"w:{edge}"
        element = borders.find(qn(tag))
        if element is None:
            element = OxmlElement(tag)
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), size)
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), color)


def set_repeat_table_header(row):
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def set_run_font(run, name="Calibri"):
    run.font.name = name
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    rfonts.set(qn("w:ascii"), name)
    rfonts.set(qn("w:hAnsi"), name)


def add_hyperlink(paragraph, text, url):
    part = paragraph.part
    r_id = part.relate_to(
        url,
        "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
        is_external=True,
    )
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    r_pr = OxmlElement("w:rPr")
    color = OxmlElement("w:color")
    color.set(qn("w:val"), COLORS["blue"])
    underline = OxmlElement("w:u")
    underline.set(qn("w:val"), "single")
    r_pr.append(color)
    r_pr.append(underline)
    new_run.append(r_pr)
    text_node = OxmlElement("w:t")
    text_node.text = text
    new_run.append(text_node)
    hyperlink.append(new_run)
    paragraph._p.append(hyperlink)


def configure_document(doc):
    section = doc.sections[0]
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.85)
    section.right_margin = Inches(0.85)
    section.header_distance = Inches(0.45)
    section.footer_distance = Inches(0.45)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGBColor.from_string(COLORS["ink"])
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.18

    for name, size, color, before, after in [
        ("Heading 1", 16, COLORS["blue"], 14, 8),
        ("Heading 2", 13, COLORS["blue"], 10, 6),
        ("Heading 3", 11.5, COLORS["dark_blue"], 8, 4),
    ]:
        style = styles[name]
        style.font.name = "Calibri"
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)

    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = footer.add_run("Manual técnico - Planejamento Educacional Territorial")
    set_run_font(run)
    run.font.size = Pt(8.5)
    run.font.color.rgb = RGBColor.from_string(COLORS["muted"])


def add_title(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    run = p.add_run("Manual técnico")
    set_run_font(run)
    run.font.size = Pt(26)
    run.font.color.rgb = RGBColor.from_string(COLORS["blue"])
    run.bold = True

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(10)
    run = p.add_run("Produção da metodologia de demanda escolar, página inicial, geoportal e publicação no GitHub")
    set_run_font(run)
    run.font.size = Pt(13)
    run.font.color.rgb = RGBColor.from_string(COLORS["ink"])

    table = doc.add_table(rows=4, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = False
    widths = [Inches(1.65), Inches(4.95)]
    rows = [
        ("Projeto", "Planejamento Educacional Territorial"),
        ("Município", "Manaus/AM"),
        ("Repositório", "github.com/julianesilva-semed/Planejamento-Educacional-Territorial"),
        ("Observação", "Produto demonstrativo. Os indicadores do geoportal são simulados; o zoneamento usa base espacial pública SEMEF/IPAAM."),
    ]
    for row, values in zip(table.rows, rows):
        for idx, value in enumerate(values):
            cell = row.cells[idx]
            cell.width = widths[idx]
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            set_cell_margins(cell)
            if idx == 0:
                set_cell_shading(cell, COLORS["light_fill"])
            cell.paragraphs[0].add_run(value)
    set_table_borders(table)
    doc.add_paragraph()


def add_note(doc, title, text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = False
    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_shading(cell, COLORS["note_fill"])
    set_cell_margins(cell, top=120, bottom=120, start=160, end=160)
    p = cell.paragraphs[0]
    r = p.add_run(title + " ")
    set_run_font(r)
    r.bold = True
    r.font.color.rgb = RGBColor.from_string(COLORS["dark_blue"])
    r2 = p.add_run(text)
    set_run_font(r2)
    set_table_borders(table, color="E1A72F", size="8")


def add_bullets(doc, items):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(3)
        p.add_run(item)


def add_checklist(doc, items):
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = False
    widths = [Inches(0.35), Inches(6.15)]
    for row_idx, item in enumerate(items):
        row = table.rows[0] if row_idx == 0 else table.add_row()
        row.cells[0].width = widths[0]
        row.cells[1].width = widths[1]
        for cell in row.cells:
            set_cell_margins(cell, top=55, bottom=55, start=80, end=80)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        row.cells[0].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        mark = row.cells[0].paragraphs[0].add_run("✓")
        set_run_font(mark)
        mark.bold = True
        mark.font.color.rgb = RGBColor.from_string(COLORS["teal"])
        text = row.cells[1].paragraphs[0].add_run(item)
        set_run_font(text)
    set_table_borders(table, color="E4EAED", size="4")


def add_steps(doc, steps):
    for title, details in steps:
        p = doc.add_paragraph(style="List Number")
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(title)
        r.bold = True
        if details:
            p.add_run(" - " + details)


def add_code_block(doc, code):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = False
    cell = table.cell(0, 0)
    cell.width = Inches(6.5)
    set_cell_shading(cell, "F7F9FB")
    set_cell_margins(cell, top=110, bottom=110, start=150, end=150)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    for idx, line in enumerate(code.strip().splitlines()):
        if idx:
            p.add_run().add_break()
        run = p.add_run(line)
        set_run_font(run, "Consolas")
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor.from_string(COLORS["ink"])
    set_table_borders(table, color="CCD6DD", size="4")


def add_figure(doc, image_name, caption):
    path = ASSETS / image_name
    if not path.exists():
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(str(path), width=Inches(6.3))
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(9)
    r = cap.add_run(caption)
    set_run_font(r)
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor.from_string(COLORS["muted"])


def add_products_table(doc):
    data = [
        ("index.html", "Página inicial", "Organiza o acesso à metodologia e ao geoportal."),
        ("metodologia_demanda_escolar_manaus.html", "Metodologia", "Explica o roteiro técnico de demanda, oferta, acessibilidade, priorização e viabilidade."),
        ("modelo_geoportal_demanda_escolar.html", "Geoportal", "Mostra mapa interativo, zonas administrativas, camadas, cenários e painel lateral."),
        ("zonas_adm_manaus_semef.geojson", "Base bruta", "GeoJSON baixado da camada pública Zonas Administrativas de Manaus (SEMEF/IPAAM)."),
        ("zoneamento_manaus_administrativo.geojson", "Base tratada", "GeoJSON enriquecido com nomes das zonas, cores, centroides e indicadores simulados."),
    ]
    table = doc.add_table(rows=1, cols=3)
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = False
    widths = [Inches(2.25), Inches(1.35), Inches(2.9)]
    headers = ("Arquivo", "Produto", "Finalidade")
    for idx, header in enumerate(headers):
        cell = table.rows[0].cells[idx]
        cell.width = widths[idx]
        set_cell_shading(cell, COLORS["light_fill"])
        set_cell_margins(cell)
        cell.paragraphs[0].add_run(header).bold = True
    set_repeat_table_header(table.rows[0])
    for row_data in data:
        row = table.add_row()
        for idx, value in enumerate(row_data):
            cell = row.cells[idx]
            cell.width = widths[idx]
            set_cell_margins(cell)
            p = cell.paragraphs[0]
            run = p.add_run(value)
            set_run_font(run)
            if idx == 0:
                run.bold = True
    set_table_borders(table)


def add_sources(doc):
    doc.add_heading("Fontes e bases utilizadas", level=1)
    sources = [
        ("OpenAI - Codex CLI", "https://developers.openai.com/codex/cli"),
        ("GitHub Docs - GitHub Desktop", "https://docs.github.com/en/desktop"),
        ("SEMEF/IPAAM - Zonas Administrativas de Manaus", "https://gis.ipaam.am.gov.br/server/rest/services/01_Publicacoes_MPF/zonas_adm_manaus_semef/FeatureServer/7"),
        ("Implurb/PMM - Mapa dos Setores Urbanos e Bairros", "https://www.manaus.am.gov.br/implurb/wp-content/uploads/sites/13/2023/06/MAPA-ANEXO-II-SETORES-URBANOS-E-BAIRROS.pdf"),
        ("IBGE - Censo Demográfico 2022", "https://www.ibge.gov.br/estatisticas/sociais/rendimento-despesa-e-consumo/22827-censo-demografico-2022.html"),
        ("INEP - Microdados do Censo Escolar", "https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-escolar"),
        ("GitHub - Repositório do projeto", "https://github.com/julianesilva-semed/Planejamento-Educacional-Territorial"),
    ]
    for name, url in sources:
        p = doc.add_paragraph()
        r = p.add_run(name + ": ")
        set_run_font(r)
        r.bold = True
        add_hyperlink(p, url, url)


def build_manual():
    doc = Document()
    configure_document(doc)
    add_title(doc)

    doc.add_heading("1. Objetivo do manual", level=1)
    doc.add_paragraph(
        "Este manual registra, em linguagem simples, o passo a passo usado para criar os produtos do projeto "
        "Planejamento Educacional Territorial. Ele serve para explicar como foram construídos a metodologia de "
        "demanda escolar, a página inicial, o geoportal demonstrativo, o zoneamento de Manaus e a publicação no GitHub."
    )
    doc.add_heading("1.1 Sumário dos tópicos solicitados", level=2)
    doc.add_paragraph("Este manual contém, de forma destacada, os seguintes tópicos:")
    add_checklist(
        doc,
        [
            "instalação/uso do Codex;",
            "instalação/autenticação do GitHub Desktop;",
            "conexão com o repositório GitHub;",
            "produtos gerados;",
            "passo a passo da metodologia;",
            "criação do index.html;",
            "construção do geoportal;",
            "obtenção e tratamento do zoneamento de Manaus;",
            "comandos usados;",
            "validação no navegador;",
            "publicação no GitHub;",
            "imagens da página inicial, metodologia, geoportal e repositório GitHub.",
        ],
    )
    add_note(
        doc,
        "Importante:",
        "o material é demonstrativo. Os números de demanda, déficit, ocupação e pontuação de terrenos são simulados. "
        "Para um estudo oficial, esses campos devem ser substituídos por dados validados da Semed e por bases atualizadas."
    )

    doc.add_heading("2. Passo a passo completo para obter os produtos", level=1)
    doc.add_paragraph(
        "Esta é a trilha principal do trabalho. Ela mostra, em ordem, o que foi feito desde a preparação do ambiente "
        "até a publicação dos produtos finais."
    )
    add_steps(
        doc,
        [
            ("Instalação/uso do Codex", "abrir o Codex Desktop ou instalar o Codex CLI; em seguida, selecionar a pasta do projeto para que o agente pudesse ler, editar e testar os arquivos."),
            ("Instalação/autenticação do GitHub Desktop", "instalar o GitHub Desktop, entrar na conta do GitHub e deixar o Git disponível para versionar os arquivos do projeto."),
            ("Conexão com o repositório GitHub", "usar o repositório julianesilva-semed/Planejamento-Educacional-Territorial.git como remoto origin e trabalhar na branch main."),
            ("Produtos gerados", "organizar os produtos finais: index.html, metodologia_demanda_escolar_manaus.html, modelo_geoportal_demanda_escolar.html e os arquivos GeoJSON do zoneamento."),
            ("Passo a passo da metodologia", "estruturar a metodologia em oito etapas: dados, demanda, oferta, acessibilidade, prioridade, intervenção, terrenos e validação."),
            ("Criação do index.html", "criar a página inicial com dois caminhos de acesso: metodologia completa e modelo de geoportal."),
            ("Construção do geoportal", "montar a interface com filtros, camadas, mapa, indicadores, painel lateral e interação por zona, escola e terreno."),
            ("Obtenção e tratamento do zoneamento de Manaus", "baixar a base pública SEMEF/IPAAM, preservar a base bruta e gerar uma base tratada com nomes das zonas, cores e atributos demonstrativos."),
            ("Comandos usados", "registrar os comandos de instalação, download da base, servidor local, validação e publicação no GitHub."),
            ("Validação no navegador", "abrir as páginas em servidor local, testar links, filtros, carregamento do GeoJSON, camadas, cenário e console do navegador."),
            ("Publicação no GitHub", "adicionar os arquivos modificados, criar commit e enviar para origin/main."),
            ("Imagens da página inicial, metodologia, geoportal e repositório GitHub", "capturar telas dos portais e inserir as imagens no manual para documentar visualmente o resultado."),
        ],
    )
    doc.add_paragraph("Comandos principais desta trilha:")
    add_code_block(
        doc,
        r"""
# Abrir projeto local com Codex
codex

# Confirmar repositório GitHub
git remote -v
git status -sb

# Baixar zoneamento de Manaus em GeoJSON
$url='https://gis.ipaam.am.gov.br/server/rest/services/01_Publicacoes_MPF/zonas_adm_manaus_semef/FeatureServer/7/query?where=1%3D1&outFields=*&returnGeometry=true&f=geojson'
Invoke-RestMethod -Uri $url -OutFile 'zonas_adm_manaus_semef.geojson'

# Testar páginas localmente
python -m http.server 8766 --bind 127.0.0.1

# Publicar alterações
git add .
git commit -m "Atualiza geoportal com zoneamento de Manaus"
git push origin main
        """,
    )

    doc.add_heading("3. Preparação do ambiente", level=1)
    doc.add_paragraph(
        "Esta etapa prepara o computador para reproduzir o trabalho. O projeto foi editado com o Codex, "
        "versionado em Git e publicado no GitHub. No computador usado, o Git disponível veio junto com o GitHub Desktop."
    )
    doc.add_heading("3.1 Instalação/uso do Codex", level=2)
    doc.add_paragraph(
        "Para reproduzir pelo terminal, instale o Codex CLI. Em Windows, a documentação oficial do Codex informa "
        "o comando abaixo. Se o trabalho for feito pelo aplicativo Codex Desktop, basta abrir o aplicativo e apontar "
        "para a pasta do projeto."
    )
    add_code_block(
        doc,
        r"""
powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"
codex --version
codex
        """,
    )
    doc.add_heading("3.2 Instalação/autenticação do GitHub Desktop", level=2)
    doc.add_paragraph(
        "Instale o GitHub Desktop pelo site oficial, entre com a conta do GitHub e configure nome/e-mail de commit. "
        "Depois clone ou abra o repositório do projeto."
    )
    add_code_block(
        doc,
        r"""
# Repositório usado no projeto
https://github.com/julianesilva-semed/Planejamento-Educacional-Territorial.git

# Pasta local usada após o clone
C:\Users\Juliane.santos\Documents\GitHub\Planejamento-Educacional-Territorial
        """,
    )
    doc.add_heading("3.3 Conexão com o repositório GitHub", level=2)
    doc.add_paragraph(
        "No Windows desta entrega, foi usado o Git embutido no GitHub Desktop. Em outros computadores, se o Git estiver no PATH, "
        "o comando pode ser apenas git status, git remote -v e git push."
    )
    add_code_block(
        doc,
        r"""
$git='C:\Users\Juliane.santos\AppData\Local\GitHubDesktop\app-3.5.12\resources\app\git\cmd\git.exe'
& $git status -sb
& $git remote -v
& $git branch --show-current
        """,
    )

    doc.add_heading("4. Produtos gerados", level=1)
    add_products_table(doc)
    add_figure(doc, "01_index.png", "Figura 1 - Página inicial com acesso aos dois produtos principais.")

    doc.add_heading("5. Passo a passo da metodologia", level=1)
    doc.add_paragraph(
        "A metodologia foi organizada como um roteiro de decisão. A pergunta principal foi: onde há necessidade, "
        "qual intervenção resolve melhor o problema e, somente se for necessário construir, qual terreno é viável."
    )
    add_steps(
        doc,
        [
            ("Definição da lógica de decisão", "separar necessidade educacional, escolha da intervenção e viabilidade do terreno."),
            ("Organização em oito etapas", "dados, demanda, oferta, acessibilidade, prioridade, intervenção, terrenos e validação."),
            ("Listagem dos dados necessários", "matrículas, espera, capacidade das escolas, população, transporte, terrenos e restrições."),
            ("Criação dos indicadores", "déficit, ocupação, tempo de acesso, crescimento, vulnerabilidade, custo e risco."),
            ("Inclusão de cuidados metodológicos", "evitar uso indevido de população total, buffers simples e dados pessoais sensíveis."),
            ("Registro das fontes oficiais", "IBGE, INEP, Semed, Implurb, FNDE e bases espaciais públicas."),
        ],
    )
    add_figure(doc, "02_metodologia.png", "Figura 2 - Página da metodologia com etapas, dados necessários e fontes.")

    doc.add_heading("6. Criação do index.html", level=1)
    doc.add_paragraph(
        "O arquivo index.html foi criado como porta de entrada do projeto. Ele apresenta o título do estudo e dois cartões: "
        "um para abrir a metodologia completa e outro para abrir o modelo de geoportal."
    )
    add_bullets(
        doc,
        [
            "O link 'Abrir metodologia' aponta para metodologia_demanda_escolar_manaus.html.",
            "O link 'Abrir geoportal' aponta para modelo_geoportal_demanda_escolar.html.",
            "O rodapé informa que os valores analíticos apresentados no geoportal são simulados.",
        ],
    )

    doc.add_heading("7. Construção do geoportal", level=1)
    doc.add_paragraph(
        "O geoportal foi criado como um protótipo interativo. A tela possui painel de filtros à esquerda, mapa ao centro "
        "e painel de detalhes à direita. O usuário pode ativar camadas, alternar cenários, selecionar zonas, escolas e terrenos."
    )
    add_steps(
        doc,
        [
            ("Criação da interface", "painel de recorte, camadas, cenário, mapa e painel de indicadores."),
            ("Inserção do fundo de satélite", "uso de Google Maps em modo satélite como imagem de referência."),
            ("Carregamento do zoneamento", "leitura do arquivo zoneamento_manaus_administrativo.geojson por JavaScript."),
            ("Desenho dos polígonos", "conversão das coordenadas geográficas para SVG com projeção Web Mercator."),
            ("Ajuste de escala", "o SVG passou a usar o tamanho real do painel do mapa para acompanhar o satélite."),
            ("Interatividade", "clique em zonas, escolas e terrenos atualiza o painel lateral."),
        ],
    )
    add_figure(doc, "03_geoportal.png", "Figura 3 - Geoportal com zoneamento de Manaus, camadas e painel de detalhes.")

    doc.add_heading("8. Obtenção e tratamento do zoneamento de Manaus", level=1)
    doc.add_paragraph(
        "Foi buscada uma base espacial pública que tivesse polígonos das zonas administrativas de Manaus. "
        "A camada encontrada foi Zonas Administrativas de Manaus (SEMEF), publicada no servidor ArcGIS REST do IPAAM."
    )
    add_steps(
        doc,
        [
            ("Consulta da camada pública", "foi usado o serviço ArcGIS REST da camada Zonas Administrativas de Manaus (SEMEF)."),
            ("Download em GeoJSON", "a consulta retornou 6 polígonos em coordenadas geográficas SIRGAS 2000/EPSG:4674."),
            ("Preservação da base original", "o resultado bruto foi salvo como zonas_adm_manaus_semef.geojson."),
            ("Enriquecimento da base", "foi criado zoneamento_manaus_administrativo.geojson com nomes das zonas, cores e atributos demonstrativos."),
            ("Conferência dos nomes", "como o serviço trouxe apenas objectid/globalid, os nomes foram atribuídos por posição espacial e conferidos com o mapa oficial do Implurb."),
        ],
    )
    doc.add_paragraph("Comando usado para baixar a camada bruta em GeoJSON:")
    add_code_block(
        doc,
        r"""
$url='https://gis.ipaam.am.gov.br/server/rest/services/01_Publicacoes_MPF/zonas_adm_manaus_semef/FeatureServer/7/query?where=1%3D1&outFields=*&returnGeometry=true&f=geojson'
Invoke-RestMethod -Uri $url -OutFile 'zonas_adm_manaus_semef.geojson'
        """,
    )
    add_note(
        doc,
        "Limitação cartográfica:",
        "a base de zonas foi usada corretamente como GeoJSON, mas o fundo é um iframe do Google Maps. Para uso técnico rigoroso, "
        "o recomendado é migrar para Leaflet, MapLibre ou Google Maps API, carregando o GeoJSON como camada nativa."
    )

    doc.add_heading("9. Validação feita no navegador", level=1)
    doc.add_paragraph("Foram feitas verificações visuais e funcionais no navegador local.")
    doc.add_paragraph("Para abrir o projeto localmente, foi usado um servidor HTTP simples:")
    add_code_block(
        doc,
        r"""
$python='C:\Users\Juliane.santos\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
& $python -m http.server 8766 --bind 127.0.0.1

# Endereço de teste
http://localhost:8766/
        """,
    )
    add_bullets(
        doc,
        [
            "A página inicial abriu com os links corretos.",
            "A metodologia abriu sem erro e os filtros de dados funcionaram.",
            "O geoportal carregou os 6 polígonos do zoneamento.",
            "A alternância de cenário atual/nova unidade funcionou.",
            "As camadas puderam ser ligadas e desligadas.",
            "A escala do polígono foi ajustada para acompanhar a imagem de satélite.",
            "O console do navegador não registrou erros após os ajustes.",
        ],
    )

    doc.add_heading("10. Publicação no GitHub", level=1)
    doc.add_paragraph(
        "O repositório local correto fica em Documents/GitHub/Planejamento-Educacional-Territorial. "
        "Ele está conectado ao GitHub pelo remoto origin."
    )
    add_bullets(
        doc,
        [
            "Repositório remoto: https://github.com/julianesilva-semed/Planejamento-Educacional-Territorial.git",
            "Branch utilizada: main.",
            "Commit mais recente registrado: 7c56926 - Atualiza geoportal com zoneamento de Manaus.",
            "Arquivos publicados: metodologia, geoportal e os dois GeoJSONs do zoneamento.",
        ],
    )
    doc.add_paragraph("Comandos equivalentes usados para registrar e enviar a atualização:")
    add_code_block(
        doc,
        r"""
$git='C:\Users\Juliane.santos\AppData\Local\GitHubDesktop\app-3.5.12\resources\app\git\cmd\git.exe'
& $git add metodologia_demanda_escolar_manaus.html modelo_geoportal_demanda_escolar.html zonas_adm_manaus_semef.geojson zoneamento_manaus_administrativo.geojson
& $git commit -m "Atualiza geoportal com zoneamento de Manaus"
& $git push origin main
        """,
    )
    add_figure(doc, "04_github.png", "Figura 4 - Repositório público do projeto no GitHub.")

    doc.add_heading("11. Como atualizar o projeto no futuro", level=1)
    add_steps(
        doc,
        [
            ("Atualizar dados", "substituir indicadores simulados por dados reais validados."),
            ("Atualizar bases espaciais", "baixar novamente a camada oficial se houver revisão dos limites."),
            ("Testar localmente", "abrir o projeto em servidor local e verificar links, mapa e console."),
            ("Registrar no Git", "adicionar arquivos alterados, criar commit com mensagem clara e enviar para origin/main."),
            ("Registrar a data-base", "informar no material qual mês/ano dos dados de matrícula, capacidade, espera e transporte."),
        ],
    )

    doc.add_heading("12. Comandos usados", level=1)
    doc.add_paragraph("Resumo dos principais comandos usados ou equivalentes para reproduzir o trabalho.")
    add_code_block(
        doc,
        r"""
# Instalar Codex CLI no Windows
powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"

# Baixar zoneamento administrativo de Manaus em GeoJSON
$url='https://gis.ipaam.am.gov.br/server/rest/services/01_Publicacoes_MPF/zonas_adm_manaus_semef/FeatureServer/7/query?where=1%3D1&outFields=*&returnGeometry=true&f=geojson'
Invoke-RestMethod -Uri $url -OutFile 'zonas_adm_manaus_semef.geojson'

# Abrir servidor local para testar os HTMLs
$python='C:\Users\Juliane.santos\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe'
& $python -m http.server 8766 --bind 127.0.0.1

# Publicar no GitHub
$git='C:\Users\Juliane.santos\AppData\Local\GitHubDesktop\app-3.5.12\resources\app\git\cmd\git.exe'
& $git status -sb
& $git add .
& $git commit -m "Atualiza geoportal com zoneamento de Manaus"
& $git push origin main
        """,
    )

    doc.add_heading("13. Imagens da página inicial, metodologia, geoportal e repositório GitHub", level=1)
    doc.add_paragraph(
        "As imagens foram capturadas no navegador local e inseridas ao longo do manual. Elas aparecem nas Figuras 1 a 4."
    )
    add_bullets(
        doc,
        [
            "Figura 1 - página inicial index.html.",
            "Figura 2 - metodologia de demanda e viabilidade territorial.",
            "Figura 3 - geoportal com zoneamento de Manaus.",
            "Figura 4 - repositório publicado no GitHub.",
        ],
    )

    add_sources(doc)
    doc.add_paragraph()
    p = doc.add_paragraph()
    r = p.add_run("Fim do manual.")
    set_run_font(r)
    r.italic = True
    r.font.color.rgb = RGBColor.from_string(COLORS["muted"])

    doc.save(OUT)


if __name__ == "__main__":
    build_manual()
    print(OUT)
