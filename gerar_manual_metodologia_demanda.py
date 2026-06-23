from html import escape
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


BASE = Path(__file__).resolve().parent
OUT_MD = BASE / "MANUAL_TECNICO_METODOLOGIA_DEMANDA.md"
OUT_HTML = BASE / "manual_tecnico_metodologia_demanda.html"
OUT_DOCX = BASE / "manual_tecnico_metodologia_demanda_viabilidade.docx"


PROJECT = {
    "nome": "Planejamento Educacional Territorial",
    "municipio": "Manaus/AM",
    "repositorio": "https://github.com/julianesilva-semed/Planejamento-Educacional-Territorial.git",
    "pages": "https://julianesilva-semed.github.io/Planejamento-Educacional-Territorial/",
    "data": "23/06/2026",
}


def p(text):
    return {"type": "p", "text": text}


def h(level, text):
    return {"type": "h", "level": level, "text": text}


def bullets(items):
    return {"type": "bullets", "items": items}


def steps(items):
    return {"type": "steps", "items": items}


def code(text):
    return {"type": "code", "text": text.strip("\n")}


def note(text):
    return {"type": "note", "text": text}


def table(headers, rows):
    return {"type": "table", "headers": headers, "rows": rows}


CONTENT = [
    h(1, "1. Configuração Inicial: Antigravity e GitHub"),
    p(
        "Esta etapa prepara o ambiente de trabalho para criar, revisar, salvar e publicar os arquivos HTML "
        "da metodologia de demanda escolar e viabilidade territorial. A lógica é simples: o Antigravity é usado "
        "como ambiente de criação assistida por IA e edição do projeto; o GitHub Desktop é usado para autenticar, "
        "versionar e enviar os arquivos para o repositório; o GitHub Pages transforma os arquivos HTML em site público."
    ),
    note(
        "Observação técnica: o fluxo descrito é aplicável ao Antigravity. No projeto atual, o mesmo padrão de trabalho "
        "foi executado em um ambiente de agente de codificação com editor, terminal e navegador, e depois publicado "
        "no repositório GitHub informado."
    ),
    h(2, "1.1 Instalação e Autenticação do GitHub (GitHub Desktop)"),
    p(
        "O GitHub Desktop facilita a conexão com o GitHub porque já inclui autenticação visual, clonagem de repositórios, "
        "controle de alterações, commit, push e fetch sem exigir que a pessoa usuária domine Git por linha de comando."
    ),
    steps(
        [
            "Acesse a página oficial do GitHub Desktop e baixe o instalador para Windows.",
            "Instale o aplicativo e abra o GitHub Desktop.",
            "Clique em Sign in to GitHub.com e autentique com a conta institucional ou pessoal autorizada.",
            "Configure nome e e-mail para os commits, caso o aplicativo solicite.",
            "Clone o repositório do projeto usando a opção File > Clone repository.",
            "Informe o repositório: https://github.com/julianesilva-semed/Planejamento-Educacional-Territorial.git.",
            "Escolha a pasta local padrão: C:\\Users\\Juliane.santos\\Documents\\GitHub\\Planejamento-Educacional-Territorial.",
            "Confirme se a branch atual é main e se o repositório não apresenta conflitos."
        ]
    ),
    table(
        ["Item", "Valor utilizado no projeto"],
        [
            ["Repositório remoto", PROJECT["repositorio"]],
            ["Branch principal", "main"],
            ["Pasta local do clone", "C:\\Users\\Juliane.santos\\Documents\\GitHub\\Planejamento-Educacional-Territorial"],
            ["Página pública esperada", PROJECT["pages"]],
        ],
    ),
    h(2, "1.2 Instalação do Antigravity"),
    p(
        "O Antigravity deve ser instalado a partir da página oficial do produto. Depois da instalação, ele deve ser "
        "aberto sobre a pasta do projeto, de preferência a pasta já clonada pelo GitHub Desktop. Isso garante que as "
        "alterações feitas pela IA apareçam imediatamente como arquivos modificados no GitHub Desktop."
    ),
    steps(
        [
            "Acesse o site oficial do Antigravity: https://antigravity.google/.",
            "Baixe a versão compatível com Windows.",
            "Execute o instalador e conclua a configuração inicial.",
            "Abra o Antigravity e selecione Open Folder ou equivalente.",
            "Escolha a pasta do repositório clonado no GitHub Desktop.",
            "Confirme se o Antigravity consegue visualizar os arquivos index.html, metodologia_demanda_escolar_manaus.html e modelo_geoportal_demanda_escolar.html.",
            "Abra o painel de agente/chat do Antigravity para iniciar os prompts de criação e ajuste."
        ]
    ),
    note(
        "Boa prática: antes de pedir alterações, peça ao Antigravity para listar os arquivos do projeto e explicar o que cada um faz. "
        "Isso evita editar a pasta errada."
    ),
    h(2, "1.3 Organização inicial da pasta do projeto"),
    p(
        "A pasta do projeto deve conter os arquivos HTML principais e, quando houver mapa, os arquivos GeoJSON usados pelo geoportal. "
        "A organização mínima recomendada é a seguinte:"
    ),
    table(
        ["Arquivo", "Função"],
        [
            ["index.html", "Página inicial ou Portal Hub do projeto."],
            ["metodologia_demanda_escolar_manaus.html", "Página da metodologia de demanda escolar e viabilidade territorial."],
            ["modelo_geoportal_demanda_escolar.html", "Protótipo de geoportal com mapa, camadas e painel analítico."],
            ["zonas_adm_manaus_semef.geojson", "Base GeoJSON bruta com zonas administrativas de Manaus."],
            ["zoneamento_manaus_administrativo.geojson", "Base tratada para uso no geoportal."],
        ],
    ),
    h(1, "2. Prompt 1: Criar a Página Inicial (Portal Hub)"),
    p(
        "A página inicial funciona como porta de entrada do projeto. Ela não precisa conter toda a metodologia; sua função "
        "é orientar o usuário e oferecer acesso rápido aos principais produtos."
    ),
    h(2, "2.1 Objetivo do Prompt 1"),
    bullets(
        [
            "Criar uma página HTML chamada index.html.",
            "Apresentar o projeto Planejamento Educacional Territorial.",
            "Incluir botões ou cartões de acesso para a metodologia e para o geoportal.",
            "Explicar que o conteúdo é demonstrativo e que os indicadores do geoportal podem ser substituídos por bases oficiais.",
            "Preparar a página para funcionar no GitHub Pages."
        ]
    ),
    h(2, "2.2 Prompt sugerido para copiar no Antigravity"),
    code(
        """
Crie uma página inicial em HTML chamada index.html para o projeto "Planejamento Educacional Territorial".

Contexto:
- O projeto é da Secretaria Municipal de Educação de Manaus, setor de geoprocessamento.
- O objetivo é organizar os produtos de uma metodologia para análise de demanda escolar e viabilidade territorial para implantação de novas unidades educacionais.

Requisitos da página:
1. Usar HTML, CSS e JavaScript no próprio arquivo, sem dependências externas obrigatórias.
2. Criar um visual institucional, limpo e didático.
3. Incluir título, subtítulo e breve explicação do projeto.
4. Criar dois cartões principais:
   - Abrir metodologia: metodologia_demanda_escolar_manaus.html
   - Abrir geoportal: modelo_geoportal_demanda_escolar.html
5. Incluir observação de que os dados demonstrativos devem ser substituídos por dados oficiais da SEMED, IBGE, INEP, Implurb e demais órgãos municipais.
6. Garantir que os links funcionem quando publicados no GitHub Pages.
7. Ao final, explique quais arquivos foram criados ou alterados.
        """
    ),
    h(2, "2.3 Resultado esperado"),
    p(
        "Após executar o prompt, o arquivo index.html deve abrir no navegador e apresentar uma tela inicial com links para "
        "a metodologia e para o geoportal. No GitHub Pages, o endereço principal do projeto deve abrir automaticamente esse arquivo."
    ),
    h(2, "2.4 Validação do Portal Hub"),
    bullets(
        [
            "Abrir index.html no navegador local.",
            "Clicar no link da metodologia e confirmar abertura correta.",
            "Clicar no link do geoportal e confirmar abertura correta.",
            "Verificar se o texto não promete dados reais quando os indicadores forem simulados.",
            "Conferir se a página se adapta a telas menores."
        ]
    ),
    h(1, "3. Prompt 2: Criar o Portal da Metodologia"),
    p(
        "O portal da metodologia é a página principal de explicação técnica. Ele deve transformar o estudo de demanda escolar "
        "em uma sequência compreensível de etapas, dados, análises, indicadores e produtos esperados."
    ),
    h(2, "3.1 Objetivo do Prompt 2"),
    bullets(
        [
            "Criar ou revisar o arquivo metodologia_demanda_escolar_manaus.html.",
            "Explicar a metodologia em linguagem didática, mas tecnicamente consistente.",
            "Separar análise de demanda, oferta, acessibilidade, prioridade territorial e viabilidade de terrenos.",
            "Indicar quais informações devem ser coletadas em cada etapa.",
            "Registrar fontes oficiais e bases recomendadas."
        ]
    ),
    h(2, "3.2 Prompt sugerido para copiar no Antigravity"),
    code(
        """
Crie uma página HTML chamada metodologia_demanda_escolar_manaus.html para apresentar, de forma didática e técnica, uma metodologia de análise de demanda escolar e viabilidade territorial para implantação de novas unidades educacionais em Manaus.

Contexto:
- Usuária trabalha na Secretaria Municipal de Educação de Manaus, setor de geoprocessamento.
- A página será usada como material explicativo e poderá ser publicada no GitHub Pages.

Estruture a metodologia nas seguintes etapas:
1. Governança e padronização dos dados.
2. Diagnóstico da demanda escolar.
3. Diagnóstico da oferta existente.
4. Acessibilidade territorial.
5. Priorização territorial.
6. Definição do tipo de intervenção.
7. Triagem e classificação de terrenos.
8. Validação, cenários e decisão.

Para cada etapa, apresente:
- Objetivo da etapa.
- Informações necessárias.
- Análises utilizadas.
- Indicadores possíveis.
- Produto esperado.

Inclua uma seção de fontes e bases de dados, considerando:
- IBGE Censo Demográfico 2022;
- INEP Censo Escolar;
- dados internos da SEMED;
- Plano Diretor e bases urbanísticas do Município de Manaus/Implurb;
- manuais e orientações do FNDE;
- bases geográficas municipais;
- dados de transporte, risco ambiental, expansão urbana e equipamentos públicos.

Use HTML, CSS e JavaScript no próprio arquivo. A página deve ter visual limpo, navegação por seções, cartões explicativos e linguagem acessível para equipe técnica e gestores.
        """
    ),
    h(2, "3.3 Etapas técnicas que a metodologia deve apresentar"),
    table(
        ["Etapa", "Pergunta respondida", "Análise principal"],
        [
            ["1. Dados", "Quais bases existem e estão confiáveis?", "Auditoria, padronização e geocodificação."],
            ["2. Demanda", "Onde há mais crianças ou estudantes sem atendimento adequado?", "Projeção populacional, matrícula, fila, déficit e crescimento urbano."],
            ["3. Oferta", "Onde estão as escolas e qual capacidade elas têm?", "Capacidade física, turnos, vagas, turmas, infraestrutura e raio de atendimento."],
            ["4. Acessibilidade", "Quanto o estudante precisa se deslocar?", "Tempo de caminhada, transporte, barreiras físicas e análise de rede."],
            ["5. Prioridade", "Quais áreas precisam de intervenção primeiro?", "Índice multicritério com demanda, vulnerabilidade, oferta e acessibilidade."],
            ["6. Intervenção", "É preciso construir escola, ampliar, alugar ou reorganizar?", "Cenários de atendimento e custo-benefício territorial."],
            ["7. Terrenos", "Quais áreas são viáveis para implantação?", "Restrições urbanísticas, ambientais, fundiárias, risco e acessibilidade."],
            ["8. Validação", "A decisão é tecnicamente defensável?", "Revisão com setores responsáveis, mapas finais e matriz de decisão."],
        ],
    ),
    h(2, "3.4 Informações necessárias para alimentar a metodologia"),
    bullets(
        [
            "Dados populacionais por faixa etária, preferencialmente por setor censitário, grade estatística ou bairro.",
            "Matrículas por escola, etapa de ensino, turno, série/ano e endereço dos estudantes, respeitando regras de proteção de dados pessoais.",
            "Capacidade de atendimento das escolas existentes, incluindo salas, turnos, vagas, turmas e restrições físicas.",
            "Localização das escolas, CMEIs, terrenos públicos, equipamentos públicos e áreas de expansão urbana.",
            "Camadas de malha viária, hidrografia, áreas de risco, áreas protegidas, zoneamento urbano e restrições legais.",
            "Dados de vulnerabilidade social, renda, ocupações, novos empreendimentos habitacionais e crescimento populacional.",
            "Parâmetros técnicos de distância, tempo de deslocamento, tamanho de terreno e padrões construtivos."
        ]
    ),
    h(1, "4. Interação entre Antigravity e GitHub para Publicação"),
    p(
        "Depois que o Antigravity cria ou altera os arquivos, o GitHub Desktop deve mostrar esses arquivos como alterações locais. "
        "A publicação acontece em duas camadas: primeiro o envio dos arquivos para o repositório; depois a ativação do GitHub Pages para visualizar os HTMLs como site."
    ),
    h(2, "4.1 Fluxo de trabalho recomendado"),
    steps(
        [
            "Abrir a pasta do repositório no Antigravity.",
            "Executar o Prompt 1 e validar o index.html no navegador.",
            "Executar o Prompt 2 e validar metodologia_demanda_escolar_manaus.html.",
            "Se houver geoportal, validar modelo_geoportal_demanda_escolar.html e os arquivos GeoJSON.",
            "Abrir o GitHub Desktop e conferir a lista de arquivos modificados.",
            "Escrever uma mensagem de commit clara, por exemplo: Adiciona manual e metodologia de demanda escolar.",
            "Clicar em Commit to main.",
            "Clicar em Push origin para enviar ao GitHub.",
            "No GitHub, acessar Settings > Pages e publicar a branch main na pasta /(root).",
            "Abrir a URL do GitHub Pages e testar os links."
        ]
    ),
    h(2, "4.2 Comandos equivalentes no terminal"),
    p(
        "Quando necessário, o mesmo fluxo pode ser conferido pelo terminal. No computador usado neste projeto, o Git disponível estava dentro da instalação do GitHub Desktop."
    ),
    code(
        r"""
# Entrar na pasta do repositório clonado
cd "C:\Users\Juliane.santos\Documents\GitHub\Planejamento-Educacional-Territorial"

# Caminho do Git embutido no GitHub Desktop
$git='C:\Users\Juliane.santos\AppData\Local\GitHubDesktop\app-3.5.12\resources\app\git\cmd\git.exe'

# Conferir situação do repositório
& $git status -sb
& $git remote -v
& $git branch --show-current

# Adicionar arquivos
& $git add index.html metodologia_demanda_escolar_manaus.html modelo_geoportal_demanda_escolar.html

# Criar commit
& $git commit -m "Adiciona metodologia de demanda e portal do projeto"

# Enviar para o GitHub
& $git push origin main
        """
    ),
    h(2, "4.3 Por que o HTML não aparece como site diretamente no GitHub?"),
    p(
        "Ao clicar em um arquivo .html dentro do repositório, o GitHub normalmente mostra o código-fonte. Isso é esperado. "
        "Para visualizar a página como site, é necessário usar o GitHub Pages. Depois de ativado, o endereço público deve ser:"
    ),
    code(PROJECT["pages"]),
    h(2, "4.4 Ativação do GitHub Pages"),
    steps(
        [
            "Abrir o repositório no navegador.",
            "Clicar em Settings.",
            "No menu lateral, clicar em Pages.",
            "Em Source, selecionar Deploy from a branch.",
            "Em Branch, selecionar main.",
            "Em Folder, selecionar /(root).",
            "Clicar em Save.",
            "Aguardar alguns minutos até o GitHub gerar a página.",
            "Abrir a URL publicada e testar index.html, metodologia e geoportal."
        ]
    ),
    h(1, "5. Checklist final de validação"),
    table(
        ["Verificação", "Resultado esperado"],
        [
            ["GitHub Desktop autenticado", "Conta logada e repositório aberto."],
            ["Antigravity aberto na pasta correta", "Arquivos do projeto visíveis no editor."],
            ["index.html", "Abre como página inicial e linka metodologia e geoportal."],
            ["metodologia_demanda_escolar_manaus.html", "Apresenta etapas, dados, análises, indicadores e fontes."],
            ["modelo_geoportal_demanda_escolar.html", "Carrega o mapa/protótipo e permite interação básica."],
            ["Commit criado", "Histórico registra a alteração com mensagem clara."],
            ["Push realizado", "Arquivos aparecem no GitHub remoto."],
            ["GitHub Pages ativo", "Página pública abre como site, não como código."],
        ],
    ),
    h(1, "6. Fontes utilizadas e bases recomendadas"),
    p(
        "As fontes abaixo sustentam tanto o procedimento de publicação quanto a metodologia técnica de demanda e viabilidade territorial."
    ),
    bullets(
        [
            "Google Antigravity - documentação e download oficial: https://antigravity.google/ e https://antigravity.google/docs",
            "Codelab Google Antigravity - primeiros passos: https://codelabs.developers.google.com/getting-started-google-antigravity",
            "GitHub Docs - GitHub Desktop: https://docs.github.com/en/desktop",
            "GitHub Pages: https://pages.github.com/",
            "IBGE - Censo Demográfico 2022: https://www.ibge.gov.br/estatisticas/sociais/rendimento-despesa-e-consumo/22827-censo-demografico-2022.html",
            "INEP - Microdados do Censo Escolar: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-escolar",
            "SEMEF/IPAAM - Zonas Administrativas de Manaus: https://gis.ipaam.am.gov.br/server/rest/services/01_Publicacoes_MPF/zonas_adm_manaus_semef/FeatureServer/7",
            "Implurb/Prefeitura de Manaus - mapas urbanísticos e anexos do Plano Diretor: https://www.manaus.am.gov.br/implurb/",
            "FNDE - orientações técnicas para infraestrutura escolar: https://www.gov.br/fnde/pt-br",
        ]
    ),
    h(1, "7. Encerramento"),
    p(
        "Com esse procedimento, a equipe consegue reproduzir o processo completo: configurar ferramentas, gerar a página inicial, "
        "montar o portal metodológico, versionar os arquivos e publicar a visualização pelo GitHub Pages. O ponto mais importante "
        "é manter a separação entre metodologia, protótipo demonstrativo e dados oficiais. A metodologia pode ser estável; os indicadores "
        "devem ser atualizados sempre que novas bases forem incorporadas."
    ),
]


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for margin, value in [("top", top), ("start", start), ("bottom", bottom), ("end", end)]:
        node = tc_mar.find(qn(f"w:{margin}"))
        if node is None:
            node = OxmlElement(f"w:{margin}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def set_table_borders(table_obj, color="D8E0DF", size="6"):
    borders = table_obj._tbl.tblPr.first_child_found_in("w:tblBorders")
    if borders is None:
        borders = OxmlElement("w:tblBorders")
        table_obj._tbl.tblPr.append(borders)
    for edge in ["top", "left", "bottom", "right", "insideH", "insideV"]:
        element = borders.find(qn(f"w:{edge}"))
        if element is None:
            element = OxmlElement(f"w:{edge}")
            borders.append(element)
        element.set(qn("w:val"), "single")
        element.set(qn("w:sz"), size)
        element.set(qn("w:space"), "0")
        element.set(qn("w:color"), color)


def configure_doc(doc):
    section = doc.sections[0]
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.85)
    section.right_margin = Inches(0.85)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal._element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    normal.font.size = Pt(10.5)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.12

    for style_name, size, color in [
        ("Heading 1", 15, "2E74B5"),
        ("Heading 2", 12.5, "1F4D78"),
        ("Heading 3", 11.5, "1F4D78"),
    ]:
        style = styles[style_name]
        style.font.name = "Calibri"
        style._element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        style.font.bold = True
        style.paragraph_format.space_before = Pt(10)
        style.paragraph_format.space_after = Pt(5)


