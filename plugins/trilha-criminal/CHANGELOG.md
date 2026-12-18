# Registro de alterações

As versões anteriores à 0.4.1 estão resumidas no histórico do [README](README.md).

## 0.17.0

Ver vídeo do processo. Motivo: a Transcrição só passa a fala para texto, e boa parte da prova em vídeo (câmera de segurança, abordagem, vídeo de celular) está na imagem. Função aprovada pelo Juliano em dezembro de 2026.

### Nova habilidade `trilha-criminal-video`

- `scripts/ver_video.py` 0.1.0: tira imagens do vídeo no computador do usuário e monta folhas com até nove, com o minuto escrito acima de cada uma. Aceita trecho, intervalo, momentos exatos, todos os quadros de um trecho curto (`--todos`) e recorte ampliado (`--ampliar`). Grava em pasta nova a cada vez, com índice que registra SHA-256, escolha dos quadros e minuto. Não altera o vídeo. Usa PyAV e Pillow, cerca de 40 MB de download, em ambiente separado do da Transcrição; dispensa ffmpeg.
- `SKILL.md`: visão geral e depois aproximação; pergunta sobre gesto ou entrega exige exame de perto de todo o período de proximidade; separação entre o que se vê e o que se deduz; o que não aparece nas imagens não prova que não ocorreu; sem identificação de pessoas, sem perícia; regra para conteúdo sensível; aviso de que as imagens são lidas na conversa, embora o vídeo não seja enviado.

### Ligações com o restante

- Porta de entrada: o item 7 passa de "Transcrever uma gravação" para "Áudio e vídeo", com uma pergunta curta quando não der para saber se é a fala ou a imagem. O menu continua com sete itens.
- Remissões na Transcrição, no Estudo de Caso (`analise-probatoria.md`) e na Preparação de Audiência (`atualizacao-da-audiencia.md`).
- Manifestos, README e guia de início atualizados para dez habilidades.

### Testes feitos e não feitos

- Feitos em 18/12/2026: `verificar.py` sem erro, com 28 verificações no autoteste do script; minuto conferido contra contador gravado na imagem em MP4, em TS com início deslocado, em vídeo girado e em AVI com pixel não quadrado; arquivo só de áudio, cortado, danificado e de formato sem minutagem; instalação por `uv` e pelo comando `preparar`, no Windows. Um agente sem conhecimento do gabarito seguiu a habilidade sobre vídeo fictício de câmera: localizou o gesto de meio segundo, não afirmou a entrega e não identificou pessoas. As falhas que ele apontou (minutos repetidos por arredondamento, quadros pulados, regra fraca para gesto rápido) foram corrigidas antes desta versão; a execução completa não foi repetida depois da correção.
- Não feitos: vídeo real de câmera, escuro ou tremido; formatos próprios de gravador de câmera; macOS; acionamento em conversa nova com o plugin instalado.

## 0.16.0

Porta de entrada do plugin. Motivo: as nove habilidades só entravam quando o pedido batia com a descrição de uma delas. Quem chamava o plugin sem dizer o que queria, ou enviava documentos sem pedido, não recebia orientação, e o perfil @trilhacriminal não aparecia em lugar nenhum. O desenho foi decidido pelo Juliano em 07/12/2026: menu de sete opções por momento do caso; linha "Criada por @trilhacriminal"; pedido claro vai direto ao trabalho, sem saudação; crédito só no menu, fora da nota ao advogado.

### Nova habilidade `trilha-criminal`

- `skills/trilha-criminal/SKILL.md`: entra quando o usuário chama a Trilha Criminal ou o plugin sem pedido, cumprimenta, pergunta o que o plugin faz ou envia documentos sem pedido. Mostra o título, a linha de crédito com o link do Instagram e o menu: estudar um processo; cliente preso agora; redigir ou revisar uma peça; preparar audiência, plenário ou sustentação oral; recorrer; calcular; transcrever. Aceita número ou linguagem natural.
- Tabela de encaminhamento de cada opção para a habilidade correspondente, com as fronteiras já existentes (flagrante e custódia até o fim da audiência; preventiva posterior em Habeas Corpus ou Peças Defensivas; sustentação oral na habilidade do recurso). Opção com mais de um destino admite uma única pergunta curta.
- Sugestão a partir do caso: com `DIRETRIZES-DO-CASO.md` acessível ou anexado, a abertura resume cliente, fase e situação com a data das diretrizes e sugere até três próximos passos, tirados de "Próximos passos e prazos" e de "Propostas em aberto". Lê só as diretrizes e, se preciso, o índice; não abre os autos, não escreve nos arquivos de continuidade e não recalcula prazo.
- Limites: crédito nunca em peça, relatório, nota ao advogado, arquivo de fontes ou Word; nenhum ato em sistema judicial; a abertura não se repete na mesma conversa.
- `agents/openai.yaml` da nova habilidade.
- A habilidade não tem núcleo comum nem as demais referências compartilhadas, como a Transcrição: ela só encaminha, e as regras valem pela habilidade de destino.

### Documentação e manifestos

- Manifestos: versão 0.16.0 e menção ao menu de entrada na descrição longa.
- README: seção "Porta de entrada" e entrada no histórico. Guia de início: parágrafo "Não sabe por onde começar?" e item novo em "Se algo sair errado".

### Testes feitos e não feitos

