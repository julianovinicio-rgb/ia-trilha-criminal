# Guia de início

Este guia é para quem acabou de instalar o plugin IA Trilha Criminal. Leva cinco minutos.

## O que o plugin faz

Ele ensina ao assistente um método de trabalho defensivo criminal. São dez habilidades, cada uma para um tipo de trabalho. Você não precisa decorar os nomes: descreva o que quer e a habilidade certa é acionada. Se preferir, chame pelo nome no seletor de habilidades.

**Não sabe por onde começar?** Chame a Trilha Criminal sem dizer mais nada. Aparece um menu com sete caminhos: estudar um processo, cliente preso agora, peça, audiência, recurso, cálculo, e áudio e vídeo. Responda com o número ou com as suas palavras. Se a pasta do cliente já tiver o arquivo de diretrizes do caso, o assistente sugere o próximo passo daquele caso.

| Você precisa de | Diga algo como |
|---|---|
| Entender um processo e achar as teses | "Estude este processo. Meu cliente é [nome]. Meu objetivo é [objetivo]." |
| Atuar em flagrante e custódia hoje | "Meu cliente foi preso em flagrante. A custódia é às 14h. Faça a triagem e o roteiro." |
| Uma peça | "Redija a resposta à acusação com base nestes documentos." |
| Avaliar um acordo | "O Ministério Público ofereceu acordo de não persecução. Compare os cenários para eu conversar com o cliente." |
| Preparar audiência ou plenário | "Prepare a audiência de instrução, com perguntas por depoente." |
| Apelar | "Examine a sentença e planeje a apelação, sem redigir ainda." |
| Habeas corpus | "Analise o cabimento e planeje o HC deste paciente." |
| Recorrer ao STJ ou ao STF | "Identifique o recurso cabível e o prazo contra esta decisão." |
| Sustentar oralmente | "Prepare o roteiro de sustentação oral desta apelação." |
| Calcular prescrição, prazo, pena ou progressão | "Calcule se este crime prescreveu, com os marcos destes documentos." |
| Transcrever uma gravação | "Transcreva a gravação desta audiência no meu computador, com minutagem." |
| Saber o que aparece em um vídeo | "Veja este vídeo e me diga o que acontece entre 10:20 e 11:00." |

## Três regras para tirar o melhor resultado

**1. Envie os documentos e diga quem é o cliente.** O método parte do que está nos autos. Sem documento, o assistente avisa o que falta em vez de inventar.

**2. Diga se quer plano ou peça.** "Planeje, sem redigir ainda" produz estratégia e para. "Redija" produz a minuta. Pedir estudo não gera peça, e pedir peça não gera protocolo.

**3. Leia a nota ao advogado.** Toda entrega vem em duas partes: o texto para o juízo e uma nota separada para você. A nota diz o que foi lido, o que não foi, quais artigos e julgados foram conferidos e em que data, e o que ainda precisa de confirmação. Marcas como `[CONFIRMAR: data da intimação]` na minuta são pontos que só você pode resolver.

## Antes do primeiro pedido

Confira se a pesquisa na web está ligada na sua conversa. Sem ela, o assistente não consegue conferir lei nem jurisprudência, e toda entrega sai com esses pontos pendentes. A criação de arquivos também precisa estar disponível para receber o Word e o arquivo de fontes.

A pesquisa de jurisprudência do STJ e a do STF costumam recusar ferramentas automáticas. Por isso é normal que parte dos julgados venha como pista a conferir: o arquivo de fontes traz o número e o caminho, e a conferência leva um minuto no portal do tribunal.

## O que esperar

