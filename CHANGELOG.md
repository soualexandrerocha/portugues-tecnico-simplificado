# Changelog

Todas as mudanças relevantes deste projeto estão neste arquivo.
O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e o projeto usa [Versionamento Semântico](https://semver.org/lang/pt-BR/).

## [Não lançado]

### Adicionado

- `references/nomes-tecnicos.csv` e a opção `--nomes-tecnicos`: no modo estrito, os nomes técnicos destas listas não aparecem na lista CONFERIR.
- Dicionário: 36 verbos comuns que o PTS não recomenda, com alternativas e exemplos antes/depois (por exemplo, "efetuar" e "realizar" → FAZER ou o verbo da ação; "utilizar" → USAR; "assegurar" e "garantir" → CERTIFICAR-SE; "possuir" → TER; "acarretar" → CAUSAR). A ferramenta aponta estes verbos (regra 1.1).
- CI: os exemplos (`examples/*.md`) passam pela ferramenta de verificação no modo estrito. Um teste verifica os exemplos do dicionário no modo estrito.
- Vocabulário: COMPOSTO (adj).
- A ferramenta de verificação aponta as palavras não recomendadas do dicionário e dá a alternativa (regra 1.1): aviso no modo pragmático, erro no modo estrito.
- Opção `--estatisticas`: contagem das ocorrências por regra e por palavra não recomendada. Na saída JSON, a chave `estatisticas` dá os mesmos dados.
- Vocabulário: APROVADO (adj), APROVAÇÃO (s), DANIFICADO (adj). AOS entrou nas formas de AO.
- `references/dicionario.csv`: o dicionário do PTS em CSV. Este arquivo é a fonte do vocabulário. As colunas são: palavra, classe, status, sentido_n, sentido, formas_irregulares, regencia, alternativas, exemplo_pts, exemplo_nao_pts, ste e nota. A coluna `ste` dá somente a palavra-chave do ASD-STE100, sem texto da ASD.
- Dicionário: coluna `complementos` com os complementos típicos de cada verbo. O par verbo + complemento é a unidade de avaliação ("aperte o parafuso" sim, "aperte o botão" não).
- Dicionário: os verbos aprovados têm sentido, regência, um exemplo e a palavra correspondente do ASD-STE100. 17 verbos receberam um sentido restrito (por exemplo, APERTAR, LIGAR, MONTAR).
- `scripts/gerar_vocabulario.py`: gera `references/vocabulario.md` a partir de `dicionario.csv`. Com `--check`, a ferramenta falha se os dois arquivos são diferentes. O fluxo de CI executa esta verificação.
- RG-9: linguagem neutra para pessoas. Use "você", substantivos coletivos e substantivos que não mudam com o gênero. Não use formas duplas ("o(a)") nem formas fora do VOLP ("todes", "todxs", "tod@s"). A ferramenta aponta estas formas. Esta recomendação adapta a GR-7 do ASD-STE100.
- RG-8 e `references/falsos-cognatos.csv`: falsos cognatos do inglês para o português em textos técnicos (por exemplo, "push" e "puxar", "injury" e "injúria"). Esta recomendação adapta a GR-5 do ASD-STE100.
- RG-7: não use abreviaturas latinas ("e.g.", "i.e.", "etc.") nem abreviaturas de palavras comuns ("p. ex.", "obs."). A ferramenta aponta estas abreviaturas. Esta recomendação corresponde à GR-6 do ASD-STE100.
- RG-6: não use "seu" e "sua" quando o dono do item pode ser o leitor ou outro item. Use "do" ou "da" + o nome do dono. Esta recomendação adapta a GR-8 do ASD-STE100.
- Tabela de correspondência entre as regras do PTS e as regras do ASD-STE100 Issue 9 (`references/correspondencia-ste100.md`). O PTS mantém a sua própria numeração.
- Verificação da regra 4.2: a ferramenta aponta "se" ou "quando" seguido direto de um verbo ("Se remover o painel"). Os verbos impessoais "haver" e "ser" ("Se houver", "Quando for necessário") são permitidos.
- Verificação da regra 3.2: a ferramenta aponta o subjuntivo depois de "certifique-se de que", "assegure-se de que" e "garanta que" ("esteja", "funcione", "haja"). A tradução automática costuma usar o subjuntivo nesta posição.

### Alterado

- Dicionário: alternativas novas, com base no uso real em um formulário. INDICAR → MOSTRAR ou ESCREVER. PREENCHER → ESCREVER, COMPLETAR ou ENCHER. TIRAR → REMOVER ou FAZER uma foto.
- A lista CONFERIR não repete as palavras que a regra 1.1 já aponta.
- O rótulo "Ação Requerida" do cabeçalho de transferência entre agentes passou a "Ação Necessária".
- `substituicoes.md`: as substituições usam somente palavras do vocabulário novo (por exemplo, "obter" → "receber, encontrar, ler").
- Os arquivos da skill obedecem ao vocabulário novo: 61 ocorrências de palavras não recomendadas foram corrigidas (por exemplo, "verifique" → "examine", "revisar" → "corrigir", "indicar" → "mostrar").
- A verificação da regra 1.1 não aponta "cobre" e "junta", porque em texto técnico estas palavras são quase sempre nomes (falsos alarmes medidos).
- Vocabulário, versão inicial dos verbos: 54 verbos que o ASD-STE100 não aprova saíram do vocabulário e ficam no CSV como não recomendados, com a alternativa do ASD-STE100 (por exemplo, VERIFICAR → CERTIFICAR-SE, EXAMINAR ou MEDIR; INSPECIONAR → EXAMINAR; TESTAR → FAZER UM TESTE). 9 verbos de informática ficam como verbos técnicos (regra 1.12). 12 verbos sem alternativa natural ficam no vocabulário. CHEGAR corresponde agora a GET.
- Vocabulário: um verbo para cada sentido, como no ASD-STE100. 25 verbos sinônimos saíram do vocabulário e são palavras não recomendadas, com alternativas: ACRESCENTAR, AFASTAR, ALTERAR, CONSEGUIR, CONSERVAR, DEIXAR, DESLOCAR, DIZER, ENTREGAR, ESCOLHER, ESPERAR, FUNCIONAR, INICIAR, INTERROMPER, LEVAR, LIBERAR, PÔR, PRENDER, PREENCHER, PREVENIR, REDUZIR, RETIRAR, TERMINAR, TIRAR e TROCAR.
- As verificações de gramática (subjuntivo depois de "que" e sujeito depois de "se" e "quando") usam também os verbos não recomendados.
- A ferramenta de verificação lê o vocabulário de `dicionario.csv`. A opção `--vocabulario` aceita um arquivo CSV ou um arquivo no formato de `vocabulario.md`. As palavras com o status "nao_aprovada" não entram no vocabulário.
- Regra 3.2: depois de "que", use o indicativo ("Certifique-se de que a válvula está fechada"). O presente do subjuntivo saiu da lista de formas permitidas. Isto remove a contradição com a RG-1.
- Vocabulário: as formas ESTEJA e ESTEJAM saíram do verbo ESTAR.
- Regra 7.1: o tradutor mantém o nível de risco do original e usa um só conjunto de palavras de aviso em cada documento. Uma tabela relaciona WARNING/CAUTION do ASD-STE100 e DANGER/WARNING/CAUTION/NOTICE da ANSI Z535 e da ISO 3864-2 às palavras em português. Motivo: "CUIDADO" tem sentidos diferentes no ASD-STE100 (dano ao equipamento) e na ABNT NBR ISO 3864-2 (lesão leve).
- Vocabulário: ADVERTÊNCIA (s) entrou no vocabulário.
- Vocabulário: CUBRA e CUBRAM entraram nas formas de COBRIR. ÀS entrou nas formas de À.
- A ferramenta de verificação gera as formas dos verbos em "-ear" ("bloqueia", "bloqueie").
- Regra 4.2: escreva o sujeito em todas as orações com um verbo conjugado, também depois de "se" e "quando". As exceções são o imperativo, o infinitivo depois de preposição e "haver" com o sentido de "existir".
- Regra 2.2: o limite passou de quatro para três palavras, igual ao ASD-STE100. O PTS conta somente as palavras principais (substantivos e adjetivos), porque o português usa preposições onde o inglês junta substantivos.
- Regra 2.3: somente "este", "esta", "estes", "estas" e "isto" são demonstrativos permitidos. "Esse", "isso", "desse" e "nesse" saíram do vocabulário. Para um item já mostrado, repita o nome com um artigo. A ferramenta aponta as formas de "esse".
- Regras 5.1 e 6.3: uma nota registra a calibração dos limites de 20 e 25 palavras. Em 72 frases de exemplo do ASD-STE100, a tradução em PTS teve 3% mais palavras que o inglês. Os limites não mudam.

## [1.1.0] - 2026-11-10

> **English summary:** support for agent teams (structured hand-off, anti-slop filter, `--formato agente` self-check loop), a pragmatic rigor level for software docs, Mermaid label checks, CI, a corrected MIT license that keeps 0xpili's copyright, and Hermes-specific wording generalized to any agent.

### Adicionado

- Protocolo de transferência entre agentes (handoff) com quatro campos: Objetivo, Status, Contexto e Ação Necessária (Seção 11).
- Filtro anti-slop (Regra 1.17): a ferramenta aponta saudações de cortesia, clichês de transição, conclusões genéricas e emojis.
- Nível de rigor `--rigor pragmatico` (padrão) para documentação de software e agentes. O nível `--rigor estrito` mantém o vocabulário fechado.
- Formato de saída `--formato agente` para o ciclo de auto-correção de agentes.
- Verificação dos textos de nós e arestas de diagramas Mermaid (Regra 10.2).
- Exemplos de comunicação entre agentes em `examples/comunicacao-agentes.md`.
- Suíte de testes unitários em `tests/test_pts_check.py`.
- Validação contínua com GitHub Actions: testes e verificação dos arquivos Markdown da skill.
- Bloco curto em inglês no topo do README.

### Alterado

- As menções ao Hermes agora são genéricas. A skill serve para qualquer agente, e o Hermes Agent é um exemplo.
- O arquivo `examples/comunicacao-agentes-hermes.md` agora tem o nome `examples/comunicacao-agentes.md`.
- A Regra 1.17 agora tem a marca **[Agentes]** no lugar de **[Hermes]**.
- `SKILL.md` executa a ferramenta com `python3` e com o caminho relativo à pasta da skill.
- O README usa `python3` em todos os comandos.

### Corrigido

- `LICENSE` agora tem o texto MIT padrão, com o copyright de 0xpili (autor da skill original) e de Gustavo Costa (gusthx).
- `NOTICE.md` explica a origem de `scripts/pts_check.py` e a relação com a skill original.
- Correções de voz passiva na documentação da própria skill.

## [1.0.0] - 2026-10-03

Primeira versão: `SKILL.md`, regras de escrita, vocabulário recomendado, substituições, exemplos antes e depois e a ferramenta `scripts/pts_check.py`.

[1.1.0]: https://github.com/gusthanks/portugues-tecnico-simplificado/compare/6954f6c...v1.1.0
[1.0.0]: https://github.com/gusthanks/portugues-tecnico-simplificado/commit/6954f6c
