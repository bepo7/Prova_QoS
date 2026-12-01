# Aulas 27 e 28 — Qualidade do Produto, Processo e Maturidade
slides: 18_Aula27_Qualidade_do_Produto.pdf; 19_Aula28_Qualidade_do_Processo_e_Maturidade.pdf
lista: 15_lista_aula27_28_produto_processo_maturidade.pdf

## Resumo

### Aula 27: Qualidade do produto (ISO/IEC 25010)
**Um modelo de qualidade tem camadas:** **característica** (ex.: Confiabilidade) → **subcaracterística** (ex.: Disponibilidade) → **medida** (ex.: % do tempo no ar). **A norma define as duas primeiras. A medida é escolhida por quem aplica o modelo.**

**As 9 características (versão 2023)**
| Característica | Pergunta | Subcaracterísticas | Exemplo de falha |
|---|---|---|---|
| **Adequação funcional** | faz o que o usuário precisa? | completude, **corretude**, adequação | carrinho soma errado com cupom |
| **Eficiência de desempenho** | responde a tempo, sem desperdício? | comportamento no tempo, utilização de recursos, **capacidade** | a matrícula cai quando todos entram no mesmo minuto |
| **Compatibilidade** | convive e troca dados? | coexistência, **interoperabilidade** | o boleto não é aceito pelo banco |
| **Capacidade de interação** (antes, usabilidade) | o usuário consegue operar? | reconhecimento de adequação, apreensibilidade, operabilidade, **proteção contra erro do usuário**, inclusividade, engajamento | botão excluir colado no salvar |
| **Confiabilidade** | continua funcionando? | **ausência de falhas** (antes, maturidade), **disponibilidade**, tolerância a falhas, recuperabilidade | o pagamento cai e o pedido se perde |
| **Segurança** (security) | impede acesso indevido? | confidencialidade, integridade, autenticidade, responsabilização, não repúdio, **resistência** | trocar o id na URL mostra o pedido de outro |
| **Manutenibilidade** | é fácil modificar? | modularidade, reusabilidade, analisabilidade, modificabilidade, **testabilidade** | regra repetida em 12 classes |
| **Flexibilidade** (antes, portabilidade) | adapta-se a outro ambiente ou escala? | adaptabilidade, **escalabilidade**, instalabilidade, substitutibilidade | só roda numa versão do SO |
| **Safety** (nova) | evita pôr **pessoas e bens em perigo**? | restrição operacional, identificação de risco, **falha segura**, integração segura | bomba de infusão libera a dose errada |

- **Segurança (security) × safety:** a primeira **impede acesso indevido a programas e dados**; a segunda **evita danos a pessoas e bens**.
- **2011 → 2023:** 8 → **9 características** (com Safety); Usabilidade → **Capacidade de interação**; Portabilidade → **Flexibilidade** (+ escalabilidade); Maturidade → **Ausência de falhas**; a **qualidade em uso** saiu para outra norma da família.
- **Qualidade do produto** (propriedade do software em si) × **qualidade em uso** (efeito para quem usa, num contexto).

**Não dá para ter tudo.** Um alto grau em todas é **impossível**: os interessados têm necessidades diferentes e **as características competem entre si**. A qualidade deve ser **necessária e suficiente**.
| Decisão | Ganha | Perde |
|---|---|---|
| dois fatores no login | segurança | capacidade de interação |
| **cache** nas consultas | desempenho | **corretude** (dado desatualizado) |
| otimizar laços à mão | desempenho | manutenibilidade |
| replicar em 3 regiões | confiabilidade | custo e manutenibilidade |

**O que pesa mais** depende do sistema e do que acontece quando a característica falha: banco (segurança, confiabilidade, adequação funcional), jogo (interação, desempenho, flexibilidade), bomba de infusão (**safety**, adequação, confiabilidade).

