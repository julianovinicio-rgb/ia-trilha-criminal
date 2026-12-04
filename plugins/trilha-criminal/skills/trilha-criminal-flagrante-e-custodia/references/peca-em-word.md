# Peça em Word

Leia ao entregar a minuta integral de uma petição. As regras de escrita estão no [Núcleo comum](nucleo-comum.md); este arquivo trata do endereçamento, da abertura, dos espaços entre os blocos, do arquivo Word e da conferência final.

## Quando gerar

Minuta integral de petição destinada ao juízo sai em Word, além do que vai no chat. Plano, estrutura, capítulo avulso, revisão de trecho, roteiro de fala e relatório continuam no chat, salvo pedido de arquivo. Se o usuário disser que não quer Word, ou pedir outro formato, atenda o pedido.

O padrão é o neutro da Trilha: A4, margens de 3 cm em cima e à esquerda e 2 cm embaixo e à direita, Times New Roman, corpo em 12 pt justificado com recuo de 1,5 cm na primeira linha e entrelinhas 1,15, citações em 11 pt com recuo de 4 cm, tópicos numerados em negrito, número de página no rodapé e todo o texto em preto. Não há timbrado nem nome de escritório.

Se o usuário enviar o timbrado ou o modelo do escritório em Word, gere com `--base`: o script mantém página, margens, cabeçalho e rodapé desse arquivo e aplica os estilos da Trilha ao texto. Depois confira se o texto não invade a arte do rodapé. Não invente timbrado, logotipo, endereço ou número de inscrição.

## Endereçamento, abertura e espaços

Valem para toda petição, em qualquer área, com ou sem Word.

**Endereçamento.** Sempre à instituição ou ao órgão, nunca à pessoa do julgador. Não use "Excelentíssimo(a) Senhor(a) Doutor(a) Juiz(a) de Direito", nem "Excelentíssimo", "Egrégio" ou "Colenda" no endereçamento. "Vossa Excelência" continua no corpo da peça.

| Situação | Endereçamento |
|---|---|
| Primeiro grau | "AO JUÍZO DA 2ª VARA CRIMINAL DA COMARCA DE [COMARCA]" |
| Peça originária no tribunal (habeas corpus, revisão criminal, mandado de segurança, agravo de instrumento) | "AO TRIBUNAL DE JUSTIÇA DO ESTADO DE [UF]"; "AO SUPERIOR TRIBUNAL DE JUSTIÇA"; "AO SUPREMO TRIBUNAL FEDERAL" |
| Processo que já tem relator (petição intermediária, agravo interno, embargos de declaração, memoriais) | "AO DESEMBARGADOR RELATOR DA APELAÇÃO CRIMINAL Nº [número]"; nos tribunais superiores, "AO MINISTRO RELATOR DO HABEAS CORPUS Nº [número]" |
| Recurso especial, recurso extraordinário e agravo em recurso especial ou extraordinário | "À PRESIDÊNCIA DO TRIBUNAL DE JUSTIÇA DO ESTADO DE [UF]" ou "À VICE-PRESIDÊNCIA", conforme quem faz a admissibilidade no tribunal de origem |
| Apelação | Interposição "AO JUÍZO DA [VARA] DA COMARCA DE [COMARCA]"; razões "AO TRIBUNAL DE JUSTIÇA DO ESTADO DE [UF]" |

Presidência ou Vice-Presidência depende do regimento interno do tribunal de origem. Sem conferência no regimento vigente, não escolha: use `[CONFIRMAR: Presidência ou Vice-Presidência, conforme o regimento interno]` e repita a pendência na nota ao advogado.