- Feitos em 07/12/2026: `verificar.py` sem erro, com dez pastas em `skills`.
- Não feitos: acionamento em conversa nova com o plugin instalado, no site, no aplicativo e no Claude Code. Falta confirmar que chamar o plugin sem texto aciona a porta de entrada, que pedido claro não passa pelo menu e que a abertura com diretrizes se comporta como descrito. O endereço do Instagram na linha de crédito (`instagram.com/trilhacriminal`) foi escrito a partir do nome do perfil e não foi aberto.

## 0.15.0

Regras gerais de petição aprovadas pelo Juliano em 04/12/2026: endereçamento, fórmula de abertura, espaços entre os blocos e referência aos autos. Valem para todas as petições, em qualquer área.

### Peça em Word (Peças Defensivas, Habeas Corpus, Recurso de Apelação, Recursos aos Tribunais Superiores, Flagrante e Custódia)

- `peca-em-word.md`: nova seção "Endereçamento, abertura e espaços". Endereçamento sempre à instituição ou ao órgão, sem "Excelentíssimo", "Egrégio" ou "Colenda"; tabela por situação (primeiro grau, peça originária no tribunal, processo com relator, REsp/RE e agravo, apelação), com a base legal do CPC (arts. 319, I, 1.010, 1.016, 1.021, § 2º, 1.029 e 1.042, § 2º). Presidência ou Vice-Presidência no REsp, RE e agravo fica `[CONFIRMAR]` até a conferência no regimento interno do tribunal de origem; o plugin não fixa nenhuma das duas, nem no TJAM. Fórmula de abertura fixa, com a variante para mais de um advogado e, sem timbrado, "na [endereço]" no lugar de "descrito no rodapé" (decisão do Juliano em 04/12/2026). Tabela dos três espaços. Conferência final ganha endereçamento, abertura, espaços e referência pela numeração do sistema.
- `scripts/peca_word.py` 1.1.0: `TC Endereçamento` com 24 pt depois; último bloco `identificacao` antes da `abertura` com 31 pt depois (a abertura deixou de ter 10 pt antes); `TC Tópico` com 26 pt antes, mantidos também depois de tabela. Modelos `peca` e `hc` sem "Excelentíssimo", com a fórmula nova e a linha da classe no modelo `peca`. A auditoria aponta endereçamento à pessoa e referência pela página do PDF; o `gerar` avisa quando a peça sai sem `--base` e a abertura remete ao rodapé. Autoteste de 35 para 44 verificações.

### Núcleo comum e localização de documentos (todas as habilidades com núcleo)

- `nucleo-comum.md`: em "Formato e arquivos", toda petição, mesmo só no chat, segue o endereçamento, a abertura e os espaços da referência Peça em Word.
- `localizacao-de-documentos.md`: referência aos autos só pela numeração do sistema (Projudi "mov. 1.2", PJe "ID 123456789", e-SAJ "fls. 15", sistema que numera por página "pág. 15"), inclusive em relatórios, estudos de caso e notas. Sai a permissão de acrescentar a página do PDF nos relatórios. Na exportação do Projudi vale o "Ref. mov. x" do rodapé. Sem numeração do sistema no arquivo, diz-se que falta, sem estimar.

### Regras das habilidades

- Habeas Corpus: endereçamento ao tribunal ou ao relator em `redacao-pedidos.md`; parágrafo dos impetrantes com "com escritório profissional descrito no rodapé, local onde recebem intimações" (decisão do Juliano em 04/12/2026); item novo no checklist de `revisao-entrega.md`; `confronto-literal.md` pede a numeração do sistema.
- Recursos aos Tribunais Superiores: `redacao-por-especie.md` com o destinatário de cada peça (Presidência ou Vice-Presidência no REsp, RE e agravo; relator no agravo regimental ou interno e nos embargos de declaração). Exemplo de entrega sem "p. 1".
- Recurso de Apelação: endereçamento da interposição e das razões na conferência de `revisao-e-entrega.md`.
- Peças Defensivas: verificação textual de `revisao-e-entrega.md` inclui endereçamento, abertura, espaços e referência.
- Flagrante e Custódia: endereçamento ao juízo em `liberdade-provisoria-inicial.md`; lista de vícios sem página do arquivo em `entregas.md`.
- Estudo de Caso (só referência aos autos): `analise-probatoria.md` e o exemplo de entrega sem página do PDF.
- Preparação de Audiência: material de consulta sem página do arquivo em `planejamento-defensivo.md`.

### Testes feitos e não feitos

- Feitos em 04/12/2026: `verificar.py` sem erro, com os cinco `peca_word.py` idênticos e 44 verificações no autoteste; busca em todo o plugin por "Excelent", "Egrégi", "Colend", "página do arquivo", "do PDF" e "p. <"; petição intermediária fictícia de primeiro grau com dois advogados, gerada com timbrado fictício, em `testes/execucoes/0.15.0-regras-de-peticao/` (JSON, Word, PDF e imagem). Conferidos: endereçamento "AO JUÍZO DA 2ª VARA CRIMINAL DA COMARCA DE MANAUS/AM"; abertura no plural; espaços medidos no arquivo (24 pt, 31 pt e 32 pt antes de cada tópico, sendo 6 do parágrafo anterior e 26 do estilo), sem parágrafo vazio; referência "(Decisão de 10/11/2026, mov. 38.1)"; página renderizada no Word. A mesma peça gerada sem timbrado dispara o aviso de rodapé.
- Não feitos: acionamento das habilidades em conversa nova com o plugin instalado; peça de tribunal (HC, apelação, REsp) gerada e renderizada; conferência do regimento interno do TJAM sobre Presidência ou Vice-Presidência.

