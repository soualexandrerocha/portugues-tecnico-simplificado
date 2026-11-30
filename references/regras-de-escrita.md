# As regras de escrita do PTS

Este arquivo dá as regras de escrita do Português Técnico Simplificado (PTS) e 5 recomendações gerais.
As regras seguem a estrutura do ASD-STE100 (Issue 7) e usam a mesma numeração quando possível.
As regras não são o texto oficial do ASD-STE100. Nós as adaptamos para a gramática do português do Brasil.
As regras com a marca **[PT]** não existem no ASD-STE100. Elas tratam de problemas próprios do português.

## Conteúdo

- Seção 1: Palavras (regras 1.1 a 1.17)
- Seção 2: Sequências de complementos (regras 2.1 a 2.3)
- Seção 3: Verbos (regras 3.1 a 3.10)
- Seção 4: Frases (regras 4.1 a 4.6)
- Seção 5: Texto de procedimento (regras 5.1 a 5.5)
- Seção 6: Texto descritivo (regras 6.1 a 6.6)
- Seção 7: Avisos de segurança (regras 7.1 a 7.3)
- Seção 8: Pontuação e contagem de palavras (regras 8.1 a 8.7)
- Seção 9: Práticas de redação (regras 9.1 a 9.4)
- Seção 10: Estruturas visuais e diagramas (regras 10.1 a 10.3)
- Seção 11: Protocolo para equipes de agentes (regras 11.1 a 11.3)
- Recomendações gerais (RG-1 a RG-5)

Nos exemplos, "Não PTS" mostra um texto incorreto. "PTS" mostra um texto correto.

## Seção 1: Palavras

**Regra 1.1**: Você pode usar somente estas palavras: palavras do vocabulário (`vocabulario.md`), nomes técnicos e verbos técnicos.

**Regra 1.2**: Use cada palavra somente com a classe gramatical que o vocabulário dá.
- Não PTS: "O comprimento é o dobro." ("dobro" como substantivo, mas o vocabulário dá "duas vezes")
- PTS: "O comprimento é duas vezes maior."

**Regra 1.3**: Use cada palavra somente com um sentido. Este sentido é frequentemente mais restrito do que o sentido comum.
- Não PTS: "Verificou-se uma falha no sistema." ("verificar" com o sentido de "ocorrer")
- PTS: "Ocorreu uma falha no sistema."

**Regra 1.4**: Use somente as formas verbais permitidas pela regra 3.2. O vocabulário dá as formas irregulares.

**Regra 1.5**: Você pode usar uma palavra de uma categoria de nomes técnicos. Consulte `substituicoes.md` para as 19 categorias.

**Regra 1.6**: Use uma palavra fora do vocabulário somente quando ela for um nome técnico ou parte de um nome técnico.
- Permitido: "a base do triângulo" (termo da matemática).
- Não PTS: "na base da unidade". PTS: "na parte inferior da unidade".

**Regra 1.7**: Não transforme um nome técnico em verbo.
- Não PTS: "Graxe as superfícies de aço."
- PTS: "Aplique graxa nas superfícies de aço."

**Regra 1.8**: Use os nomes técnicos da nomenclatura oficial do seu projeto ou da sua empresa.

**Regra 1.9**: Quando você selecionar um nome técnico, selecione um nome curto e fácil de entender.

**Regra 1.10**: Não use gíria ou jargão como nome técnico.
- Não PTS: "Faça um sanduíche com as duas arruelas e o espaçador."
- PTS: "Instale o espaçador entre as duas arruelas."

**Regra 1.11**: Use somente um nome técnico para um item. Não mude de nome.
- Não PTS: "Abra o painel. Depois, feche a tampa." (o painel e a tampa são o mesmo item)
- PTS: "Abra o painel. Depois, feche o painel."

**Regra 1.12**: Você pode usar um verbo de uma categoria de verbos técnicos. Use um verbo do vocabulário se ele existir.
- Não PTS: "Se você detectar fios partidos, conserte-os."
- PTS: "Se você encontrar fios partidos, repare os fios."