def add_docx_code(doc, text):
    for line in text.splitlines():
        para = doc.add_paragraph()
        para.paragraph_format.left_indent = Inches(0.15)
        para.paragraph_format.right_indent = Inches(0.05)
        para.paragraph_format.space_after = Pt(1)
        run = para.add_run(line if line else " ")
        run.font.name = "Consolas"
        run._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor.from_string("1F2933")


def add_docx_note(doc, text):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = 0
    set_table_borders(tbl, color="E2C044", size="8")
    cell = tbl.cell(0, 0)
    set_cell_shading(cell, "FFF8DB")
    set_cell_margins(cell, top=120, bottom=120, start=160, end=160)
    para = cell.paragraphs[0]
    run = para.add_run("Nota: ")
    run.bold = True
    para.add_run(text)


def build_docx():
    doc = Document()
    configure_doc(doc)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(4)
    run = title.add_run("Manual Técnico")
    run.font.name = "Calibri"
    run.font.size = Pt(24)
    run.font.bold = True
    run.font.color.rgb = RGBColor.from_string("1F4D78")

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = subtitle.add_run("Procedimentos para obtenção do HTML da Metodologia de Demanda e Viabilidade Territorial")
    run.font.size = Pt(13)
    run.font.color.rgb = RGBColor.from_string("1F2933")

    meta = doc.add_table(rows=4, cols=2)
    meta.style = "Table Grid"
    set_table_borders(meta)
    meta_rows = [
        ("Projeto", PROJECT["nome"]),
        ("Município", PROJECT["municipio"]),
        ("Repositório", PROJECT["repositorio"]),
        ("Data de referência", PROJECT["data"]),
    ]
    for row, values in zip(meta.rows, meta_rows):
        for idx, value in enumerate(values):
            cell = row.cells[idx]
            set_cell_margins(cell)
            cell.text = value
            if idx == 0:
                set_cell_shading(cell, "F2F4F7")
                for run in cell.paragraphs[0].runs:
                    run.bold = True

    doc.add_paragraph()

    for item in CONTENT:
        if item["type"] == "h":
            doc.add_heading(item["text"], level=item["level"])
        elif item["type"] == "p":
            doc.add_paragraph(item["text"])
        elif item["type"] == "note":
            add_docx_note(doc, item["text"])
        elif item["type"] == "bullets":
            for entry in item["items"]:
                doc.add_paragraph(entry, style="List Bullet")
        elif item["type"] == "steps":
            for entry in item["items"]:
                doc.add_paragraph(entry, style="List Number")
        elif item["type"] == "code":
            add_docx_code(doc, item["text"])
        elif item["type"] == "table":
            tbl = doc.add_table(rows=1, cols=len(item["headers"]))
            tbl.style = "Table Grid"
            set_table_borders(tbl)
            for idx, header in enumerate(item["headers"]):
                cell = tbl.rows[0].cells[idx]
                cell.text = header
                set_cell_shading(cell, "E8EEF5")
                set_cell_margins(cell)
                for run in cell.paragraphs[0].runs:
                    run.bold = True
            for row_values in item["rows"]:
                row_cells = tbl.add_row().cells
                for idx, value in enumerate(row_values):
                    row_cells[idx].text = value
                    set_cell_margins(row_cells[idx])
            doc.add_paragraph()

    doc.save(OUT_DOCX)