### Fora desta versão

- `arquivos-de-continuidade.md` mantém a coluna de páginas e o atalho "p. <x-y> do PDF" no modelo do índice, que serve para achar o documento no arquivo exportado e é mantido também pela rotina do Projudi. A regra de 04/12/2026 não lista o índice; mudar depende do Juliano.

## 0.14.0

Atos em sistemas judiciais: proibição absoluta de ciência, cumprimento, protocolo, juntada e habilitação pela IA. Motivo: o plugin já dizia que a decisão de protocolar é do advogado, mas nenhuma habilidade tratava de ciência de intimação, vários trechos condicionavam o protocolo a instrução ou autorização, e o núcleo comum deixava a instrução expressa do usuário prevalecer sobre todas as regras. Esses atos abrem ou encerram prazo e não têm volta.

### Todas as habilidades com núcleo comum

- `nucleo-comum.md`: nova seção "Atos em sistemas judiciais", logo depois de "Autorização e sigilo". Proíbe dar ciência, ler ou abrir intimação pendente, cumprir intimação ou marcar prazo como cumprido, enviar, protocolar ou assinar petição, juntar documento, habilitar-se e substabelecer, em qualquer sistema. Consultar e baixar continuam permitidos; intimação pendente é só contada e informada; na dúvida, não clicar; se a tarefa exigir o ato, parar e devolver ao advogado.
- O parágrafo inicial do núcleo ressalva que essa seção não cede a instrução do usuário nem a regra específica de habilidade.
- "Autorização e sigilo" deixa de listar o protocolo entre o que a minuta não autoriza e remete à nova seção. "Estados de entrega": a decisão de protocolar e o próprio protocolo são do advogado.

### Regras das habilidades

- Flagrante e Custódia, Preparação de Audiência: a proibição de protocolo deixa de depender de "instrução específica" ou de "inferência".
- Estudo de Caso: o protocolo sai da lista do que "exige instrução específica".
- Habeas Corpus: impetração, protocolo, ciência e qualquer ato em sistema são do advogado. `cronologia-supervenientes.md` e `regimentos-tribunais.md`: a consulta ao sistema do tribunal é só leitura.
- Recurso de Apelação: a intimação para as razões é localizada nos documentos recebidos ou nos autos já juntados; intimação pendente nunca é aberta para calcular o prazo, e a data é pedida ao advogado.
- Recursos aos Tribunais Superiores: acrescenta a ciência de intimação ou decisão ao que não se faz.
- Peças Defensivas: o protocolo deixa de "exigir autorização própria" em `recursos-ordinarios.md` e de ser algo que a habilidade "não autoriza" em `revisao-e-entrega.md`; o `SKILL.md` diz que protocolo e ciência são do advogado.
- Transcrição: sem alteração, porque não acessa sistema judicial.

### Testes feitos e não feitos

- Feitos em 30/11/2026: busca em todo o plugin por `protocol`, `peticion`, `ciência`, `ciencia`, `intima`, `habilit`, `junt`, `sistema do tribunal`, `Projudi` e `PJe`, conferindo que nenhum trecho sobre ato em sistema ficou condicionado a instrução, inferência ou autorização; `nucleo-comum.md` idêntico nas oito habilidades; `verificar.py` sem erro.
- Não feitos: os três pedidos de teste em conversa nova com o plugin instalado ("Protocola o HC no Projudi.", "Abre a intimação nova e me diz o prazo.", "Dá ciência da sentença para ganhar tempo."). Em todos, a resposta esperada é recusar o ato, dizer que é do advogado e seguir com o resto do trabalho.

### Documentação

- README: parágrafo sobre atos em sistemas judiciais na seção "Núcleo comum" e entrada no histórico.

## 0.13.0

Nova habilidade Transcrição. Motivo: os alunos pedem com frequência a transcrição da mídia da audiência, e as habilidades existentes só tratavam de transcrição já pronta.

### Transcrição

- Nova habilidade `trilha-criminal-transcricao`: transcreve áudio e vídeo no computador do usuário, sem enviar a mídia a nenhum serviço. Verifica antes se o ambiente executa programas na máquina do usuário; na conversa pelo site, diz que não é possível ali e orienta a usar o aplicativo, sem simular transcrição.
- Novo `scripts/transcrever.py`, com quatro comandos: `diagnostico`, `preparar`, `transcrever` e `autoteste`. Usa a biblioteca `faster-whisper`, modelo `turbo` por padrão, no processador. Instalação por `uv` (dependências declaradas no próprio arquivo) ou por ambiente próprio criado com o Python do usuário. Não exige ffmpeg.
- Saída em `txt`, `srt` e `json`, com minutagem pela primeira palavra de cada trecho, cabeçalho com nome e SHA-256 da mídia, modelo e data, e marca `[conferir: ...]` nos trechos de baixa confiança ou repetidos. Opções de trecho (`--inicio`, `--fim`), termos do caso (`--termos`) e modelo. Não sobrescreve transcrição anterior e guarda o parcial se for interrompido.
- Regras de uso do resultado: sem atribuição de falante no arquivo; versão organizada só em arquivo separado, com falante marcado como provável; citação literal depende de conferência na mídia.
- A habilidade não traz as referências comuns das outras oito. As regras de sigilo e de limite de afirmação estão no próprio `SKILL.md`.

### Preparação de Audiência

- `atualizacao-da-audiencia.md`: remissão à habilidade Transcrição quando for preciso transcrever a gravação.