**Entrega 2, item 3: o alvo não é o retrato.** O **nível exigido** (quanto o sistema *precisa*, que vem do contexto, dos usuários e dos riscos) **precede** a medição (quanto o sistema *tem*). "Cobertura de 62%" não responde ao item.
- **Escala possível:** Não se aplica (não há o que falhar) · Baixa (a falha incomoda) · Média (atrapalha, mas há contorno) · Alta (impede a tarefa principal) · Crítica (causa dano grave). **A norma não define escala**: o grupo escolhe uma e define cada nível.
- **Justificativa boa cita o sistema e a consequência da falha.** "Segurança é fundamental em qualquer sistema" não sustenta nada. *Se toda característica ficou Alta, nenhuma decisão foi tomada.*
- **Do nível ao requisito verificável:** desempenho ("95% das páginas em ≤ 3 s com 100 usuários", verificado por teste de carga); segurança ("bloqueio por 15 min após 5 tentativas", teste de sistema); confiabilidade ("se o pagamento falhar o pedido não se perde", mock que falha); manutenibilidade ("nenhuma classe nova com V(G) > 30", quality gate).

Exemplo da aula, uma loja online como a SauceDemo:

| Característica | Nível | Por quê |
|---|---|---|
| Adequação funcional | Alta | total errado no carrinho vira cobrança errada |
| Desempenho | Média | lentidão perde venda, mas a compra se completa |
| Compatibilidade | Baixa | integra apenas com o meio de pagamento |
| Capacidade de interação | Alta | cliente que não conclui a compra vai embora |
| Confiabilidade | Alta | loja fora do ar não vende |
| Segurança | Crítica | guarda dados pessoais e de pagamento |
| Manutenibilidade | Média | promoções mudam, o fluxo de compra muda pouco |
| Flexibilidade | Baixa | roda em um único ambiente, o navegador |
| Safety | Não se aplica | falha não põe pessoas em perigo |

| Característica | Requisito verificável | Como verificar |
|---|---|---|
| Desempenho | 95% das páginas abrem em até 3 s com 100 usuários | teste de carga |
| Segurança | após 5 tentativas erradas, o login bloqueia por 15 min | teste de sistema |
| Confiabilidade | se o pagamento falhar, o pedido não se perde | mock que falha (Aula 13) |
| Manutenibilidade | nenhuma classe nova com V(G) acima de 30 | quality gate (Aula 24) |


### Aula 28: Qualidade do processo e maturidade
**O processo influencia o produto.** Melhorar o processo melhora o produto **antes de ele existir**. Processo de software é o conjunto de atividades, métodos, práticas e tecnologias para desenvolver e manter software (CMMI). Precisa ser documentado, compreendido e seguido, e pode ser definido, gerenciado, medido e melhorado.

| | Imaturo | Maduro |
|---|---|---|
| Como é | improvisado, depende das pessoas | conhecido por todos e auditado |
| Direção | cobra só o prazo | apoia o processo de forma visível |
| Medidas | quase não há | de produto e de processo |
| Resultado | qualidade imprevisível | custo, prazo e qualidade em geral alcançados |

**Ciclo de melhoria:** definir → executar → medir (GQM) → controlar → melhorar.

**Estável × capaz** (exemplo: chegar ao Fundão em até 40 min):
- **Estável:** o passado permite **prever** o futuro (variação pequena).
- **Capaz:** é **estável e atende ao requisito**.
- Carro (25–90 min): nem estável nem capaz. Ônibus fretado (35–39): estável e capaz. **A pé (120–125): estável, mas não capaz.**

| Chegar ao Fundão em até 40 min | Tempos observados | Estável? | Capaz? |
|---|---|---|---|
| Carro | 25 a 90 min | não | não |
| Ônibus fretado | 35 a 39 min | sim | **sim** |
| A pé | 120 a 125 min | sim | **não** |


**Modelo de maturidade:** define **as características** que os processos devem ter, **um caminho** para implantar o que falta e **um método de avaliação**. *O modelo diz **o que** fazer; o **como** fica com a organização*, e por isso **pode ser usado com métodos ágeis** (Scrum diz como trabalhar e o CMMI diz o que precisa estar presente).

**CMMI** (Capability Maturity Model Integration): SW-CMM 1.0 em 1991, CMMI em 2000, hoje mantido pela **ISACA** (v3.0, 2023). Organização: categoria → área de capacidade → área de prática → prática. Categorias: **Fazendo** (requisitos, V&V, revisão por pares), **Gerenciando** (estimativas, planejamento, riscos), **Disponibilizando** (gerência de configuração, análise de causas) e **Melhorando** (gestão de processos, desempenho e medição).