**Regra 1.13**: Não transforme um verbo técnico em substantivo genérico. Você pode usar o particípio de um verbo técnico como adjetivo ("o furo alargado").

**Regra 1.14**: Use a ortografia oficial do português do Brasil, conforme o Acordo Ortográfico de 1990 e o VOLP. Escreva "ideia", e não "idéia". Escreva "para", e não "pra".

**Regra 1.15** **[PT]**: Prefira o termo em português quando ele existe e é comum na área. Mantenha o termo estrangeiro quando ele é o nome técnico oficial.
- Não PTS: "Delete o arquivo e dê um restart no servidor."
- PTS: "Exclua o arquivo e reinicie o servidor."
- Permitido: "Configure o firewall." ("firewall" é o nome técnico comum)

**Regra 1.16** **[PT]**: Não use palavras de significado vago ou de excesso formal. Consulte `substituicoes.md`.
- Não PTS: "Procede-se à efetivação do aludido procedimento."
- PTS: "Faça este procedimento."

**Regra 1.17** **[PT]** **[Agentes]**: Não use preenchimento vazio, saudações de cortesia, clichês de transição ou emojis em texto técnico.
- Não use aberturas de cortesia como "Certamente!", "Com certeza!" ou "Olá!". Escreva a informação técnica diretamente.
- Não use clichês de transição como "Vale destacar que", "É importante notar que" ou "Cabe ressaltar que". Remova a locução e declare o fato.
- Não use conclusões genéricas como "Espero ter ajudado!" ou "Em suma". Pare o texto logo após a última instrução técnica.
- Não use emojis em procedimentos técnicos ou mensagens entre agentes.
- Não PTS: "Certamente! Vale destacar que o cluster foi criado. Espero ter ajudado!"
- PTS: "O cluster está pronto para uso."

## Seção 2: Sequências de complementos

O inglês coloca substantivos em grupos ("runway light connection"). O português liga substantivos com "de", "do", "da", "dos" e "das". Sequências longas de "de" fazem o texto ficar confuso.

**Regra 2.1**: Não use mais de três complementos com "de" em sequência. Divida a frase ou use um nome mais curto.
- Não PTS: "a calibração da resistência da conexão da luz da pista"
- PTS: "a calibração da resistência na conexão das luzes da pista"
- PTS: "Calibre a resistência. A resistência está na conexão das luzes da pista."

**Regra 2.2**: Quando um nome técnico tiver mais de três palavras principais, escreva o nome completo uma vez. Depois, use um nome mais curto ou uma sigla.
- Palavras principais são os substantivos e os adjetivos. Não conte os artigos e as preposições ("de", "do", "da", "para").
- Exemplo: "Unidade de Controle Eletrônico do Motor" tem quatro palavras principais: "unidade", "controle", "eletrônico" e "motor". O inglês "engine electronic control unit" também tem quatro palavras.
- O português usa preposições onde o inglês coloca substantivos em grupos. Como resultado, o PTS conta somente as palavras principais. Assim, o limite fica igual ao limite do ASD-STE100.
- Escreva "Unidade de Controle Eletrônico do Motor (UCE)" uma vez. Depois, escreva "a UCE".

**Regra 2.3**: Use um artigo ("o", "a", "um", "uma") ou um pronome demonstrativo ("este", "esta") antes de um substantivo.
- Não PTS: "Gire eixo."
- PTS: "Gire o eixo."
- Exceção: não use artigo antes de um nome com identificador. Escreva "disjuntor 36L7".

Use somente "este", "esta", "estes", "estas" e "isto" como demonstrativos. Não use "esse", "essa", "esses", "essas" e "isso". O mesmo vale para as contrações: use "deste" e "neste", e não "desse" e "nesse".
- Use "este" para o documento atual: "Este procedimento tem três passos."
- Use "este" para o que vem depois: "Faça estes passos:"
- Para um item que o texto já mostrou, escreva o nome de novo com um artigo.
- Não PTS: "Remova a tampa. Limpe essa tampa."
- PTS: "Remova a tampa. Limpe a tampa."

## Seção 3: Verbos

**Regra 3.1**: Use somente as formas verbais regulares ou as formas irregulares que o vocabulário dá.