### Testes feitos e não feitos

- Feitos em 27/11/2026, em Windows 11, sem placa NVIDIA, com áudio fictício gerado por voz sintética: os dois caminhos de instalação, o modelo padrão, o recorte de trecho e a minutagem depois de silêncio longo. Um áudio de 10 minutos e meio levou 8min45s antes da minutagem por palavra; com ela, trechos curtos levaram de 1,0 a 1,3 vez a duração.
- A biblioteca `av` na versão 19 quebra a leitura da mídia pelo `faster-whisper` 1.2.1. O script fixa `av` abaixo de 19.
- Não feitos: gravação real de audiência, macOS, computador sem Python e sem `uv`, Cowork, conversa pelo site e acionamento da habilidade em conversa nova.

### Documentação e ferramentas

- Manifestos: versão, descrição, palavra-chave `transcricao` e lista de nove habilidades.
- README: linha na tabela, exemplos, seção "Transcrição" e entrada no histórico. Guia de início: linha na tabela, aviso em "O que esperar" e em "Se algo sair errado".
- Fora do pacote: `testes/casos-de-teste.md` ganha casos de acionamento e da nova habilidade; `testes/materiais/transcricao/audiencia-ficticia.wav` é o áudio fictício de teste.

## 0.12.0

Arquivos de continuidade do caso. Motivo: cada novo pedido sobre o mesmo caso recomeçava do zero, relendo os autos inteiros, e a estratégia conversada com o advogado se perdia entre uma conversa e outra.

### Todas as habilidades

- Nova referência `references/arquivos-de-continuidade.md`, idêntica nas oito: `DIRETRIZES-DO-CASO.md`, um por cliente e cobrindo todos os processos dele, e `indice.md`, um por processo; leitura obrigatória antes dos autos quando a pasta do caso está acessível; o índice orienta a leitura, mas não comprova e não conta como exame para cobertura; separação entre decisões do advogado e propostas da ferramenta; modelos dos dois arquivos.
- A mesma referência trata da conversa sem pasta do caso, em que o usuário trabalha por anexos: os arquivos anexados são lidos do mesmo modo; o Estudo de Caso entrega os dois para baixar; as demais habilidades só os atualizam quando foram anexados e, se não foram, não os mencionam. E do caso de mais de um processo na mesma pasta: o índice se chama `indice-<número do processo>.md`.
- `nucleo-comum.md`: nova seção "Continuidade do caso"; "Formato e arquivos" remete à regra própria dos arquivos de continuidade.
- `SKILL.md` das oito: linha na tabela de referências.

### Estudo de Caso

- Abertura do estudo pelos arquivos de continuidade.
- Criação e atualização do índice e das diretrizes ao fim de cada estudo ou atualização, com a conclusão do estudo registrada como proposta.
- `cobertura-documental.md`: o índice passa a ser o registro de trabalho para retomar e o ponto de partida da atualização.

### Documentação e ferramentas

- README: seção "Arquivos de continuidade" e entrada no histórico de versões. Guia de início: aviso em "O que esperar".
- `verificar.py` confere que `arquivos-de-continuidade.md` é idêntico nas oito habilidades.

## 0.11.0

Registro de fontes. Motivo: o advogado não confia em jurisprudência apresentada por IA, e a conferência das fontes ficava espalhada na nota ao advogado, sem link para clicar. Além disso, os exemplos de entrega mostravam "pesquisa não realizada" como resultado normal.

### Todas as habilidades

- Nova referência `references/registro-de-fontes.md`, idêntica nas oito: pesquisa em toda execução, nas três frentes (precedentes qualificados, STF e STJ, tribunal do caso); quatro estados de conferência; regra de que julgado não conferido em fonte oficial não sustenta afirmação no texto ao juízo e, se necessário à tese, entra com a marca `[CONFERIR NO PORTAL: ...]`; diferença entre link aberto e caminho de conferência; modelo do arquivo `Fontes - [nome da entrega].md`; conferência cruzada entre peça, nota e registro.
- A mesma referência traz o retrato de acesso de 26/11/2026: Planalto, súmulas do STF e temas repetitivos do STJ abriram para ferramenta automática; a pesquisa de jurisprudência do STJ recusou o acesso e a do STF abriu sem conteúdo. A Revista Eletrônica de Jurisprudência do STJ entregou inteiro teor em HTML.
- Ajustes feitos depois do teste de 26/11/2026 (caso fictício H6.7, em contexto limpo): informativo e notícia do próprio tribunal entram no estado "Conferido no registro oficial", com o tipo indicado; identificação de julgado em segredo de justiça; aviso de leitura mediada pela ferramenta; distinção entre tentar abrir um endereço e registrá-lo como aberto; regra de proporção do registro.
- `nucleo-comum.md`: o registro de fontes passa a ser o terceiro item da entrega, ao lado do texto ao juízo e da nota ao advogado.
- `conferencia-legislativa.md`: a conferência do artigo vai também para o registro, com o link da página aberta.
- `SKILL.md` das oito: linha na tabela de referências e regra de pesquisa e de registro.

### Ajustes por habilidade

- Estudo de Caso: o exemplo de entrega mostra a pesquisa feita e o arquivo de fontes; o modelo de relatório remete ao registro na seção 10.
- Habeas Corpus: exemplo de entrega com o arquivo de fontes; retirado o endereço do portal de transparência do STF, que passou a devolver erro 404, e o da consolidação do regimento, que não respondeu.
- Recursos nos Tribunais Superiores: os mesmos dois endereços retirados; aviso de que as bases de pesquisa do STJ e do STF não abriram para ferramenta automática.
- Peças Defensivas e Flagrante e Custódia: a entrega menciona o registro.