| Categoria | Objetivo | Exemplos de áreas de prática | Onde vimos na disciplina |
|---|---|---|---|
| Fazendo | produzir e entregar | Requisitos, Verificação e Validação, Revisão por Pares | V&V (Aula 3 e as técnicas de teste), revisão por pares (Aula 4, inspeção) |
| Gerenciando | planejar e gerenciar | Estimativas, Planejamento, Riscos | planejamento (Aula 10, plano de teste) |
| Disponibilizando | apoiar a entrega | Gerenciamento de Configuração, Análise de Causas | gerência de configuração (Aula 24, repositório e pipeline) |
| Melhorando | manter e melhorar | Gestão de Processos, Gestão de Desempenho e Medição | medição (Aula 5, métricas e GQM) |

| Nível | Nome | Característica |
|---|---|---|
| 0 | Incompleto | ad hoc, desconhecido |
| 1 | Inicial | imprevisível e reativo |
| **2** | **Gerenciado** | gerenciado **no nível de projeto** |
| **3** | **Definido** | **padrão da organização**, mais proativo |
| 4 | Gerenciado Quantitativamente | medido e controlado (estatística), previsível |
| 5 | Em Otimização | estável, flexível, foco em melhoria |

- **Maturidade** olha a **organização** (conjunto predefinido de áreas). **Capacidade** olha **uma área de prática** e permite melhorar uma de cada vez.
- **O que o nível diz e o que não diz:** diz que **o processo avaliado atende ao modelo**; **não diz nada sobre um produto específico**. A avaliação é feita por avaliadores credenciados **sobre uma amostra**. *Nível 5 não significa software sem defeito.*

**MPS.BR:** criado em **2003**, coordenado pela **SOFTEX**, com **atenção a micro, pequenas e médias empresas**, mais degraus intermediários e **menor custo de avaliação**. Baseia-se na ISO/IEC/IEEE 12207 (processos) e na ISO/IEC 33000 (avaliação) e é compatível com o CMMI-DEV.
| Nível | Nome | Entra |
|---|---|---|
| **G** | Parcialmente Gerenciado | **Gerência de Projetos, Engenharia de Requisitos** |
| **F** | Gerenciado | **Gerência de Configuração, Medição**, Aquisição, (garantia da qualidade), Gerência de Processos e Organizacional |
| E | Parcialmente Definido | Gerência de RH, evolução de processos |
| **D** | Definido | Projeto e Construção, Integração, **Verificação e Validação** |
| C | Totalmente Definido | Gerência de Decisões |
| B | Gerenciado Quantitativamente | **técnicas estatísticas** para prever o desempenho |
| A | Em Otimização | melhorias escolhidas com análise estatística |

**V&V só é cobrada a partir do nível D.** *Testar não espera o nível D; o modelo é que só passa a cobrar dali.*

| | CMMI | MPS.BR |
|---|---|---|
| Origem | EUA, hoje ISACA | Brasil, SOFTEX |
| Público | organizações em geral | todos os portes, com foco nas menores |
| Escala | 0 a 5 | G a A |
| Custo de avaliação | maior | menor |

**Exercício das três empresas:** A (6 pessoas, cada um do seu jeito) → abaixo de G / CMMI 1, falta gerenciar projetos e requisitos. B (plano, Git com baselines, objetivos de medição, garantia da qualidade, mas sem padrão) → **F / 2**, falta o processo padrão da organização. C (processo padrão adaptado, V&V padronizada, medidas sem estatística) → **C / 3**, faltam técnicas estatísticas.

## Lista

### Q1
Num modelo de qualidade baseado na ISO/IEC 25010, Confiabilidade, Disponibilidade e percentual do tempo no ar ocupam camadas diferentes. Qual é a correspondência certa?

(a) Disponibilidade é característica, e Confiabilidade é uma de suas subcaracterísticas.
(b) Confiabilidade é característica, Disponibilidade é subcaracterística, e o percentual do tempo no ar é uma medida escolhida por quem aplica o modelo.
(c) A norma define as três camadas, inclusive o percentual mínimo de tempo no ar.
(d) Confiabilidade é subcaracterística de Segurança, e Disponibilidade é a medida.
(e) Os três são características definidas pela norma.
>>>
**(b).**

### Q2
O sistema de uma clínica gera o arquivo com o resultado dos exames, mas o sistema do laboratório parceiro rejeita o formato. Em que característica e subcaracterística da ISO/IEC 25010 o problema se encaixa?

