# Aulas 10 e 11 — Processo de Teste
slides: 10_Aulas10_11_Processo_de_Teste.pdf
lista: 08_lista_aula10_11_processo_teste.pdf

## Resumo

O teste se organiza em **técnicas e critérios** (como testar e medir), **fases** (o que testar) e **etapas/processo** (como realizar). Esta aula trata das etapas.

**Processo de teste: Planejamento → Projeto de casos de teste → Execução → Análise dos resultados**

**1. Planejamento.** Definir o que será feito **antes** de começar a testar:
- determinar **escopo, riscos e objetivos**;
- determinar a **abordagem** de teste;
- implementar a **política** de teste;
- determinar os **recursos** necessários;
- determinar os **critérios de saída** (quando o teste acaba).

**Plano de testes:** documento geral do projeto que define escopo e objetivo; características do produto a testar; abordagem; itens a testar; tarefas e artefatos de teste; **cronograma**; **pessoal responsável**; **riscos**.
→ O código-fonte dos testes **não** faz parte do plano.

**2. Projeto de casos de teste.** Os objetivos de teste viram casos de teste, com **seleção e aplicação de critérios**:
- identificar as características a testar;
- projetar os testes;
- **avaliar a testabilidade** dos requisitos e do sistema;
- **projetar a configuração do ambiente** de teste.

Exemplo da aula: caso de teste de sistema do **Google Maps** (US2: obter direções a um restaurante). Tem objetivo, pré-requisitos, versões de software, configuração do ambiente e uma tabela de passos com *entrada/ação*, *resultado esperado*, *resultado real* e *passou/falhou*.

**3. Execução.** Executar o que foi planejado e projetado e **registrar os incidentes** detectados (no bug tracker: Mantis, issues do GitHub). Vereditos por passo: **Passou**, **Falhou** e **Bloqueado** (o passo não pôde ser executado porque uma pré-condição falhou, por exemplo um passo anterior).

**4. Análise dos resultados.** Avaliar se os testes tiveram "sucesso" e obter **métricas** de teste: casos planejados, executados e aprovados, defeitos encontrados, críticos abertos, densidade de erros etc.
Exemplo do slide: 100 planejados, 78 executados, 10 defeitos, 3 críticos abertos. Logo, **22% ainda não foram executados**. "78 executados" **não** significa "78% passaram".

**Documentação: IEEE 829** (padrão de documentação de teste, no material complementar)
| Etapa | Documento IEEE 829 |
|---|---|
| Planejamento | **Plano de teste** |
| Projeto | **Especificação de projeto de teste** (abordagem e características), **especificação de caso de teste** (entradas e saídas esperadas), **especificação de procedimento de teste** (os **passos de execução**, separados dos dados) |
| Execução | **Relatório de transmissão de item de teste** (o que foi entregue para teste), **log de teste** (registro cronológico da execução), **relatório de incidente de teste** (cada evento que exige investigação, ou seja, a issue no bug tracker) |
| Análise | **Relatório de resumo de teste** (resultado consolidado e avaliação) |

**Relatório de incidente bom:** identificador, título, ambiente (versão, navegador, SO), **pré-condições**, **passos para reproduzir**, **resultado esperado**, **resultado obtido**, severidade e prioridade, evidência (print/log), data e autor.

**Automação** (retomada): diminui custos e erros, facilita regressão, gera dados e apoia oráculos. **TestLink** é uma ferramenta de gestão de requisitos, planos, casos e execuções.

**Lição do exercício do Google Maps** (caso de 20 anos atrás): os casos de teste **envelhecem** (precisam de manutenção junto com o sistema), o **ambiente** precisa estar sob controle (o servidor citado não existe mais) e testes manuais detalhados ficam obsoletos rápido. A automação versionada junto com o código ajuda.

## Lista

### Q1
Qual é a ordem das etapas do processo de teste visto em aula?

(a) Planejamento, execução, projeto de casos de teste e análise dos resultados.
(b) Análise dos resultados, planejamento, execução e projeto de casos de teste.
(c) Projeto de casos de teste, planejamento, análise dos resultados e execução.
(d) Execução, planejamento, projeto de casos de teste e análise dos resultados.
(e) Planejamento, projeto de casos de teste, execução e análise dos resultados.
>>>
**(e).**