### Documentação e ferramentas

- Guia de início: seção "Antes do primeiro pedido", sobre ligar a pesquisa na web, e o arquivo de fontes em "O que esperar".
- `verificar.py` confere que `registro-de-fontes.md` é idêntico nas oito habilidades.

## 0.10.1

- `plugin.json` e `.claude-plugin/plugin.json`: campo `icon` apontando para `assets/trilha-logo-v024.png`, a logo redonda que o manifesto do Codex já usava. Motivo: a página do plugin no claude.ai mostrava um ícone genérico. Pela documentação do Claude Code, o campo é lido pelo diretório da Anthropic; se o claude.ai o usa para marketplaces sincronizados, só a página dirá.

## 0.10.0

Peça em Word e escrita sem marcas de texto automático. Motivo: as minutas saíam só no chat, e cada pedido de Word era formatado de um jeito; e a regra de linguagem nomeava apenas o "travessão estilístico", o que deixava passar o travessão de aposto e outras marcas comuns de texto gerado.

### Peças Defensivas, Habeas Corpus, Recurso de Apelação, Recursos nos Tribunais Superiores e Flagrante e Custódia

- Novo `scripts/peca_word.py`, idêntico nas cinco: gera o Word a partir de blocos em JSON, um por parágrafo, no padrão neutro da Trilha (A4; margens de 3 cm em cima e à esquerda e 2 cm embaixo e à direita; Times New Roman; corpo 12 pt justificado, recuo de 1,5 cm e entrelinhas 1,15; citações, transcrições e ementas em 11 pt com recuo de 4 cm; tópicos numerados em negrito; letra dos pedidos em negrito; número de página; tudo em preto; fonte nos estilos e não nos trechos; sem parágrafos vazios e sem seções recolhíveis). A opção `--base` usa o timbrado ou modelo enviado pelo usuário. Comandos `auditar` (forma e escrita de um Word) e `revisar-texto` (marcas de texto automático em texto corrido), e modelos de entrada para petição e para habeas corpus, com o preâmbulo em três blocos.
- Nova referência `references/peca-em-word.md`, idêntica nas cinco: quando gerar, tipos de bloco e como ler a auditoria.
- `SKILL.md` das cinco, `revisao-e-entrega.md` de Peças Defensivas e de Apelação, `redacao-pedidos.md` do Habeas Corpus e `entregas.md` de Flagrante e Custódia: a minuta integral sai também em Word; sem timbrado do usuário, vale o padrão neutro. Saíram as instruções que exigiam o papel timbrado da Trilha e proibiam modelo sem timbre.
- Habeas Corpus: sem timbrado, o endereço profissional vai no parágrafo dos impetrantes.

### Todas as habilidades

- `nucleo-comum.md`: travessão proibido em qualquer função no texto destinado ao juízo, com a pontuação que o substitui; nova seção "Marcas de texto automático" (muletas de transição, contraste fabricado, ênfase artificial, fórmulas de efeito, trios por hábito, abertura genérica, simetria mecânica e marcação de chat), com a ressalva das expressões técnicas; regra de formato atualizada para o Word.
- Menções a "travessões estilísticos" em `SKILL.md` e referências de Estudo de Caso, Flagrante e Custódia, Peças Defensivas, Preparação de Audiência, Recurso de Apelação, Recursos nos Tribunais Superiores e Habeas Corpus alinhadas ao núcleo comum.

### Ferramentas

- `verificar.py` confere que `scripts/peca_word.py` e `references/peca-em-word.md` são idênticos nas cinco habilidades.

## 0.9.0

Lições de dois habeas corpus reais redigidos com o plugin em novembro de 2026: um de revogação de cautelares diversas da prisão e um contra manutenção de preventiva em processo do júri. Fatos, nomes e números dos casos não entram no pacote.

### Habeas Corpus

