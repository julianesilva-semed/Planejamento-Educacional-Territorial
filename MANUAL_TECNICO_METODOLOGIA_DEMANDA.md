# Manual Técnico

Procedimentos para obtenção do HTML da Metodologia de Demanda e Viabilidade Territorial

Projeto: Planejamento Educacional Territorial
Município: Manaus/AM
Repositório: https://github.com/julianesilva-semed/Planejamento-Educacional-Territorial.git
Data de referência: 23/06/2026


# 1. Configuração Inicial: Antigravity e GitHub

Esta etapa prepara o ambiente de trabalho para criar, revisar, salvar e publicar os arquivos HTML da metodologia de demanda escolar e viabilidade territorial. A lógica é simples: o Antigravity é usado como ambiente de criação assistida por IA e edição do projeto; o GitHub Desktop é usado para autenticar, versionar e enviar os arquivos para o repositório; o GitHub Pages transforma os arquivos HTML em site público.

> **Nota:** Observação técnica: o fluxo descrito é aplicável ao Antigravity. No projeto atual, o mesmo padrão de trabalho foi executado em um ambiente de agente de codificação com editor, terminal e navegador, e depois publicado no repositório GitHub informado.


## 1.1 Instalação e Autenticação do GitHub (GitHub Desktop)

O GitHub Desktop facilita a conexão com o GitHub porque já inclui autenticação visual, clonagem de repositórios, controle de alterações, commit, push e fetch sem exigir que a pessoa usuária domine Git por linha de comando.

1. Acesse a página oficial do GitHub Desktop e baixe o instalador para Windows.
2. Instale o aplicativo e abra o GitHub Desktop.
3. Clique em Sign in to GitHub.com e autentique com a conta institucional ou pessoal autorizada.
4. Configure nome e e-mail para os commits, caso o aplicativo solicite.
5. Clone o repositório do projeto usando a opção File > Clone repository.
6. Informe o repositório: https://github.com/julianesilva-semed/Planejamento-Educacional-Territorial.git.
7. Escolha a pasta local padrão: C:\Users\Juliane.santos\Documents\GitHub\Planejamento-Educacional-Territorial.
8. Confirme se a branch atual é main e se o repositório não apresenta conflitos.

| Item | Valor utilizado no projeto |
| --- | --- |
| Repositório remoto | https://github.com/julianesilva-semed/Planejamento-Educacional-Territorial.git |
| Branch principal | main |
| Pasta local do clone | C:\Users\Juliane.santos\Documents\GitHub\Planejamento-Educacional-Territorial |
| Página pública esperada | https://julianesilva-semed.github.io/Planejamento-Educacional-Territorial/ |


## 1.2 Instalação do Antigravity

O Antigravity deve ser instalado a partir da página oficial do produto. Depois da instalação, ele deve ser aberto sobre a pasta do projeto, de preferência a pasta já clonada pelo GitHub Desktop. Isso garante que as alterações feitas pela IA apareçam imediatamente como arquivos modificados no GitHub Desktop.

1. Acesse o site oficial do Antigravity: https://antigravity.google/.
2. Baixe a versão compatível com Windows.
3. Execute o instalador e conclua a configuração inicial.
4. Abra o Antigravity e selecione Open Folder ou equivalente.
5. Escolha a pasta do repositório clonado no GitHub Desktop.
6. Confirme se o Antigravity consegue visualizar os arquivos index.html, metodologia_demanda_escolar_manaus.html e modelo_geoportal_demanda_escolar.html.
7. Abra o painel de agente/chat do Antigravity para iniciar os prompts de criação e ajuste.

> **Nota:** Boa prática: antes de pedir alterações, peça ao Antigravity para listar os arquivos do projeto e explicar o que cada um faz. Isso evita editar a pasta errada.


## 1.3 Organização inicial da pasta do projeto

A pasta do projeto deve conter os arquivos HTML principais e, quando houver mapa, os arquivos GeoJSON usados pelo geoportal. A organização mínima recomendada é a seguinte:

| Arquivo | Função |
| --- | --- |
| index.html | Página inicial ou Portal Hub do projeto. |
| metodologia_demanda_escolar_manaus.html | Página da metodologia de demanda escolar e viabilidade territorial. |
| modelo_geoportal_demanda_escolar.html | Protótipo de geoportal com mapa, camadas e painel analítico. |
| zonas_adm_manaus_semef.geojson | Base GeoJSON bruta com zonas administrativas de Manaus. |
| zoneamento_manaus_administrativo.geojson | Base tratada para uso no geoportal. |