**Regra 3.2**: Use um verbo somente nestas formas:
- infinitivo ("remover")
- imperativo, na forma de "você" ou "vocês" ("remova", "removam")
- presente do indicativo ("remove")
- pretérito perfeito ("removeu")
- futuro do presente simples ("removerá")
- particípio como adjetivo ("o painel removido")
- futuro do subjuntivo, somente depois de "se" ou "quando" ("se você remover")

Não use estas outras formas verbais: gerúndio, pretérito imperfeito, pretérito mais-que-perfeito, futuro do pretérito, tempos compostos e mesóclise.

Depois de "que", use o indicativo, e não o presente do subjuntivo (RG-1).
- Não PTS: "Certifique-se de que a válvula esteja fechada."
- PTS: "Certifique-se de que a válvula está fechada."

**Regra 3.3**: Use o particípio somente como adjetivo, antes ou depois de um substantivo, ou depois de "estar" e "ficar". Isto mostra um estado e não é voz passiva.
- Permitido: "Os fios estão desconectados."
- Permitido: "Instale o painel removido."

**Regra 3.4**: Não use verbos auxiliares para fazer estruturas verbais complexas.
- Não PTS: "O operador tem ajustado a alavanca." PTS: "O operador ajustou a alavanca."
- Não PTS: "O operador havia ajustado a alavanca." PTS: "O operador ajustou a alavanca."
- Não PTS: "O volume pode ser ajustado." PTS: "Você pode ajustar o volume."
- Não PTS: "A temperatura deve ser ajustada." PTS: "Ajuste a temperatura."

**Regra 3.5** **[PT]**: Não use o gerúndio. Use o gerúndio somente em um nome técnico ou em um título.
- Não PTS: "Fazendo este procedimento, você evita danos."
- PTS: "Quando você faz este procedimento, você evita danos."
- Não PTS: "O sistema está processando os dados." PTS: "O sistema processa os dados."
- Não PTS: "Vamos estar enviando o relatório." PTS: "Nós enviaremos o relatório."

**Regra 3.6**: Use a voz ativa em textos de procedimento. Use a voz ativa o máximo possível em textos descritivos.
- Coloque o agente como sujeito: "Um relé de comutação conecta os circuitos."
- Use o imperativo: "Continue o teste."
- Se não houver agente, use "você" (o leitor) ou "nós" (o autor).
- Não PTS: "Os circuitos são conectados por um relé." PTS: "Um relé conecta os circuitos."

**Regra 3.7**: Use um verbo para mostrar uma ação. Não use um verbo genérico com um substantivo.
- Não PTS: "O ohmímetro fornece uma indicação de 450 ohms." PTS: "O ohmímetro mostra 450 ohms."
- Não PTS: "Efetue a remoção da tampa." PTS: "Remova a tampa."
- Não PTS: "Realize a verificação do nível." PTS: "Verifique o nível."

**Regra 3.8** **[PT]**: Não use a voz passiva com "-se" (passiva sintética) nem o "-se" de sujeito indeterminado em procedimentos. Use o imperativo.
- Não PTS: "Instala-se o filtro." PTS: "Instale o filtro."
- Não PTS: "Recomenda-se desligar a energia." PTS: "Desligue a energia."
- Não PTS: "Deve-se verificar a pressão." PTS: "Verifique a pressão."
- Permitido: verbos que são pronominais por natureza, como "certifique-se" e "afaste-se".

**Regra 3.9** **[PT]**: Use somente "poder" e "dever" como verbos auxiliares de modo.
- "Poder" mostra possibilidade ou capacidade: "O conector pode ter tensão."
- "Dever" mostra obrigação: "O operador deve usar luvas."
- Não use "dever" para probabilidade. Não use "talvez".
  - Não PTS: "O fusível deve estar queimado." Não PTS: "Talvez o fusível esteja queimado."
  - PTS: "Examine o fusível. Se o fusível estiver queimado, substitua o fusível."
- Não use "ter que" ou "ter de". Escreva "deve".
- Não use o futuro do pretérito: "deveria", "poderia", "seria", "teria", "gostaria".