(a) Segurança, integridade. (b) Flexibilidade, adaptabilidade. (c) Confiabilidade, tolerância a falhas. (d) Compatibilidade, interoperabilidade. (e) Adequação funcional, completude.
>>>
**(d).** É troca de informação com outro produto, como no exemplo do boleto.

### Q3
A testabilidade apareceu na aula 13, quando as dependências foram isoladas com dublês. Na ISO/IEC 25010, ela é subcaracterística de qual característica?

(a) Manutenibilidade. (b) Capacidade de interação. (c) Flexibilidade. (d) Adequação funcional. (e) Confiabilidade.
>>>
**(a) Manutenibilidade.**

### Q4
Qual é a diferença entre as características Segurança e Safety da ISO/IEC 25010?

(a) Safety trata de cópia de segurança dos dados, e Segurança trata de senhas.
(b) São a mesma característica, com o nome em português e em inglês.
(c) Safety é subcaracterística de Segurança desde a versão de 2011.
(d) Segurança vale para sistemas web, e Safety para aplicativos móveis.
(e) Segurança trata de impedir acesso indevido a programas e dados. Safety trata de evitar que o sistema ponha pessoas e bens em perigo.
>>>
**(e).** E Safety só entrou na versão de **2023**, como característica própria.

### Q5
Uma equipe pôs cache nas consultas ao catálogo para a loja online responder mais rápido. O que acontece com as características de qualidade?

(a) Ganha em todas as características, porque o cache não tem custo.
(b) Ganha safety, porque o servidor fica menos carregado.
(c) Nada muda, porque cache é detalhe de implementação.
(d) Ganha eficiência de desempenho e pode perder corretude, porque o cliente pode ver preço ou estoque desatualizado.
(e) Perde compatibilidade, porque o cache impede a troca de dados com o meio de pagamento.
>>>
**(d).**

### Q6
O tempo de correção de defeitos de uma equipe fica sempre entre 20 e 22 dias, e o contrato exige correção em até 10 dias. Como se classifica esse processo?

(a) Estável e capaz, porque o tempo é previsível. (b) Capaz, porque toda correção termina. (c) Estável, mas não capaz: o tempo é previsível e não atende ao requisito. (d) Nem estável nem capaz, porque passa do prazo. (e) Capaz, mas não estável.
>>>
**(c).** É o caso "a pé" do exemplo do Fundão. A (e) é impossível, porque capaz pressupõe estável.

### Q7
Uma empresa trabalha com Scrum e quer adotar o CMMI. Qual afirmação está correta?

(a) A empresa precisa abandonar o Scrum, porque o CMMI impõe um processo próprio.
(b) O CMMI substitui o Scrum a partir do nível 3.
(c) O CMMI diz o que precisa estar presente nos processos, e o Scrum diz como trabalhar. Os dois podem ser usados juntos.
(d) O CMMI só se aplica a projetos em cascata.
(e) O Scrum já garante o nível 2 do CMMI.
>>>
**(c).**

### Q8
No CMMI, o que marca a passagem do nível 2, Gerenciado, para o nível 3, Definido?

(a) O processo deixa de ser gerenciado projeto a projeto e passa a seguir um padrão da organização.
(b) A organização passa a ser avaliada pela SOFTEX.
(c) A organização passa a usar técnicas estatísticas para prever o desempenho dos processos.
(d) Os projetos passam a ter plano e acompanhamento.
(e) A organização deixa de entregar produtos com defeito.
>>>
**(a).** A (c) marca a passagem para o nível 4 e a (d) já é o nível 2.

### Q9
Em que nível do MPS-SW a Verificação e Validação passa a ser exigida como processo definido?

(a) Nível G, Parcialmente Gerenciado. (b) Nível E, Parcialmente Definido. (c) Nível B, Gerenciado Quantitativamente. (d) Nível F, Gerenciados. (e) Nível D, Definido.
>>>
**(e) Nível D.**

### Q10
Considere o sistema de matrícula de uma universidade, em que os alunos se inscrevem nas disciplinas no início de cada período, quase todos nos primeiros minutos. (a) Defina uma escala de níveis e diga o que cada nível significa. (b) Atribua um nível a Adequação funcional, Eficiência de desempenho, Segurança e Safety, com uma justificativa que cite o sistema. (c) Para a característica de nível mais alto, escreva um requisito verificável e diga como verificá-lo.
>>>
**(a)** Escala: **Não se aplica** (não há o que falhar) · **Baixa** (a falha incomoda) · **Média** (atrapalha, mas há contorno) · **Alta** (a falha impede a tarefa principal) · **Crítica** (a falha causa dano grave).