# 2. Prompt 1: Criar a Página Inicial (Portal Hub)

A página inicial funciona como porta de entrada do projeto. Ela não precisa conter toda a metodologia; sua função é orientar o usuário e oferecer acesso rápido aos principais produtos.


## 2.1 Objetivo do Prompt 1

- Criar uma página HTML chamada index.html.
- Apresentar o projeto Planejamento Educacional Territorial.
- Incluir botões ou cartões de acesso para a metodologia e para o geoportal.
- Explicar que o conteúdo é demonstrativo e que os indicadores do geoportal podem ser substituídos por bases oficiais.
- Preparar a página para funcionar no GitHub Pages.


## 2.2 Prompt sugerido para copiar no Antigravity

```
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
        
```


## 2.3 Resultado esperado

Após executar o prompt, o arquivo index.html deve abrir no navegador e apresentar uma tela inicial com links para a metodologia e para o geoportal. No GitHub Pages, o endereço principal do projeto deve abrir automaticamente esse arquivo.


## 2.4 Validação do Portal Hub

- Abrir index.html no navegador local.
- Clicar no link da metodologia e confirmar abertura correta.
- Clicar no link do geoportal e confirmar abertura correta.
- Verificar se o texto não promete dados reais quando os indicadores forem simulados.
- Conferir se a página se adapta a telas menores.


# 3. Prompt 2: Criar o Portal da Metodologia

O portal da metodologia é a página principal de explicação técnica. Ele deve transformar o estudo de demanda escolar em uma sequência compreensível de etapas, dados, análises, indicadores e produtos esperados.


## 3.1 Objetivo do Prompt 2

- Criar ou revisar o arquivo metodologia_demanda_escolar_manaus.html.
- Explicar a metodologia em linguagem didática, mas tecnicamente consistente.
- Separar análise de demanda, oferta, acessibilidade, prioridade territorial e viabilidade de terrenos.
- Indicar quais informações devem ser coletadas em cada etapa.
- Registrar fontes oficiais e bases recomendadas.


## 3.2 Prompt sugerido para copiar no Antigravity

```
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
        
```


## 3.3 Etapas técnicas que a metodologia deve apresentar

| Etapa | Pergunta respondida | Análise principal |
| --- | --- | --- |
| 1. Dados | Quais bases existem e estão confiáveis? | Auditoria, padronização e geocodificação. |
| 2. Demanda | Onde há mais crianças ou estudantes sem atendimento adequado? | Projeção populacional, matrícula, fila, déficit e crescimento urbano. |
| 3. Oferta | Onde estão as escolas e qual capacidade elas têm? | Capacidade física, turnos, vagas, turmas, infraestrutura e raio de atendimento. |
| 4. Acessibilidade | Quanto o estudante precisa se deslocar? | Tempo de caminhada, transporte, barreiras físicas e análise de rede. |
| 5. Prioridade | Quais áreas precisam de intervenção primeiro? | Índice multicritério com demanda, vulnerabilidade, oferta e acessibilidade. |
| 6. Intervenção | É preciso construir escola, ampliar, alugar ou reorganizar? | Cenários de atendimento e custo-benefício territorial. |
| 7. Terrenos | Quais áreas são viáveis para implantação? | Restrições urbanísticas, ambientais, fundiárias, risco e acessibilidade. |
| 8. Validação | A decisão é tecnicamente defensável? | Revisão com setores responsáveis, mapas finais e matriz de decisão. |


## 3.4 Informações necessárias para alimentar a metodologia

- Dados populacionais por faixa etária, preferencialmente por setor censitário, grade estatística ou bairro.
- Matrículas por escola, etapa de ensino, turno, série/ano e endereço dos estudantes, respeitando regras de proteção de dados pessoais.
- Capacidade de atendimento das escolas existentes, incluindo salas, turnos, vagas, turmas e restrições físicas.
- Localização das escolas, CMEIs, terrenos públicos, equipamentos públicos e áreas de expansão urbana.
- Camadas de malha viária, hidrografia, áreas de risco, áreas protegidas, zoneamento urbano e restrições legais.
- Dados de vulnerabilidade social, renda, ocupações, novos empreendimentos habitacionais e crescimento populacional.
- Parâmetros técnicos de distância, tempo de deslocamento, tamanho de terreno e padrões construtivos.


# 4. Interação entre Antigravity e GitHub para Publicação