**Regra 3.10** **[PT]**: Em procedimentos, use o imperativo na forma de "você" (terceira pessoa). Não use a forma de "tu". Não misture as duas formas.
- Não PTS: "Abre a tampa e remove o filtro." (forma de "tu")
- PTS: "Abra a tampa. Remova o filtro."

## Seção 4: Frases

**Regra 4.1**: Escreva frases curtas e claras. Dê informações específicas. Escreva um assunto em cada frase.
- Não PTS: "Vazamentos não permitidos."
- PTS: "Certifique-se de que não há vazamentos."

**Regra 4.2**: Mantenha todas as palavras necessárias. Não use formas coloquiais.
- Escreva o sujeito em todas as orações com um verbo conjugado. Esta regra também vale depois de "se" e "quando".
  - Não PTS: "Se remover o painel, desconecte o cabo." PTS: "Se você remover o painel, desconecte o cabo."
  - Não PTS: "A bomba envia combustível para o motor. Opera com 28 V." PTS: "A bomba envia combustível para o motor. A bomba opera com 28 V."
  - Não PTS: "Se instalados, remova-os." PTS: "Se os calços estiverem instalados, remova os calços."
- Exceção: o imperativo não tem sujeito. Escreva "Remova o painel."
- Exceção: o infinitivo depois de uma preposição não tem sujeito quando o leitor é o agente. Escreva "Antes de remover o painel, desligue a energia."
- Exceção: "haver" com o sentido de "existir" não tem sujeito. Escreva "Se houver vazamentos, pare o teste."
- Mantenha o verbo, os artigos e a conjunção "que".
- Escreva "para", e não "pra". Escreva "você", e não "cê" ou "vc".

**Regra 4.3**: Use uma lista vertical para textos complexos. Coloque dois-pontos no fim da primeira linha. Em uma lista de ordens com "não", escreva "não" de novo em cada item.

**Regra 4.4**: Use palavras de ligação para conectar frases com assuntos relacionados. Exemplos: "e", "mas", "depois", "então", "assim", "como resultado".

**Regra 4.5** **[PT]**: Use a ordem direta: sujeito, verbo, complemento. Não coloque o sujeito depois do verbo sem necessidade.
- Não PTS: "Ao sistema chegam os dados do sensor."
- PTS: "Os dados do sensor chegam ao sistema."

**Regra 4.6** **[PT]**: Coloque os pronomes oblíquos de forma simples. Não use mesóclise. Se um pronome fizer a frase ficar confusa, escreva o substantivo de novo.
- Não PTS: "Instalá-lo-emos depois."
- PTS: "Nós instalaremos o módulo depois."

## Seção 5: Texto de procedimento

**Regra 5.1**: Escreva frases curtas. Use no máximo 20 palavras em cada frase. Este limite também vale para advertências e cuidados.

Nota sobre os limites de 20 e 25 palavras: nós comparamos 72 frases de exemplo do ASD-STE100 com as suas traduções em PTS. As traduções em PTS tiveram 3% mais palavras que o inglês. Uma tradução automática das mesmas frases teve 2% mais palavras.

Esta diferença é pequena. Assim, o PTS usa os mesmos limites do ASD-STE100. Esta medição contou as contrações e as palavras com hífen como uma palavra (regra 8.7).

**Regra 5.2**: Escreva somente uma instrução em cada frase. Você pode escrever duas ações na mesma frase somente quando elas ocorrem ao mesmo tempo.
- Permitido: "Segure o painel na posição e instale o fixador."

**Regra 5.3**: Escreva cada instrução no imperativo.
- PTS: "Coloque a chave na posição LIGADO."

**Regra 5.4**: Quando uma condição ou uma descrição vem antes de uma ordem, coloque uma vírgula entre as duas.
- PTS: "Quando a luz acender, coloque a chave na posição NORMAL."

**Regra 5.5**: Escreva uma nota somente para dar informação. Uma nota não dá uma instrução nem uma exigência. Se a informação impede dano ou lesão, escreva um cuidado ou uma advertência. Uma nota tem no máximo 25 palavras.