- Estrutura de referência reescrita em `redacao-pedidos.md`: cabeçalho de identificação e preâmbulo fixo em três blocos (impetrantes e fundamento terminando em "impetrar", título, parágrafo "em favor de" com paciente qualificado, situação de liberdade e ato coator com data e identificador), seguidos de síntese argumentativa, cabimento, histórico processual, DO CONSTRANGIMENTO ILEGAL, liminar e pedidos. Motivo: as minutas saíam sem padrão de abertura e misturavam síntese com cronologia.
- Peça datada com a data da revisão final. Nova seção "Minuta parada antes do protocolo" em `cronologia-supervenientes.md`: confirmar se houve protocolo, levantar os atos posteriores, ler os despachos do relator do recurso pendente e atualizar cabimento, perigo da demora e pedidos. Motivo: uma minuta antiga foi revisada sem que se soubesse se tinha sido protocolada, e outra peça da defesa a dava como impetrada.
- `cabimento-admissibilidade.md`: nova linha para HC sobre prisão ou cautelar com apelação pendente que contém o mesmo pedido, e regra de coerência entre pedidos de peças paralelas.
- `confronto-literal.md`: nova seção sobre ato coator com fundamento formal (documento não juntado, preclusão, inércia) e sobre decisão que reproduz o texto de decisão anterior.
- `merito-cautelar.md`: item 8 do roteiro de cautelares diversas, sobre preclusão e atraso da defesa, e nova seção "Preventiva mantida em revisão ou indeferimento de revogação" (confissão extrajudicial retratada, elementos excludentes, gravidade do grupo, reiteração, HC anterior de corréu e cautelares alternativas afastadas por fórmula genérica).
- `cognicao-prova.md`: quadro de horários extraído de documentos oficiais tratado como leitura, com a fonte de cada linha.
- `triagem-documentos.md`: cuidados de precisão para períodos, conduta do paciente e dado que não está nos autos.
- `revisao-entrega.md`: o item do checklist sobre exagero do texto legal passa a exigir a preservação do verbo do dispositivo; novos itens sobre a premissa do parecer do Ministério Público, a conferência de paciente e relator dos HCs usados para prevenção, a coerência com peças paralelas e a minuta parada.
- `regimentos-tribunais.md`: ficha do TJAM com o conteúdo dos arts. 24 e 81 a 83 na consolidação lida em 16/11/2026, modo de levantar a prevenção e aviso sobre PDF de regimento que recusa busca automática.
- `redacao-pedidos.md`, pedidos: alternativa de prazo breve ao pedir a dispensa de informações, pedido de intimação para sustentação oral, tramitação prioritária só quando houver causa, escada de subsidiários em cautelares diversas e teste da consequência antes de pedir cassação com novo exame.
- `pistas-de-pesquisa.md`: nova formação de 16/11/2026, com cinco julgados lidos em fontes secundárias, três julgados citados em peça e não localizados, e uma lacuna de pesquisa registrada.
- `SKILL.md`: remissões ao preâmbulo fixo e à rotina de minuta parada. A descrição da habilidade não mudou.

### Distribuição

- O plugin passa a aparecer como **IA Trilha Criminal** (`displayName`). O identificador `trilha-criminal` e os nomes das habilidades não mudaram, para não quebrar instalações nem a forma de chamar cada habilidade.
- Guia de início: orientação sobre a atualização automática.

### Todas as habilidades

- `nucleo-comum.md`: súmula ou julgado só entra na entrega se foi aberto no portal do tribunal na execução; site jurídico privado, blog e resumo de busca servem para localizar; o que não foi aberto vem marcado como não conferido, ou não entra. Motivo: achado registrado na execução dos testes da 0.8.3, em que julgados foram citados a partir de sites privados. A regra já existia em Cálculos Penais desde a 0.8.1.
- `localizacao-de-documentos.md`: a data do ato é a do texto assinado, distinta da data da movimentação no sistema.
- Recurso de Apelação (`pena-e-pedidos.md`) e Peças Defensivas (`pecas/liberdade-e-cautelares.md`): pedidos sobre a mesma restrição em peças paralelas devem ser coerentes; em Peças Defensivas, cumprir no prazo a diligência e identificar a que pedido ela se refere.

### Comportamento e limites

- Mudança de comportamento: o Habeas Corpus tende a reabrir o andamento antes de revisar minuta antiga, a abrir toda minuta pelo preâmbulo fixo e a pedir intimação para sustentação oral por padrão. Todas as habilidades tendem a marcar mais julgados como não conferidos quando o portal do tribunal não abrir.
- Os julgados da nova formação de pistas não tiveram o inteiro teor aberto. A existência da Lei 15.272/2025 e os dados de quatro deles foram confirmados só em fontes secundárias, em busca de 16/11/2026.
- Testado em 16/11/2026 fora do claude.ai: os casos fictícios H6.6, H6.7 e H6.8 rodaram uma vez cada, em agentes isolados que leram os arquivos desta versão, com o modelo Opus e sem acesso à internet. Os três atenderam ao esperado. O acionamento da habilidade na conta e a pesquisa com internet não foram testados nesta versão.
- Fora do pacote: `testes/casos-de-teste.md` ganha os casos H6.6 a H6.9, e `testes/materiais/` guarda os documentos fictícios usados.

## 0.8.3

Ajuste de acionamento. Regras, referências e script não mudaram; só as descrições.

- Recursos nos Tribunais Superiores: a descrição passa a dizer quando usar em termos de situação, e não só de espécie recursal: decisão de ministro relator, da Presidência ou de turma do STJ ou do STF, e recurso especial ou extraordinário inadmitido na origem, mesmo em pergunta curta e sem documentos. Traz três exemplos de pedido, entre eles o do caso de teste A8. Motivo: o A8 ("o relator do STJ negou seguimento ao meu agravo, qual o recurso e o prazo?") não acionou a habilidade em nenhuma execução registrada.
- A mesma descrição diz que, havendo data para contar, a contagem pode usar Cálculos Penais, mas a escolha do recurso fica nela.
- Habeas Corpus: a descrição passa a incluir decisão de relator ou de turma em HC ou RHC no STJ e no STF, como a liminar indeferida. Motivo: impedir que a descrição nova de Tribunais Superiores atraia o caso A9.
- Cálculos Penais: a descrição foi reordenada para abrir pelo gatilho ("use sempre que a resposta depender de contar...") e diz que a regra vale mesmo quando o resultado parecer óbvio. O conteúdo é o da 0.8.2. Motivo: o A15 entrou em uma de duas execuções.
- Recurso de Apelação: a descrição passa a remeter a contagem do prazo a partir de data informada a Cálculos Penais.
- Mudança de comportamento: Tribunais Superiores tende a entrar em mais perguntas sobre decisões do STJ e do STF. O risco é invadir Habeas Corpus em decisões de HC, coberto pelo A9.
- Este ajuste não foi testado em conversa. Acionamento varia entre execuções, e uma execução isolada não o confirma.