**(b)**
| Característica | Nível | Justificativa |
|---|---|---|
| Adequação funcional | **Alta** | Matricular o aluno na turma errada, aceitar sem pré-requisito ou ultrapassar as vagas impede a tarefa principal e gera retrabalho na secretaria. |
| Eficiência de desempenho | **Crítica** | Quase todos os alunos entram **nos primeiros minutos**. Se o sistema não aguentar o pico (capacidade), ninguém consegue se inscrever, as vagas ficam injustas (quem conseguiu entrar primeiro leva) e o período atrasa. |
| Segurança | **Alta** | Guarda dados pessoais e histórico. Um aluno não pode matricular ou desmatricular outro trocando o id (integridade, autenticidade). Falhar impede o uso confiável e gera problema legal (LGPD). |
| Safety | **Não se aplica** | Uma falha na matrícula não põe pessoas nem bens em perigo físico. |

**(c)** Requisito para **eficiência de desempenho** (capacidade e tempo de resposta): *"Com 5.000 alunos simultâneos fazendo inscrições durante 10 minutos, 95% das requisições de inscrição devem ser respondidas em até 3 segundos, e nenhuma pode falhar por sobrecarga (erro 5xx)."* **Como verificar:** **teste de carga** (e de stress para achar o ponto de ruptura) com JMeter ou Locust, num ambiente próximo do real, simulando o perfil do início do período, e medindo o percentil 95 e a taxa de erros.

**Requisitos verificáveis para as outras duas de nível Alta** (mesmo formato: condição precisa + como verificar):

| Característica | Requisito | Como verificar |
|---|---|---|
| **Segurança** (integridade e autenticidade) | *"Um aluno autenticado só pode incluir ou cancelar inscrições na própria matrícula. Uma requisição de inscrição ou cancelamento que traga o identificador de outro aluno deve ser recusada com HTTP 403, sem alterar nenhum dado, e a tentativa deve ser registrada no log de auditoria com usuário, data e hora."* | **Teste de segurança** automatizado: logar como o aluno A, enviar a requisição trocando o id para o aluno B e conferir (1) a resposta 403, (2) que as inscrições de B continuam iguais no banco e (3) que o log tem a tentativa. Repetir para incluir e cancelar. |
| **Adequação funcional** (correção) | *"O sistema deve recusar a inscrição numa turma quando o aluno não tiver todos os pré-requisitos aprovados ou quando a turma não tiver vaga, mostrando o motivo da recusa. Quando a inscrição for aceita, o número de vagas da turma deve diminuir em exatamente 1."* | **Teste funcional** com **tabela de decisão** (condições: tem pré-requisito? há vaga?; ações: aceitar/recusar e mensagem), um caso por regra, mais a **análise do valor limite** nas vagas: turma com 1 vaga (aceita e fica com 0) e com 0 vagas (recusa). |

O que torna cada um verificável: diz **quem**, **o que acontece** e **qual resultado observável** se confere (403, banco inalterado, log, vagas − 1). "O sistema deve ser seguro" ou "deve matricular corretamente" não dá para testar.

### Q11
Explique por que um alto grau em todas as características da ISO/IEC 25010 é impossível. Dê um exemplo de decisão de projeto que ganha numa característica e perde em outra, diferente do cache. O que isso diz de um grupo que atribuiu nível Alta às nove características na Entrega 2?
>>>
É impossível porque **as características competem entre si**: o que melhora uma costuma piorar outra, e os recursos (tempo, custo) são finitos. Além disso, cada interessado tem necessidades diferentes, então maximizar tudo nem é desejável. A qualidade deve ser **necessária e suficiente** para aquele produto.

**Exemplo:** exigir **autenticação de dois fatores** no login ganha em **segurança** (autenticidade) e perde em **capacidade de interação** (mais passos, mais atrito, usuário que não tem o celular à mão). Outros: replicar o serviço em três regiões (ganha confiabilidade e disponibilidade, perde custo e manutenibilidade); otimizar laços à mão (ganha desempenho, perde manutenibilidade); criptografar tudo em repouso (ganha confidencialidade, perde desempenho).