## Seção 6: Texto descritivo

**Regra 6.1**: Dê a informação aos poucos. Escreva um assunto em cada frase.

**Regra 6.2**: Use palavras-chave e palavras de ligação para mostrar a estrutura do texto. Use a mesma palavra-chave na frase seguinte.

**Regra 6.3**: Escreva frases curtas. Use no máximo 25 palavras em cada frase.

**Regra 6.4**: Use parágrafos para agrupar informações relacionadas. Comece cada parágrafo com uma frase de assunto. As outras frases dão mais dados sobre o assunto.

**Regra 6.5**: Escreva somente um assunto em cada parágrafo.

**Regra 6.6**: Escreva no máximo seis frases em cada parágrafo.

## Seção 7: Avisos de segurança

Uma palavra de aviso mostra o nível de risco. Normas diferentes dão sentidos diferentes à mesma palavra. Por exemplo, "CUIDADO" mostra um risco de dano ao equipamento no ASD-STE100. Na ABNT NBR ISO 3864-2, "CUIDADO" mostra um risco de lesão leve.

**Regra 7.1**: Use uma palavra de aviso para mostrar o nível de risco. Obedeça a estas condições:
- Mantenha o nível de risco do texto original. Não mude o nível de risco na tradução.
- Use somente um conjunto de palavras de aviso em cada documento.
- No início do documento, dê o sentido de cada palavra de aviso.
- Use a tabela de correspondência para selecionar o conjunto.

Tabela de correspondência:

| Texto original | Risco | Palavra em PTS |
|---|---|---|
| ASD-STE100: WARNING | lesão ou morte de pessoas | ADVERTÊNCIA |
| ASD-STE100: CAUTION | dano a máquinas, ferramentas ou equipamentos | CUIDADO |
| ANSI Z535 ou ISO 3864-2: DANGER | risco alto de morte ou lesão grave | PERIGO |
| ANSI Z535 ou ISO 3864-2: WARNING | risco médio de morte ou lesão grave | ATENÇÃO |
| ANSI Z535 ou ISO 3864-2: CAUTION | risco baixo de lesão leve ou moderada | CUIDADO |
| ANSI Z535: NOTICE | dano a objetos, sem risco para pessoas | AVISO |

- Não PTS: um documento com "ADVERTÊNCIA" e "ATENÇÃO" para o mesmo nível de risco.
- Não PTS: um "CAUTION" do ASD-STE100 traduzido como "ATENÇÃO".
- PTS: "ADVERTÊNCIA: NÃO TOQUE NO CONECTOR. O CONECTOR PODE TER UMA TENSÃO PERIGOSA."

Se o texto original não tem uma palavra de aviso, faça uma análise de risco. Se existe um risco de lesão ou de morte, use a palavra do nível mais alto aplicável.

**Regra 7.2**: Comece um aviso de segurança com uma ordem ou uma condição clara e simples.
- PTS: "NÃO ENGULA O SOLVENTE."
- PTS: "QUANDO VOCÊ USAR A TINTA EM SPRAY, APONTE O SPRAY PARA LONGE DO SEU ROSTO."

**Regra 7.3**: Informe o risco ou o resultado possível.
- PTS: "OS SOLVENTES SÃO VENENOSOS E PODEM CAUSAR LESÃO OU MORTE."

## Seção 8: Pontuação e contagem de palavras

**Regra 8.1**: Você pode usar todos os sinais de pontuação do português, menos o ponto e vírgula. Escreva duas frases.

**Regra 8.2**: Use hífen conforme a ortografia oficial. Exemplos: "anel de vedação", "porta-fusível", "micro-ondas", "quarenta e sete".

**Regra 8.3**: Você pode usar parênteses para: referências ("consulte a Figura 1"), números de itens ("as mangueiras (2) e (12)"), siglas ("Tela de Cristal Líquido (LCD)") e explicações curtas.

**Regra 8.4**: Em uma lista vertical, os dois-pontos têm o mesmo efeito de um ponto final na contagem de palavras. Cada item da lista conta como uma nova frase.