Depois que o Antigravity cria ou altera os arquivos, o GitHub Desktop deve mostrar esses arquivos como alterações locais. A publicação acontece em duas camadas: primeiro o envio dos arquivos para o repositório; depois a ativação do GitHub Pages para visualizar os HTMLs como site.


## 4.1 Fluxo de trabalho recomendado

1. Abrir a pasta do repositório no Antigravity.
2. Executar o Prompt 1 e validar o index.html no navegador.
3. Executar o Prompt 2 e validar metodologia_demanda_escolar_manaus.html.
4. Se houver geoportal, validar modelo_geoportal_demanda_escolar.html e os arquivos GeoJSON.
5. Abrir o GitHub Desktop e conferir a lista de arquivos modificados.
6. Escrever uma mensagem de commit clara, por exemplo: Adiciona manual e metodologia de demanda escolar.
7. Clicar em Commit to main.
8. Clicar em Push origin para enviar ao GitHub.
9. No GitHub, acessar Settings > Pages e publicar a branch main na pasta /(root).
10. Abrir a URL do GitHub Pages e testar os links.


## 4.2 Comandos equivalentes no terminal

Quando necessário, o mesmo fluxo pode ser conferido pelo terminal. No computador usado neste projeto, o Git disponível estava dentro da instalação do GitHub Desktop.

```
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
        
```


## 4.3 Por que o HTML não aparece como site diretamente no GitHub?

Ao clicar em um arquivo .html dentro do repositório, o GitHub normalmente mostra o código-fonte. Isso é esperado. Para visualizar a página como site, é necessário usar o GitHub Pages. Depois de ativado, o endereço público deve ser:

```
https://julianesilva-semed.github.io/Planejamento-Educacional-Territorial/
```


## 4.4 Ativação do GitHub Pages

1. Abrir o repositório no navegador.
2. Clicar em Settings.
3. No menu lateral, clicar em Pages.
4. Em Source, selecionar Deploy from a branch.
5. Em Branch, selecionar main.
6. Em Folder, selecionar /(root).
7. Clicar em Save.
8. Aguardar alguns minutos até o GitHub gerar a página.
9. Abrir a URL publicada e testar index.html, metodologia e geoportal.


# 5. Checklist final de validação

| Verificação | Resultado esperado |
| --- | --- |
| GitHub Desktop autenticado | Conta logada e repositório aberto. |
| Antigravity aberto na pasta correta | Arquivos do projeto visíveis no editor. |
| index.html | Abre como página inicial e linka metodologia e geoportal. |
| metodologia_demanda_escolar_manaus.html | Apresenta etapas, dados, análises, indicadores e fontes. |
| modelo_geoportal_demanda_escolar.html | Carrega o mapa/protótipo e permite interação básica. |
| Commit criado | Histórico registra a alteração com mensagem clara. |
| Push realizado | Arquivos aparecem no GitHub remoto. |
| GitHub Pages ativo | Página pública abre como site, não como código. |


# 6. Fontes utilizadas e bases recomendadas

As fontes abaixo sustentam tanto o procedimento de publicação quanto a metodologia técnica de demanda e viabilidade territorial.

- Google Antigravity - documentação e download oficial: https://antigravity.google/ e https://antigravity.google/docs
- Codelab Google Antigravity - primeiros passos: https://codelabs.developers.google.com/getting-started-google-antigravity
- GitHub Docs - GitHub Desktop: https://docs.github.com/en/desktop
- GitHub Pages: https://pages.github.com/
- IBGE - Censo Demográfico 2022: https://www.ibge.gov.br/estatisticas/sociais/rendimento-despesa-e-consumo/22827-censo-demografico-2022.html
- INEP - Microdados do Censo Escolar: https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-escolar
- SEMEF/IPAAM - Zonas Administrativas de Manaus: https://gis.ipaam.am.gov.br/server/rest/services/01_Publicacoes_MPF/zonas_adm_manaus_semef/FeatureServer/7
- Implurb/Prefeitura de Manaus - mapas urbanísticos e anexos do Plano Diretor: https://www.manaus.am.gov.br/implurb/
- FNDE - orientações técnicas para infraestrutura escolar: https://www.gov.br/fnde/pt-br


# 7. Encerramento

Com esse procedimento, a equipe consegue reproduzir o processo completo: configurar ferramentas, gerar a página inicial, montar o portal metodológico, versionar os arquivos e publicar a visualização pelo GitHub Pages. O ponto mais importante é manter a separação entre metodologia, protótipo demonstrativo e dados oficiais. A metodologia pode ser estável; os indicadores devem ser atualizados sempre que novas bases forem incorporadas.