def markdown_table(headers, rows):
    out = []
    out.append("| " + " | ".join(headers) + " |")
    out.append("| " + " | ".join(["---"] * len(headers)) + " |")
    for row in rows:
        clean = [str(value).replace("\n", " ").replace("|", "\\|") for value in row]
        out.append("| " + " | ".join(clean) + " |")
    return "\n".join(out)


def build_markdown():
    lines = [
        "# Manual Técnico",
        "",
        "Procedimentos para obtenção do HTML da Metodologia de Demanda e Viabilidade Territorial",
        "",
        f"Projeto: {PROJECT['nome']}",
        f"Município: {PROJECT['municipio']}",
        f"Repositório: {PROJECT['repositorio']}",
        f"Data de referência: {PROJECT['data']}",
        "",
    ]
    for item in CONTENT:
        if item["type"] == "h":
            lines.extend(["", "#" * item["level"] + " " + item["text"], ""])
        elif item["type"] == "p":
            lines.extend([item["text"], ""])
        elif item["type"] == "note":
            lines.extend(["> **Nota:** " + item["text"], ""])
        elif item["type"] == "bullets":
            lines.extend([f"- {entry}" for entry in item["items"]])
            lines.append("")
        elif item["type"] == "steps":
            lines.extend([f"{idx}. {entry}" for idx, entry in enumerate(item["items"], start=1)])
            lines.append("")
        elif item["type"] == "code":
            lines.extend(["```", item["text"], "```", ""])
        elif item["type"] == "table":
            lines.extend([markdown_table(item["headers"], item["rows"]), ""])
    OUT_MD.write_text("\n".join(lines).strip() + "\n", encoding="utf-8")