**Regra 8.5**: Um texto entre parênteses conta como uma palavra na sua frase. O mesmo texto também conta separadamente como uma frase.

**Regra 8.6**: Cada um destes itens conta como uma palavra: número com unidade, sigla, identificador, texto entre aspas e texto de placa ou título.

**Regra 8.7**: Uma palavra composta com hífen conta como uma palavra. As contrações da gramática ("do", "na", "pelo", "ao") contam como uma palavra.

## Seção 9: Práticas de redação

**Regra 9.1**: Quando uma substituição palavra por palavra não for suficiente, use uma construção diferente. Certifique-se de que a nova frase mantém o sentido correto. O objetivo principal é este: o leitor deve entender cada frase imediatamente.
- Não PTS: "O nível do óleo deve ser visível durante o teste."
- PTS: "Certifique-se de que você pode ver o nível do óleo durante o teste."

**Regra 9.2**: Use cada palavra corretamente. Consulte o sentido restrito antes de usar uma palavra.
- "Verificar" significa somente "examinar para saber se está correto". Escreva "ocorreu uma falha", e não "verificou-se uma falha".
- "Eventualmente" significa "às vezes" em português. Não use com o sentido de "no fim". Escreva "no fim" ou "depois".
- "Através de" significa "de um lado para o outro". Escreva "por meio de" ou "com", e não "através do sistema".

**Regra 9.3**: Não use expressões idiomáticas ou locuções vagas. Use o verbo direto.
- Não PTS: "dar uma olhada no cabo". PTS: "examine o cabo".
- Não PTS: "colocar em funcionamento". PTS: "ligar".
- Não PTS: "levar em consideração". PTS: "considerar".

**Regra 9.4**: Use um estilo consistente. Em procedimentos, use as mesmas palavras para o mesmo tipo de passo e o mesmo nome para o mesmo item. Em textos descritivos, você pode mudar a construção para tornar o texto fácil de ler.

## Seção 10: Estruturas visuais e além do texto puro

**Regra 10.1**: Quando um procedimento ou diagnóstico tiver mais de duas condições de decisão, faça um diagrama Mermaid.
- Use `flowchart TD` ou `flowchart LR`.
- Diagramas facilitam o entendimento de fluxos complexos por humanos e agentes.

**Regra 10.2**: Aplique as regras de escrita do PTS dentro dos nós dos diagramas.
- Escreva frases curtas na ordem direta.
- Não use gerúndio nem voz passiva nos nós dos diagramas.

**Regra 10.3**: Em diagnósticos e solução de falhas, use uma tabela estruturada de três colunas:
- Coluna 1: Sintoma ou condição encontrada.
- Coluna 2: Causa provável da falha.
- Coluna 3: Ação corretiva com verbos no imperativo.

## Seção 11: Protocolo para equipes de agentes

**Regra 11.1**: Ao transferir tarefas entre agentes (handoff), use a estrutura de quatro campos:
- **Objetivo**: declare a meta em uma frase direta.
- **Status**: informe o estado atual da tarefa.
- **Contexto ou Dados**: liste valores e identificadores técnicos.
- **Ação Requerida**: declare a ordem direta no imperativo para o próximo agente.

**Regra 11.2**: Ao examinar e corrigir textos, apresente a comparação em modo Diff com justificativa:
- Mostre o texto original.
- Mostre o texto corrigido em PTS.
- Mostre cada regra aplicada e a justificativa da alteração.

**Regra 11.3**: Execute o ciclo de auto-correção do agente (Self-Linting Loop):
1. Escreva o rascunho do texto técnico.
2. Execute a ferramenta de verificação com a linha de comando do projeto.
3. Corrija cada erro apontado no relatório.
4. Examine o texto de novo com a ferramenta.
5. Dê a resposta somente quando a ferramenta mostrar zero erros.

## Recomendações gerais

**RG-1**: Mantenha a conjunção "que" depois de verbos como "certificar-se de" e "mostrar". Escreva "Certifique-se de que a válvula está aberta."