Base legal, para responder se o advogado perguntar: CPC, art. 319, I ("o juízo a que é dirigida"), que substituiu o art. 282, I, do CPC de 1973 ("o juiz ou tribunal, a que é dirigida"), aplicado ao processo penal por analogia (CPP, art. 3º); CPC, arts. 1.010 (apelação "dirigida ao juízo de primeiro grau"), 1.016 (agravo de instrumento "dirigido diretamente ao tribunal competente"), 1.021, § 2º ("O agravo será dirigido ao relator"), 1.029 (recursos especial e extraordinário "perante o presidente ou o vice-presidente do tribunal recorrido") e 1.042, § 2º (agravo dirigido "ao presidente ou vice-presidente do tribunal de origem"). O CPP não tem regra de endereçamento. Se for citar algum desses dispositivos na peça, confira o texto conforme a [Conferência legislativa](conferencia-legislativa.md).

**Abertura.** Depois do nome da parte, nesta ordem e com estas vírgulas:

> **[NOME DA PARTE]**, já qualificado nos autos da [ação penal / execução penal / ...] em epígrafe, por intermédio de seu advogado infra-assinado, com escritório profissional descrito no rodapé, local onde recebe intimações, vem, respeitosamente, perante Vossa Excelência, apresentar [requerer / pedir / propor / opor ...]

- "Já qualificado(a)(s)" concorda com a parte.
- Com mais de um advogado assinando: "por intermédio de seus advogados infra-assinados, com escritório profissional descrito no rodapé, local onde recebem intimações".
- Sem timbrado, o rodapé não traz endereço: troque "descrito no rodapé" por "na [endereço]", com o endereço profissional informado pelo usuário. O script avisa quando a peça sai sem `--base` e a abertura remete ao rodapé.
- Habeas corpus mantém o preâmbulo em três blocos (impetrantes terminando em "impetrar", título, "em favor de"), com a mesma remissão ao escritório: "com escritório profissional descrito no rodapé, local onde recebem intimações".

**Espaços entre os blocos.** O script aplica pelos estilos, nunca por parágrafo vazio:

| Onde | Espaço | No script |
|---|---|---|
| Depois do endereçamento, antes dos dados do processo | Uma linha | `TC Endereçamento`, 24 pt depois |
| Depois do último dado do processo, antes da qualificação | Duas linhas | Último bloco `identificacao` antes da `abertura`, 31 pt depois |
| Antes de cada tópico principal, inclusive entre "pelas razões a seguir expostas" e o tópico 1 e antes de "Dos pedidos" | Uma linha | `TC Tópico`, 26 pt antes |

Uma linha equivale a cerca de 14 pt (12 pt × 1,15). Não acrescente parágrafo vazio nem quebra de linha para abrir espaço; a auditoria aponta parágrafo vazio como desvio.

## Como gerar

O script é [scripts/peca_word.py](../scripts/peca_word.py), na pasta desta habilidade. Use o caminho completo da pasta em que este arquivo foi lido. Ele precisa de `python-docx`; se faltar, rode `pip install python-docx`. Se não houver execução de código ou a instalação falhar, entregue a minuta no chat e diga, na nota ao advogado, que o Word não foi gerado.

1. Termine a minuta e faça a revisão de escrita antes de montar o arquivo.
2. Grave a peça em um arquivo JSON com a lista `blocos`, um bloco por parágrafo, na ordem da peça. `python peca_word.py modelo` mostra o esqueleto de uma petição, e `python peca_word.py modelo hc`, o de habeas corpus.
3. Gere: `python peca_word.py gerar --entrada peca.json --saida "Nome da peça.docx"`. Salve onde o ambiente entrega arquivos ao usuário.
4. Leia o relatório que o script imprime ao final e corrija o que ele apontar (ver abaixo).

Tipos de bloco:

| Tipo | Uso |
|---|---|
| `enderecamento` | Endereçamento à instituição ou ao órgão, em negrito e centralizado |
| `identificacao` | Uma linha por dado: processo, classe, paciente, autoridade coatora, origem |
| `abertura` | Qualificação e retomada depois do título, sem recuo, na fórmula de abertura acima |
| `titulo` | Nome da peça; o script põe em maiúsculas |
| `topico`, `subtopico` | Com a numeração escrita pelo autor: `1. Síntese da acusação`, `2.1. O relato não identifica o autor` |
| `corpo` | Parágrafo de argumentação |
| `transcricao` | Trecho literal de decisão, depoimento ou documento, todo em itálico |
| `referencia` | Linha logo abaixo da transcrição, como `(Decisão de dd/mm/aaaa, mov. x)`, sempre pela numeração do sistema, nunca pela página do PDF, conforme [Localização de documentos](localizacao-de-documentos.md) |
| `artigo` | Artigo de lei transcrito; o script põe em negrito só a identificação, como `Art. 312.` |
| `citacao` | Outra citação em bloco, sem itálico |
| `ementa` | `tribunal` com a identificação do julgado e `texto` com a ementa integral |
| `tabela` | `cabecalho` e `linhas`, para quadro que resolva um problema de leitura |
| `pedido` | Um item por bloco, começando pela letra: `a) ...`; o script põe a letra em negrito |
| `fecho`, `assinatura` | Local e data; nome do advogado em negrito e inscrição em outro bloco |
| `nota` | Observação curta dentro da peça, como a indicação de documento juntado |
| `anexos` | Logo depois das assinaturas: `itens` no formato `Doc. NN: descrição` |

Cada bloco leva `texto` ou `trechos`, lista de partes com `texto` e, quando for o caso, `negrito` ou `italico`. O negrito argumentativo vai por `trechos`, só na informação decisiva. Não escreva Markdown dentro do texto: asteriscos e cerquilhas saem literalmente no Word. `quebra_antes: true` abre o bloco em nova página, para quebra lógica. Dado que falta fica entre colchetes, como `[CONFIRMAR: data da intimação]`, e o script o lista ao final.

## Conferência

O relatório do script tem três partes.

- **Forma:** fonte, cor, página, parágrafo vazio, título do Word que recolhe seções, parágrafo inteiro em negrito e endereçamento com "Excelentíssimo", "Egrégio", "Colenda" ou "Senhor". Gerado pelo script, deve vir sem desvio.
- **Escrita:** marcas de texto automático fora das transcrições, citações e ementas, e referência aos autos pela página do PDF. O que está em "Corrigir" sai do texto: reescreva o trecho no JSON e gere de novo. O que está em "Conferir" costuma ser vício, mas pode ser necessário; mantenha só se a frase perder sentido sem a construção.
- **Campos pendentes:** os colchetes que ficaram. Liste-os na nota ao advogado.

A auditoria acha só parte das marcas da lista do núcleo comum. Trios por hábito, fechos de efeito e simetria mecânica dependem da releitura.

Antes de entregar, confira também, na peça gerada ou no texto do chat:

- endereçamento à instituição ou ao órgão certo para a situação, conforme a tabela acima;
- abertura na ordem e com as vírgulas da fórmula, com "qualificado" e "advogado(s)" concordando com a parte e com o número de subscritores, e remissão ao rodapé só quando houver timbrado;
- os três espaços (uma linha depois do endereçamento, duas antes da qualificação, uma antes de cada tópico principal), sem parágrafo vazio;
- toda referência aos autos pela numeração do sistema ("mov. 1.2", "ID 123456789", "fls. 15", "pág. 15"), nunca pela página do PDF.

Para conferir um Word que o usuário enviou ou editou: `python peca_word.py auditar peca.docx`. Para revisar um texto que vai no chat ou que veio do usuário: `python peca_word.py revisar-texto --entrada minuta.md`; linhas iniciadas por `>` ficam de fora, como citação.

O script não renderiza as páginas. Se o ambiente permitir converter o Word em PDF ou imagem, confira quebras de página, título isolado no fim da página e tabela cortada. Se não permitir, diga na nota que a conferência visual não foi feita.