def build_html():
    html_parts = []
    for item in CONTENT:
        if item["type"] == "h":
            level = min(item["level"] + 1, 6)
            html_parts.append(f"<h{level}>{escape(item['text'])}</h{level}>")
        elif item["type"] == "p":
            html_parts.append(f"<p>{escape(item['text'])}</p>")
        elif item["type"] == "note":
            html_parts.append(f"<aside class='note'><strong>Nota:</strong> {escape(item['text'])}</aside>")
        elif item["type"] == "bullets":
            html_parts.append("<ul>" + "".join(f"<li>{escape(entry)}</li>" for entry in item["items"]) + "</ul>")
        elif item["type"] == "steps":
            html_parts.append("<ol>" + "".join(f"<li>{escape(entry)}</li>" for entry in item["items"]) + "</ol>")
        elif item["type"] == "code":
            html_parts.append(f"<pre><code>{escape(item['text'])}</code></pre>")
        elif item["type"] == "table":
            head = "".join(f"<th>{escape(header)}</th>" for header in item["headers"])
            rows = []
            for row in item["rows"]:
                rows.append("<tr>" + "".join(f"<td>{escape(str(value))}</td>" for value in row) + "</tr>")
            html_parts.append(f"<div class='table-wrap'><table><thead><tr>{head}</tr></thead><tbody>{''.join(rows)}</tbody></table></div>")

    html = f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Manual Técnico - Metodologia de Demanda e Viabilidade Territorial</title>
  <style>
    :root {{
      --blue: #1f4d78;
      --blue-2: #2e74b5;
      --ink: #1f2933;
      --muted: #5f6f7a;
      --line: #d8e0df;
      --soft: #f2f4f7;
      --note: #fff8db;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: Calibri, Arial, sans-serif;
      background: #eef3f7;
      color: var(--ink);
      line-height: 1.55;
    }}
    header {{
      background: linear-gradient(135deg, #0b2545, #1f4d78 55%, #2e74b5);
      color: white;
      padding: 44px 24px;
    }}
    .wrap {{
      width: min(1120px, calc(100% - 32px));
      margin: 0 auto;
    }}
    header h1 {{
      margin: 0 0 8px;
      font-size: clamp(2rem, 4vw, 3.25rem);
    }}
    header p {{
      max-width: 920px;
      margin: 4px 0;
      color: #e8eef5;
    }}
    main {{
      width: min(1120px, calc(100% - 32px));
      margin: -24px auto 48px;
      background: white;
      border: 1px solid var(--line);
      border-radius: 18px;
      box-shadow: 0 18px 45px rgba(15, 34, 58, .13);
      padding: clamp(22px, 4vw, 44px);
    }}
    h2 {{
      margin-top: 36px;
      color: var(--blue);
      border-bottom: 2px solid #e8eef5;
      padding-bottom: 6px;
    }}
    h3 {{
      margin-top: 24px;
      color: var(--blue);
    }}
    p, li {{ font-size: 1.02rem; }}
    .note {{
      background: var(--note);
      border-left: 5px solid #e2c044;
      border-radius: 10px;
      padding: 14px 16px;
      margin: 16px 0;
    }}
    pre {{
      background: #111827;
      color: #e5e7eb;
      padding: 16px;
      border-radius: 12px;
      overflow: auto;
      font-size: .92rem;
    }}
    code {{ font-family: Consolas, 'Courier New', monospace; }}
    .table-wrap {{
      overflow-x: auto;
      margin: 16px 0 22px;
      border: 1px solid var(--line);
      border-radius: 12px;
    }}
    table {{
      border-collapse: collapse;
      width: 100%;
      min-width: 720px;
    }}
    th, td {{
      padding: 11px 12px;
      border-bottom: 1px solid var(--line);
      vertical-align: top;
    }}
    th {{
      text-align: left;
      background: var(--soft);
      color: #0b2545;
    }}
    footer {{
      width: min(1120px, calc(100% - 32px));
      margin: 0 auto 40px;
      color: var(--muted);
      font-size: .92rem;
    }}
  </style>
</head>
<body>
  <header>
    <div class="wrap">
      <h1>Manual Técnico</h1>
      <p>Procedimentos para obtenção do HTML da Metodologia de Demanda e Viabilidade Territorial</p>
      <p><strong>Projeto:</strong> {escape(PROJECT['nome'])} · <strong>Município:</strong> {escape(PROJECT['municipio'])} · <strong>Data:</strong> {escape(PROJECT['data'])}</p>
    </div>
  </header>
  <main>
    {''.join(html_parts)}
  </main>
  <footer>
    Repositório do projeto: <a href="{escape(PROJECT['repositorio'])}">{escape(PROJECT['repositorio'])}</a>
  </footer>
</body>
</html>
"""
    OUT_HTML.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    build_markdown()
    build_html()
    build_docx()
    print(OUT_MD)
    print(OUT_HTML)
    print(OUT_DOCX)