**RG-2**: A preposição "com" pode fazer uma frase ficar confusa. Leia a frase de novo e escreva o sentido de forma explícita.
- Confuso: "Vede a abertura com a ferramenta especificada."
- Claro: "Use a ferramenta especificada para vedar a abertura."

**RG-3**: Se um pronome puder se referir a mais de um substantivo, substitua o pronome pelo substantivo.
- Confuso: "...eles podem ficar danificados." Claro: "...os pinos podem ficar danificados."
- Confuso: "Remova a tampa do painel e limpe-a." Claro: "Remova a tampa do painel. Limpe a tampa."

**RG-4**: Se "isto" puder se referir a mais de uma coisa, escreva o contexto completo de novo. Não use "isso" (regra 2.3).
- Claro: "Se a tampa estiver travada, a sonda pode sofrer dano."

**RG-5** **[PT]**: Use "você" como forma de tratamento em todo o texto. Não misture "você", "o usuário" e "o senhor" no mesmo documento.

**RG-6** **[PT]**: Não use "seu" e "sua" quando o dono do item pode ser o leitor ou outro item. Use "do" ou "da" + o nome do dono.
- Confuso: "Remova o painel e o seu suporte." (o suporte do painel ou o suporte do leitor?)
- Claro: "Remova o painel e o suporte do painel."
- Use "seu" e "sua" somente quando o dono é o leitor e não existe outro dono possível: "Coloque as luvas nas suas mãos."
- Esta recomendação substitui a GR-8 do ASD-STE100. A GR-8 trata da forma possessiva do inglês ("the manufacturer's instructions"). Na tradução, escreva "as instruções do fabricante".

**RG-7**: Não use abreviaturas latinas nem abreviaturas de palavras comuns. Escreva as palavras completas.
- Não use: "e.g.", "i.e.", "etc.", "cf.", "vs.", "viz.", "et al.", "p. ex.", "obs.".
- Não PTS: "Descarte as peças padrão (p. ex., arruelas e parafusos)."
- PTS: "Descarte as peças padrão (por exemplo, arruelas e parafusos)."
- Não PTS: "Os fios podem ter cores diferentes (azul, verde, vermelho etc.)."
- PTS: "Os fios podem ter cores diferentes. Os fios podem ser azuis, verdes, vermelhos ou de outras cores."
- Na tradução, escreva "por exemplo" para "e.g." e "isto é" para "i.e.".
- Se a abreviatura não é necessária, remova a abreviatura: "Os fios podem ter cores diferentes."

**RG-8**: Na tradução, tenha cuidado com os falsos cognatos. Um falso cognato é uma palavra parecida com uma palavra do texto original, mas com um sentido diferente.
- Não PTS: "Empurre a alavanca." (o original é "Pull the lever.")
- PTS: "Puxe a alavanca."
- Não PTS: "Esta substância pode causar injúria." (o original é "injury")
- PTS: "Esta substância pode causar lesão."
- A lista de falsos cognatos frequentes em textos técnicos está em `falsos-cognatos.csv`.

**RG-9** **[PT]**: Use uma linguagem neutra para pessoas. Use estas soluções, na ordem desta lista:
1. Em procedimentos, use o imperativo e "você" (RG-5).
    - Não PTS: "O operador deve usar luvas." PTS: "Use luvas."
2. Em textos descritivos, use um substantivo que não muda com o gênero da pessoa ou um substantivo coletivo: "a pessoa", "a equipe de manutenção", "o pessoal autorizado".
    - Não PTS: "O técnico deve ter um certificado." PTS: "A pessoa que faz a manutenção deve ter um certificado."
3. Não use "ele" ou "ela" para uma pessoa. Escreva o substantivo de novo ou use "você".
4. Não use "homem" com o sentido de "ser humano". Escreva "pessoa".
5. Não use formas duplas, por exemplo "o(a) operador(a)". Não use formas fora do VOLP, por exemplo "todes", "todxs" ou "tod@s" (regra 1.14).
- Na tradução, um texto original em ASD-STE100 já é neutro. Não coloque um gênero que o original não tem. Escreva "The operator must..." como "Você deve..." em um procedimento.
- Esta recomendação adapta a GR-7 do ASD-STE100.