### Q2
Qual das atividades abaixo faz parte do planejamento dos testes?

(a) Elaborar o relatório de resumo dos testes. (b) Registrar os incidentes detectados. (c) Corrigir os defeitos encontrados. (d) Determinar os critérios de saída. (e) Executar os casos de teste projetados.
>>>
**(d).** A (a) é análise, a (b) e a (e) são execução, e a (c) é depuração, que nem é teste.

### Q3
Qual item NÃO faz parte de um plano de testes, como definido na aula?

(a) Cronograma para o teste. (b) Escopo e objetivo. (c) Riscos associados aos testes. (d) Pessoal responsável pelas diferentes atividades de teste. (e) O código-fonte dos testes automatizados.
>>>
**(e).**

### Q4
No IEEE 829, qual documento descreve os passos de execução do teste, separados dos dados de entrada?

(a) Especificação de caso de teste. (b) Log de teste. (c) Especificação de procedimento de teste. (d) Plano de teste. (e) Relatório de resumo de teste.
>>>
**(c) Especificação de procedimento de teste.** A especificação de **caso** traz entradas e saídas esperadas, e a de **procedimento** traz a sequência de passos.

### Q5
Uma issue aberta no bug tracker do projeto, descrevendo um defeito encontrado na execução, corresponde a qual documento do IEEE 829?

(a) Relatório de resumo de teste. (b) Relatório de incidente de teste. (c) Relatório de transmissão de item de teste. (d) Plano de teste. (e) Especificação de projeto de teste.
>>>
**(b).**

### Q6
No exercício do Google Maps, o passo 5 não pôde ser executado porque o passo 4 falhou e a tela necessária não abriu. Que veredito o passo 5 deve receber?

(a) Passou com ressalva. (b) Bloqueado. (c) Falhou. (d) Passou. (e) Removido do caso de teste.
>>>
**(b) Bloqueado.** O passo não foi executado, então não dá para dizer que falhou. A falha está registrada no passo 4.

### Q7
Qual atividade faz parte do projeto de casos de teste?

(a) Corrigir o código que falhou nos testes.
(b) Registrar os incidentes no bug tracker.
(c) Avaliar a testabilidade dos requisitos e do sistema e projetar a configuração do ambiente de teste.
(d) Calcular as métricas do relatório de resumo.
(e) Determinar o orçamento do projeto de software.
>>>
**(c).**

### Q8
Um relatório de análise traz os números abaixo.

| Indicador | Valor |
|---|---|
| Casos de teste planejados | 100 |
| Casos de teste executados | 78 |
| Defeitos encontrados | 10 |
| Defeitos críticos ainda abertos | 3 |

Qual afirmação os números sustentam?

(a) 22% dos casos planejados ainda não foram executados.
(b) O sistema tem 10 defeitos críticos.
(c) O teste terminou e o sistema pode ser entregue.
(d) 78% dos casos de teste passaram.
(e) Todos os defeitos encontrados já foram corrigidos.
>>>
**(a).** (100 − 78) / 100 = 22%. Executado não é o mesmo que aprovado. São 10 defeitos no total, dos quais 3 críticos ainda abertos.

### Q9
Para que serve escrever um plano de testes, se a equipe é pequena e todos conhecem o sistema? Dê três razões.
>>>
1. **Explicitar escopo, prioridades e riscos.** "Todos conhecem o sistema" não significa que todos concordam sobre **o que** testar e com que profundidade. O plano força a decidir antes e foca o esforço onde o risco é maior.
2. **Definir critérios de saída e responsabilidades.** O plano diz quando o teste acaba (por exemplo, cobertura ≥ 80% e nenhum defeito crítico aberto) e quem faz o quê, o que evita lacunas ("achei que você tinha testado") e a discussão interminável sobre "está pronto?".
3. **Registro e continuidade.** Pessoas saem e entram, a memória falha e o projeto cresce. O plano é a referência para novos membros, para o cliente ou professor e para auditar o que foi feito. Também permite estimar cronograma e recursos e acompanhar o progresso contra o planejado.