- **Nenhum precedente de memória.** A jurisprudência é pesquisada na hora, no STF, no STJ e no tribunal do seu processo, em fonte oficial. Se a pesquisa não for possível, a entrega diz que o ponto está pendente.
- **Um arquivo de fontes para você conferir.** Junto com a peça ou o estudo vem o arquivo `Fontes - [nome da entrega].md`: cada artigo e cada julgado com o link de onde saiu, o que foi lido e se foi conferido. Clique, confira e só então use. Julgado que a IA não conseguiu abrir no portal oficial aparece como pista, com o caminho para você conferir, e não entra na peça como fundamento.
- **Artigos de lei conferidos.** O texto é lido em fonte oficial na execução, com a data registrada na nota.
- **Citações literais só do original.** Trecho entre aspas ou em itálico foi conferido no documento. Se o original não estava disponível, a nota avisa.
- **Nenhuma conta de cabeça.** Datas, frações e penas são calculadas por um script, e a entrega traz a memória de cálculo para você refazer. A data projetada é uma conta sobre os dados informados, e não um direito reconhecido. Se a sua conversa não executa código, a entrega avisa que a conta foi feita à mão.
- **Minuta em Word.** A minuta completa de uma petição vem também em Word, em Times New Roman e toda em preto, sem timbrado. Se quiser o seu timbrado, envie o modelo do escritório em Word junto com o pedido.
- **Memória do caso na pasta do cliente.** Com a pasta do cliente conectada, o Estudo de Caso cria dois arquivos: `DIRETRIZES-DO-CASO.md`, com o resumo, a estratégia e o que você já decidiu, e `indice.md`, com o que existe nos autos e onde está. As outras habilidades passam a lê-los antes de trabalhar, para não recomeçar do zero. No chat, sem pasta conectada, os dois arquivos vêm para baixar: salve-os na pasta do cliente e anexe-os no próximo pedido sobre o caso. Sugestão do assistente fica como proposta até você aprovar.
- **Transcrição no seu computador, pelo aplicativo.** A gravação é transcrita na sua máquina e não é enviada a nenhum serviço. Por isso ela depende do aplicativo de computador, num modo em que o assistente trabalha com as pastas da máquina; pelo site, em regra, não é possível. Na primeira vez, o assistente pede para baixar o programa de transcrição, cerca de 2 GB ao todo, uma única vez. O tempo depende do computador e pode passar da duração da gravação. O texto vem com a minutagem de cada trecho, não diz quem está falando e pode ter erros: confira na gravação antes de citar.
- **Ver vídeo, pelo aplicativo.** O assistente tira imagens do vídeo no seu computador, olha uma por uma e conta o que aparece, com o minuto. O vídeo não é enviado, mas as imagens são lidas pelo assistente, como um PDF. Na primeira vez, ele pede para baixar um programa pequeno, de cerca de 40 MB. São fotos em sequência: um gesto rápido pode escapar, e ele não diz quem é a pessoa. Assista no original aos minutos indicados antes de usar.
- **Nenhuma peça "pronta para protocolo".** O plugin entrega minuta elaborada, revisada no escopo indicado ou com pendências. A conferência final e a decisão de protocolar são suas.

## O que o plugin não faz

Não acessa tribunais, não protocola, não acompanha processos, não ouve audiências ao vivo (transcreve apenas a gravação que você indicar) e não substitui a sua leitura dos autos nem a sua responsabilidade profissional. O que ele consegue ler, pesquisar e gerar depende das ferramentas disponíveis na sua conversa: leitura de PDF, pesquisa na internet, navegador e criação de arquivos.

## Sigilo

Os documentos que você envia são tratados como fonte do caso. O método proíbe mandar autos ou dados do cliente a serviços externos sem a sua autorização e usa termos abstratos na pesquisa pública. Ainda assim, confira as regras de sigilo da ferramenta que você usa e as normas da OAB antes de enviar documentos de clientes.

## Se algo sair errado

- **A habilidade errada foi acionada:** chame a certa pelo nome.
- **O menu apareceu e você já tinha dito o que queria:** repita o pedido em uma frase. Pedido claro vai direto ao trabalho.
- **A conta veio sem memória de cálculo:** a habilidade de cálculos não entrou. Chame-a pelo nome, `/trilha-criminal-calculos-penais`, e repita o pedido.
- **A transcrição ou o vídeo não começou:** confira se você está no aplicativo de computador e se a gravação está numa pasta que o assistente alcança. Se a instalação do programa falhar, o assistente mostra o erro e para; rede restrita ou antivírus costumam ser a causa.
- **A entrega veio longa demais:** peça o recorte. "Só o capítulo da dosimetria."
- **Um artigo ou julgado parece errado:** abra o arquivo de fontes e clique no link. Se a entrega veio sem ele, peça: "gere o registro de fontes desta entrega". O que não tiver link aberto e data, trate como não conferido.
- **A versão está desatualizada:** confira se a atualização automática do marketplace está ligada, ou peça a atualização na hora (no Claude, "Verificar atualizações" na tela de plugins), e abra uma conversa nova.

Histórico de versões em [CHANGELOG.md](CHANGELOG.md). Condições de uso em [LICENSE.md](LICENSE.md).
