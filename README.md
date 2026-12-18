# IA Trilha Criminal

Repositório de distribuição da **IA Trilha Criminal**, de Juliano Negreiros, para os alunos da Trilha Criminal.

A IA reúne dez habilidades de atuação defensiva criminal: Estudo de Caso, Flagrante e Custódia, Peças Defensivas, Preparação de Audiência, Recurso de Apelação, Habeas Corpus, Recursos nos Tribunais Superiores, Cálculos Penais, Transcrição e Vídeo.

A Transcrição passa para texto a gravação de uma audiência no seu próprio computador, sem enviar o arquivo a nenhum serviço. Por isso ela funciona no aplicativo de computador, e não na conversa pelo site.

O Vídeo tira imagens de uma gravação no seu computador e descreve o que aparece, com o minuto de cada cena. O vídeo não é enviado; as imagens são lidas pelo Claude, como um PDF. Também depende do aplicativo de computador.

Você não precisa de conta no GitHub nem precisa baixar nada deste site. A instalação é feita dentro do Claude, uma única vez, e as atualizações chegam sozinhas.

## Instalação no Claude (site e aplicativo)

1. Abra o Claude e entre na sua conta.
2. Vá em **Personalização** e depois em **Plugins**.
3. Clique em **Adicionar**, depois em **Adicionar marketplace** e em **Adicionar de um repositório**.
4. No campo do endereço, cole `julianovinicio-rgb/ia-trilha-criminal` e confirme.
5. Instale a **IA Trilha Criminal**, que aparece na lista.
6. **Ligue a atualização automática:** no menu do marketplace, ative **Sincronizar automaticamente**. É isso que faz as versões novas chegarem sem você fazer nada.
7. Abra uma conversa nova. As habilidades já estão disponíveis.

## Instalação no Claude Code

Numa sessão do Claude Code, digite um comando por vez:

```
/plugin marketplace add julianovinicio-rgb/ia-trilha-criminal
```

```
/plugin install trilha-criminal@ia-trilha-criminal
```

Depois, **ligue a atualização automática**: digite `/plugin`, abra a aba **Marketplaces**, escolha `ia-trilha-criminal` e ative a atualização automática. Ela vem desligada de fábrica para marketplaces que não são da Anthropic.

## Atualizações

Com a atualização automática ligada, você não precisa fazer nada: cada versão publicada aqui chega à sua instalação sozinha. Ela passa a valer na próxima conversa nova (no Claude) ou na próxima vez que abrir o Claude Code.

Se quiser a versão nova na hora, use **Verificar atualizações** no menu do marketplace (no Claude) ou `/plugin marketplace update ia-trilha-criminal` (no Claude Code). O número da versão em uso aparece na página do plugin.

## Primeiros passos

Leia o [Guia de início](plugins/trilha-criminal/GUIA-DE-INICIO.md). Ele leva cinco minutos. Detalhes e histórico de versões estão em [plugins/trilha-criminal/README.md](plugins/trilha-criminal/README.md).

## Conteúdo

O pacote contém instruções, referências metodológicas e os scripts de cálculo, de Word, de transcrição e de imagens de vídeo. Não inclui autos, peças reais, dados de clientes, credenciais ou catálogo de precedentes. Toda jurisprudência e legislação é pesquisada na própria execução, e cada entrega vem com um arquivo de fontes, com o link de cada artigo e de cada julgado, para o advogado conferir antes de usar. Para isso, a pesquisa na web precisa estar ligada na conversa.

Autoria: Juliano Negreiros. Uso e distribuição sujeitos à autorização do titular. Condições em [LICENSE.md](plugins/trilha-criminal/LICENSE.md).