**Sobre o grupo:** se as nove ficaram "Alta", **nenhuma decisão foi tomada**. O grupo não analisou o contexto, os usuários e os riscos do sistema, nem priorizou. É impossível satisfazer todas no grau máximo, e uma justificativa que serviria para qualquer sistema não sustenta nada. Provavelmente nem Safety se aplica. Os níveis **precisam variar** e cada um precisa de uma justificativa que **cite o sistema e a consequência da falha**.

### Q12
A Empresa D tem 25 pessoas. Cada projeto tem plano, cronograma acompanhado toda semana e requisitos controlados. Cada projeto coleta as próprias medidas, sem objetivos de medição definidos pela direção. Não há gerência de configuração: o código fica na máquina de cada desenvolvedor e é copiado para o servidor na entrega. (a) Em que nível do MPS.BR e do CMMI você classificaria a empresa, e com que evidência? (b) O que falta para ela subir um degrau no MPS.BR?
>>>
**(a)** **MPS.BR: nível G (Parcialmente Gerenciado).** Evidências: cada projeto tem **plano e cronograma acompanhado semanalmente** (Gerência de Projetos) e **requisitos controlados** (Engenharia de Requisitos), que são exatamente os processos do G. Ela não chega ao F porque falta **gerência de configuração** (o código fica na máquina de cada um, sem repositório, baselines ou auditoria) e falta **medição organizacional** (as medidas são coletadas por projeto, sem objetivos definidos pela direção).
**CMMI: nível 1 (Inicial), a caminho do 2.** Já gerencia projetos e requisitos, mas o nível 2 (Gerenciado) também exige práticas como **gerência de configuração** e medição, que ela não tem. Em comparação com o exercício da aula, ela fica entre a Empresa A (abaixo de G / 1) e a Empresa B (F / 2). Numa avaliação real, a evidência seriam os artefatos (planos, atas, controle de requisitos), e não a descrição.

**(b)** Para chegar ao **nível F**:
- **Gerência de Configuração:** repositório de versões (Git) com **baselines**, controle de mudanças e **auditorias**. O código deixa de ser copiado à mão para o servidor (CI ajuda).
- **Medição:** **objetivos de medição definidos pela organização** (GQM), medidas coletadas e analisadas de forma padronizada.
- **Garantia da qualidade:** alguém verifica se o processo é seguido.
- Também os demais processos do F: aquisição (se aplicável) e gerência de processos/organizacional.

### Q13
Sua organização vai contratar o desenvolvimento de um sistema, e uma das propostas destaca que a fornecedora é nível 5 do CMMI. O que esse nível diz, e o que ele não diz? Que verificações vistas na disciplina continuam por conta de quem contrata?
>>>
**O que diz:** que **o processo da organização**, numa avaliação feita por avaliadores credenciados **sobre uma amostra** de projetos, atende às práticas do modelo até o nível 5 (Em Otimização). Os processos são padronizados, medidos e controlados estatisticamente, e a organização busca melhoria contínua com base em dados. Isso aumenta a **probabilidade** de previsibilidade de custo, prazo e qualidade.

**O que não diz:** **nada sobre um produto específico**, nem sobre o **seu** sistema. Não garante software sem defeito, não garante que a equipe alocada ao seu projeto seja a que foi avaliada nem que o processo será seguido nele. A avaliação pode estar desatualizada ou cobrir só uma unidade da empresa. **O nível avalia o processo, não o produto.**

**O que continua por conta de quem contrata:**
- **Validação:** confirmar que o sistema atende ao **uso pretendido** (requisitos bem definidos e revisados, **teste de aceitação/UAT**, alfa e beta).
- **Inspeção/revisão** dos requisitos e de outros artefatos entregues.
- **Definir os níveis exigidos de qualidade (ISO/IEC 25010)** e **requisitos verificáveis** no contrato (desempenho, segurança, confiabilidade), e verificar se foram atingidos (testes de carga, de segurança, de recuperação).
- **Critérios de aceitação/saída** objetivos: cobertura, escore de mutação, quality gate (SonarQube), nenhum defeito crítico aberto.
- Acompanhar **métricas** (GQM) e a **dívida técnica** do que é entregue (manutenibilidade), já que quem vai manter o sistema depois pode ser a própria organização.