### Q10
Testando a loja SauceDemo, você adicionou dois produtos ao carrinho, removeu um, e o contador do carrinho continuou mostrando 2. Escreva o relatório de incidente desse defeito, com os campos necessários para que outra pessoa o reproduza.
>>>
- **ID:** INC-001
- **Título:** Contador do carrinho não diminui ao remover um produto
- **Data / autor:** 29/11/2026 — (seu nome)
- **Ambiente:** saucedemo.com, Chrome 1xx, Windows 11 / macOS (versão do build, se houver)
- **Pré-condições:** usuário logado como `standard_user`, carrinho vazio
- **Passos para reproduzir:**
  1. Na página de produtos, clicar em "Add to cart" em "Sauce Labs Backpack".
  2. Clicar em "Add to cart" em "Sauce Labs Bike Light".
  3. Verificar que o ícone do carrinho mostra **2**.
  4. Clicar em "Remove" em "Sauce Labs Bike Light" (na lista ou no carrinho).
- **Resultado esperado:** o contador do carrinho passa a mostrar **1** e o carrinho lista apenas a Backpack.
- **Resultado obtido:** o contador continua mostrando **2** (informar se o item some ou não da lista do carrinho).
- **Frequência:** reproduzido 3/3 vezes.
- **Severidade / prioridade:** média / alta (informação errada ao usuário no fluxo de compra).
- **Evidência:** print da tela após o passo 4 / gravação.

### Q11
No exercício da aula 11, a turma executou um caso de teste do Google Maps escrito para uma versão de vinte anos atrás. Vários passos não correspondiam a nada na tela, e o servidor de teste citado no caso não existe mais. O que esse exercício ensina sobre manutenção de casos de teste, controle do ambiente e automação?
>>>
- **Manutenção:** casos de teste são **artefatos vivos**. Quando o sistema evolui (interface, fluxos, requisitos), eles precisam ser atualizados junto, senão viram documentação morta que gera vereditos "bloqueados" e falsos alarmes. É preciso versionar os casos e rastreá-los até os requisitos.
- **Controle do ambiente:** um caso só é reproduzível se o **ambiente** estiver especificado **e disponível** (versão do software, servidor, dados, navegador). Se o ambiente some ou muda, o resultado deixa de ser comparável. O ambiente faz parte do projeto de teste e precisa ser gerenciado (ambientes reprodutíveis, como containers e dados de teste versionados).
- **Automação:** testes automatizados, versionados **junto com o código** e executados a cada build (CI), denunciam na hora quando ficam desatualizados, o que força a manutenção contínua. Testes manuais detalhados envelhecem em silêncio. A automação também precisa de manutenção, mas ela fica visível e barata de repetir.

### Q12
Relacione os documentos do IEEE 829 às etapas do processo de teste visto em aula.
>>>
| Etapa | Documentos |
|---|---|
| **Planejamento** | Plano de teste |
| **Projeto de casos de teste** | Especificação de projeto de teste; Especificação de caso de teste; Especificação de procedimento de teste |
| **Execução** | Relatório de transmissão de item de teste; Log de teste; Relatório de incidente de teste |
| **Análise dos resultados** | Relatório de resumo de teste |

### Q13
O que são critérios de saída de um plano de testes? Dê dois exemplos para o sistema do trabalho do seu grupo.
>>>
Critérios de saída são as **condições objetivas que definem quando a atividade de teste pode ser encerrada** (e o produto pode seguir para a próxima fase ou ser entregue). São definidos no **planejamento**, para que a decisão de parar não seja arbitrária nem ditada só pelo prazo.

Exemplos alinhados ao trabalho:
- **Cobertura de arestas (todas-arestas, JaCoCo) ≥ 80%** e **escore de mutação (PIT) ≥ 80%** nas classes escolhidas.
- **100% dos casos de teste planejados executados**, com **nenhum defeito crítico ou alto em aberto**. Os de severidade baixa ficam registrados como issues.
- (outro) O quality gate do SonarQube passa nas classes alteradas.