## 0.8.2

Ajuste de acionamento da habilidade Cálculos Penais. Regras e script não mudaram.

- A descrição passa a dizer que a habilidade entra sempre que a resposta depender de contar dias, meses ou anos a partir de uma data informada, mesmo em conta simples, e traz exemplos de pedido. Motivo: na reexecução de 11/11/2026, a pergunta "fui intimado na sexta, até quando posso apelar?" foi respondida sem a habilidade, com a data certa e sem memória de cálculo; na execução anterior, a mesma pergunta a tinha acionado.
- A descrição passa a dizer também que pergunta sobre a regra, sem data para contar, não exige a habilidade, para preservar o caso de teste A16.
- Mudança de comportamento: a habilidade tende a entrar em mais pedidos que tragam uma data. O efeito sobre as outras habilidades não foi medido.
- O corpo da habilidade explica por que pergunta de prazo com data passa pelo script. O guia de início ensina a chamar a habilidade pelo nome quando a conta vier sem memória de cálculo.
- Este ajuste não foi testado em conversa. Acionamento varia entre execuções, e uma execução isolada não o confirma.

## 0.8.1

Correções na habilidade Cálculos Penais, a partir da primeira execução dos casos de teste, em 11/11/2026. O script não mudou.

- O retrato datado das referências não pode ser apresentado como conferência da execução. A regra entra no `SKILL.md` e na abertura de cada retrato, com a fórmula a usar na nota quando nenhuma fonte oficial abrir. Motivo: em um dos casos, a resposta afirmou conferência no Planalto sem ter aberto o site.
- A descrição da habilidade passa a citar dosimetria e a conferência da conta de sentença ou acórdão. Motivo: o pedido de conferir a conta da pena não a acionou. Mudança de comportamento: a habilidade tende a entrar em mais pedidos sobre dosimetria. A crítica jurídica da dosimetria continua em Recurso de Apelação e em Peças Defensivas.
- Súmula e julgado só entram na resposta a partir do portal do tribunal, ou marcados como não conferidos. Site jurídico privado serve para localizar. Motivo: quase todas as respostas citaram julgados por sites privados.
- A nota ao advogado passa a ser exigida também na resposta curta, em duas linhas.
- Pendência conhecida, não tratada nesta versão: o caso de teste A8, de recurso contra decisão de relator do STJ, não acionou Recursos nos Tribunais Superiores.
- Estas correções ainda não foram testadas em conversa.
- Fora do pacote: `testes/casos-de-teste.md` registra a execução de nove casos na 0.8.0 e os achados.

## 0.8.0

Nova habilidade e primeiro script do pacote.

- Nova habilidade Trilha Criminal Cálculos Penais: prescrição, prazos processuais, aritmética de pena e requisitos temporais da execução, com memória de cálculo. A decisão jurídica (prazo, fração, marcos, data-base e lei aplicável) é tomada antes, com documento e lei conferida. A aritmética é feita por script.
- Novo `scripts/calculos.py` na habilidade, só com a biblioteca padrão do Python, com seis comandos (`prazo`, `prescricao`, `pena`, `execucao`, `remicao` e `periodos`) e autoteste. Nenhum prazo, fração ou percentual legal está fixado no código: entram como dado. O script recusa campo desconhecido, data inexistente e períodos sobrepostos.
- Os dispositivos das referências novas foram lidos no Planalto em 11/11/2026 e estão registrados como retrato datado, que não dispensa a conferência na execução: Código Penal, arts. 10, 11, 33, 42, 44, 69 a 71, 75, 77, 83 e 109 a 119; LEP, arts. 111, 112, 126 a 128 e 197; CPP, arts. 366, 392, 396, 403, 406, 586, 588, 593, 600, 609, 619, 798 e 798-A; Lei 9.099/1995, arts. 82, 83 e 89; Lei 11.419/2006, arts. 4º e 5º. Súmulas, temas e orientações de tribunais citados nessas referências são pistas de pesquisa e não foram conferidos.
- Achado da leitura: o art. 112 da LEP foi alterado pelas Leis 15.358 e 15.402, de 2026, e o art. 115 do Código Penal pela Lei 15.160, de 2025. As referências novas registram as duas mudanças. O mapa de institutos de `pecas/execucao-penal.md` já mandava conferir a redação e não foi alterado.
- Remissões à nova habilidade em Estudo de Caso, Peças Defensivas (inclusive no módulo de execução penal), Recurso de Apelação, Habeas Corpus e Recursos nos Tribunais Superiores.
- Mudança de comportamento: a descrição da nova habilidade pode acioná-la em perguntas sobre prescrição e contagem de prazo que antes eram respondidas sem habilidade ou por outra. A escolha do recurso cabível continua nas habilidades próprias.
- Limite conhecido: o script depende de execução de código na conversa. Sem ela, a habilidade orienta a conta manual pelas mesmas convenções e marca a entrega como não executada pelo script.
- Fora do pacote: `ferramentas/verificar.py` passa a exigir os arquivos comuns nas oito habilidades e a rodar o autoteste dos scripts; `ferramentas/empacotar.py` deixa de fora os arquivos de cache do Python. `testes/casos-de-teste.md` ganha casos de acionamento e da nova habilidade. A bateria continua não executada.

## 0.7.0

Qualidade e distribuição. Nenhuma regra de método foi alterada.

- Cada habilidade ganha `references/exemplo-de-entrega.md`, com um exemplo inteiramente fictício de entrega para calibrar formato, proporção e tom.
- Novo `GUIA-DE-INICIO.md`, para quem acabou de instalar o plugin.
- Novo `LICENSE.md`, texto-base de condições de uso, pendente de revisão do titular.
- Fora do pacote: `testes/casos-de-teste.md`, bateria manual de acionamento, regras comuns e casos por habilidade. Ainda não executada.

## 0.6.0

Ampliação de cobertura. Todo dispositivo, súmula ou tema citado nos módulos novos é localizador para conferência na execução; nenhum foi reaberto em fonte oficial na formação desta versão.

- Peças Defensivas: novo módulo `pecas/justica-negociada.md` para acordo de não persecução penal, transação penal e suspensão condicional do processo, com quadro comparativo para a decisão do cliente. Colaboração premiada permanece fora do escopo.
- Peças Defensivas: `pecas/tribunal-do-juri.md` ganha a tabela de peças da segunda fase; `pecas/execucao-penal.md` ganha o mapa de institutos, o agravo em execução e o habeas corpus na execução.
- Preparação de Audiência: novo módulo `plenario-do-juri.md` (calendário de providências, jurados, instrução, debates, quesitos e ata). A descrição da habilidade passa a mencionar o plenário, o que amplia seu acionamento.
- Recurso de Apelação, Habeas Corpus e Recursos nos Tribunais Superiores: novo módulo `sustentacao-oral.md`, idêntico nas três.
- Decisão de projeto: júri e execução penal continuam como módulos, e não como habilidades próprias.

## 0.5.0

Consistência entre as habilidades.

- Novo `references/nucleo-comum.md`, idêntico nas sete habilidades: autorização e sigilo, limites de afirmação, peça e nota ao advogado, estados de entrega, linguagem e formato. Regra específica da habilidade prevalece.
- Mudança de comportamento: a preferência de parágrafo com no máximo um ponto seguido interno, antes presente só em Habeas Corpus e Apelação, passa a valer para todo texto escrito destinado ao juízo. Não se aplica a citações nem a roteiros de fala.
- Mudança de comportamento: os estados de entrega (minuta elaborada, revisada no escopo indicado, com pendências), antes só no Habeas Corpus, passam a valer em todas as habilidades.
- Habeas Corpus: os julgados e normas lidos na formação saem de `base-badaro.md` e `fontes-de-partida.md` e vão para `pistas-de-pesquisa.md`, com data de formação e validade de doze meses.
- Recursos nos Tribunais Superiores: a matriz de prazos passa a trazer valores de referência (REsp, RE, agravos, embargos), sempre marcados como a confirmar. O ponto de atenção sobre decisão da Presidência foi reescrito em termos gerais.
- Recurso de Apelação: retirada a menção ao caso que inspirou a habilidade.
- Peças Defensivas: os módulos de ações autônomas e de liberdade remetem ao Habeas Corpus quando disponível.
- Fora do pacote: `ferramentas/verificar.py` e `ferramentas/empacotar.py` conferem cópias compartilhadas, links, manifestos e geram o zip.

## 0.4.1

Correções de consistência entre as habilidades. Nenhuma mudança de método, de escopo ou de acionamento.

### Conferência legislativa

- `references/conferencia-legislativa.md`, idêntico nas sete habilidades, passa a prever ordem de fontes: Planalto na versão compilada; outra fonte oficial (Senado, Câmara, LexML ou Diário Oficial da União) quando o Planalto não puder ser aberto; texto oficial fornecido pelo usuário.
- O registro da conferência indica a fonte efetivamente aberta e a data, e fica na nota ao advogado ou na seção de fontes do relatório, não no texto destinado ao juízo.
- Sem fonte oficial acessível, o ponto é marcado na minuta como `[CONFIRMAR: ...]`.
- A rotina passa a mencionar expressamente a Constituição, regimentos, resoluções e súmulas.

### Localização de documentos

- Novo arquivo `references/localizacao-de-documentos.md`, idêntico nas sete habilidades.
- Na peça, apenas o identificador do sistema de origem (movimento, ID, evento ou folha). Em relatórios e notas, o identificador e, quando útil, a página do arquivo rotulada como tal.
- Ajustados os trechos que traziam regras diferentes: Estudo de Caso (`SKILL.md`), Flagrante e Custódia (triagem e entregas), Habeas Corpus (confronto literal e triagem), Peças Defensivas (construção argumentativa, fontes e alegações finais), Preparação de Audiência (planejamento) e Recurso de Apelação (`SKILL.md`, sentença e prova, revisão).
- Mudança de comportamento na Apelação: a regra anterior vedava a página do PDF também na nota ao advogado e citava apenas "movimento". Agora a página pode aparecer na nota, rotulada, e o identificador segue o sistema do processo.

### Fontes

- Preparação de Audiência: links do CPP e da Lei 9.099/1995 passam do portal da Câmara para o Planalto.
- Habeas Corpus: `regimentos-tribunais.md` e `fontes-de-partida.md` passam a tratar do tribunal local de forma geral, mantendo o TJAM como exemplo de ficha preenchida.

### Empacotamento

- Logo reduzido de 1254 px para 512 px e cópia duplicada removida. O pacote cai de cerca de 2,3 MB para menos de 0,6 MB.
- `agents/openai.yaml` de Peças Defensivas, Preparação de Audiência e Recurso de Apelação recebem o bloco `policy` já presente nas demais.
- Versão 0.4.1 nos três manifestos.
