# Aulas 6 e 7 — Princípios de Teste
slides: 06_Aulas06_07_Principios_de_Teste.pdf
lista: 05_lista_aula06_07_principios_teste.pdf

## Resumo

**O que é testar.** Desenvolvedor e testador têm objetivos diferentes: um pensa "como faço isso funcionar?" e o outro "como faço isso quebrar?". O ciclo do teste é: **dado de entrada → programa P → saída → alguém decide se a saída está correta** (o oráculo).
- **Myers:** um bom caso de teste tem **alta probabilidade de revelar um erro ainda não descoberto**. Um teste bem-sucedido é o que **encontra** erro.
- **Dijkstra:** *teste só mostra a presença de falhas, nunca a sua ausência.*

**Teste × depuração.** Depois que o teste **revela a falha**, a **depuração busca e corrige o defeito**. A depuração é uma **consequência não previsível** do teste. **Depuração não é teste!**

**Conceitos básicos** (vocabulário cobrado):
- **Domínio de entrada:** todos os valores possíveis de entrada.
- **Dados de teste:** **subconjunto do domínio de entrada**.
- **Resultados esperados:** subconjunto correspondente do **domínio de saída**.
- **Caso de teste:** o par **⟨dado de entrada, resultado esperado⟩**.
- **Conjunto de teste:** conjunto de todos os casos de teste.
- **Oráculo de teste:** **mecanismo que decide sobre a correção de uma execução** (pessoa, especificação, asserção, outro programa).

**Desafios e limitações**
- **Teste exaustivo é inviável.** Um `int` de 16 bits tem 65.536 valores e um de 32 bits tem 4.294.967.296 (2³²). Dois parâmetros de 32 bits dão 2⁶⁴ ≈ 1,8 × 10¹⁹ combinações.
- **Exemplo clássico:** `j = j - 1; // deveria ser j+1` e depois `j = j / 30000`. As entradas 1, 42, 32000 e −32000 dão a saída esperada e **não revelam o erro** (por causa da divisão inteira). Só entradas perto de múltiplos de 30000, como **29999** (esperado 1, obtido 0), revelam.
- Todos os testes passaram: o **software é de alta qualidade** ou o **teste é de baixa qualidade**? Não dá para saber sem um critério.
- A pergunta central: **como escolher os dados de teste que maximizam a chance de revelar um erro?** É aí que entram técnicas e critérios.

**Organização do teste:** técnicas e critérios (*como testar e medir o progresso?*), fases (*o que testar?*) e etapas (*como realizar?*).

**Técnicas de teste:** sistematizam o teste, ajudam a **decidir quando parar** e **oferecem uma medida**. A técnica é definida pela **fonte de informação** usada:
- **Funcional (caixa-preta):** só a **especificação**, sem olhar a implementação.
- **Estrutural (caixa-branca):** a **estrutura interna** (o código).
- **Baseada em defeitos:** **histórico de defeitos frequentes** (ex.: mutação).
- **Baseada em modelos:** **modelos comportamentais** explícitos (máquinas de estado etc.).

**Critério de teste:** **predicado que precisa ser satisfeito pelo conjunto de casos de teste** (ex.: "executar todas as condicionais"). Apoia a **análise de cobertura** e **define requisitos de teste**.

**Diagrama da aula:** a **técnica** *usa* uma **fonte de informação** e *possui* **critérios** → os critérios *derivam* **requisitos de teste** → os requisitos são *usados para gerar* **casos de teste** → os casos são *usados para satisfazer* os requisitos.
Exemplo estrutural: fonte = código; critério = todas-arestas; requisitos = cada aresta do grafo; casos = entradas que percorrem cada aresta.

**Modelo V:** cada fase de desenvolvimento **planeja** uma fase de teste.

<figure class="fig"><svg viewBox="0 0 640 250" width="640" role="img" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ah5" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs><line class="e" x1="180" y1="27.0" x2="457" y2="27.0" marker-end="url(#ah5)"/><text class="lb" x="318.5" y="21.0" text-anchor="middle">planejar</text><line class="e" x1="210" y1="77.0" x2="427" y2="77.0" marker-end="url(#ah5)"/><text class="lb" x="318.5" y="71.0" text-anchor="middle">planejar</text><line class="e" x1="240" y1="127.0" x2="397" y2="127.0" marker-end="url(#ah5)"/><text class="lb" x="318.5" y="121.0" text-anchor="middle">planejar</text><line class="e" x1="270" y1="177.0" x2="367" y2="177.0" marker-end="url(#ah5)"/><text class="lb" x="318.5" y="171.0" text-anchor="middle">planejar</text><rect class="n dev" x="20" y="10" width="160" height="34" rx="8"/><text class="t b" x="100.0" y="31.5" text-anchor="middle">Análise de requisitos</text><rect class="n tst" x="460" y="10" width="160" height="34" rx="8"/><text class="t b" x="540.0" y="31.5" text-anchor="middle">Teste de aceitação</text><rect class="n dev" x="50" y="60" width="160" height="34" rx="8"/><text class="t b" x="130.0" y="81.5" text-anchor="middle">Projeto arquitetural</text><rect class="n tst" x="430" y="60" width="160" height="34" rx="8"/><text class="t b" x="510.0" y="81.5" text-anchor="middle">Teste de sistema</text><rect class="n dev" x="80" y="110" width="160" height="34" rx="8"/><text class="t b" x="160.0" y="131.5" text-anchor="middle">Projeto detalhado</text><rect class="n tst" x="400" y="110" width="160" height="34" rx="8"/><text class="t b" x="480.0" y="131.5" text-anchor="middle">Teste de integração</text><rect class="n dev" x="110" y="160" width="160" height="34" rx="8"/><text class="t b" x="190.0" y="181.5" text-anchor="middle">Implementação</text><rect class="n tst" x="370" y="160" width="160" height="34" rx="8"/><text class="t b" x="450.0" y="181.5" text-anchor="middle">Teste de unidade</text><path class="e vline" d="M30,0 L320,240 L610,0"/></svg><figcaption>Modelo V: cada fase de desenvolvimento (esquerda) <b>planeja</b> a fase de teste do mesmo nível (direita). Quando o sistema evolui, entra o <b>teste de regressão</b>.</figcaption></figure>

| Desenvolvimento (lado esquerdo) | Teste planejado (lado direito) |
|---|---|
| Análise de requisitos | **Teste de aceitação** |
| Projeto arquitetural | **Teste de sistema** |
| Projeto detalhado | **Teste de integração** |
| Implementação | **Teste de unidade** |

## Lista

### Q1
A frase de Dijkstra "teste somente sinaliza a ocorrência de falhas, nunca a sua ausência" quer dizer que:

(a) um conjunto de testes que passa prova que o programa está correto.
(b) o teste só deve ser executado depois da depuração.
(c) o teste pode mostrar que há falhas, mas testes que passam não provam que o programa não tem defeitos.
(d) falha e defeito são a mesma coisa.
(e) testes automatizados não são capazes de encontrar falhas.
>>>
**(c).**

### Q2
Qual afirmação sobre teste e depuração está de acordo com a aula?

(a) Depois que o teste revela a falha, a depuração busca e corrige o defeito, e é uma consequência não previsível do teste.
(b) Depuração é um tipo de teste, executado ao final do ciclo.
(c) Teste e depuração têm o mesmo objetivo e são feitos pela mesma ferramenta.
(d) A depuração dispensa o teste quando o programador conhece bem o código.
(e) O teste busca e corrige defeitos, e a depuração revela falhas.
>>>
**(a).** A (e) inverte os papéis.

### Q3
Na terminologia da aula, um caso de teste é:

(a) um dado de entrada escolhido do domínio de entrada.
(b) o mecanismo que decide se uma execução está correta.
(c) o par formado pelo dado de entrada e pelo resultado esperado.
(d) um subconjunto do domínio de saída.
(e) o conjunto de todos os testes de um programa.
>>>
**(c).** A (a) é *dado de teste*, a (b) é *oráculo*, a (d) são os *resultados esperados* e a (e) é o *conjunto de teste*.

### Q4
O oráculo de teste é:

(a) o documento que descreve o plano de teste.
(b) o mecanismo que decide sobre a correção de uma execução.
(c) a ferramenta que gera os dados de teste automaticamente.
(d) a pessoa que escreve o código sob teste.
(e) o critério que define quando parar de testar.
>>>
**(b).**

### Q5
```java
public int metodo(int j) {
    j = j - 1;      // deveria ser j = j + 1
    j = j / 30000;
    return j;
}
```
Lembrando que a divisão entre inteiros em Java descarta a parte fracionária, qual entrada revela o defeito?

(a) j = 1 (b) j = 42 (c) j = 29999 (d) j = -32000 (e) j = 32000
>>>
**(c) j = 29999.** Obtido: 29998 / 30000 = **0**. Esperado: 30000 / 30000 = **1**.
As outras não revelam: 1 → 0/0 (0 e 0); 42 → 0 e 0; 32000 → 31999/30000 = 1 e 32001/30000 = 1; −32000 → −32001/30000 = −1 e −31999/30000 = −1 (a divisão trunca em direção a zero).

### Q6
Uma equipe escolhe os casos de teste a partir de uma lista dos defeitos que os desenvolvedores da empresa cometeram com mais frequência em projetos anteriores. Que técnica de teste é essa?

(a) Estrutural. (b) Baseada em modelos. (c) Teste de aceitação. (d) Funcional. (e) Baseada em defeito.
>>>
**(e) Baseada em defeito.** Usa informação histórica sobre defeitos frequentes.

### Q7
Na aula, um critério de teste é:

(a) a ferramenta usada para executar os casos de teste.
(b) o resultado esperado de um caso de teste.
(c) um predicado que precisa ser satisfeito pelo conjunto de casos de teste, e do qual derivam requisitos de teste.
(d) a fase do desenvolvimento em que o teste é executado.
(e) o documento que registra os incidentes encontrados.
>>>
**(c).**

### Q8
No Modelo V visto em aula, o teste de integração é planejado a partir de qual fase do desenvolvimento?

(a) Teste de unidade. (b) Análise de requisitos. (c) Implementação. (d) Projeto arquitetural. (e) Projeto detalhado.
>>>
**(e) Projeto detalhado.** Requisitos → aceitação; arquitetural → sistema; **detalhado → integração**; implementação → unidade.

### Q9
Myers diz que um bom caso de teste é aquele que tem alta probabilidade de detectar um erro ainda não descoberto, e não um caso que mostra que o programa funciona. Explique a diferença de postura e dê exemplos de bons casos de teste para uma função que calcula a média de um vetor de notas inteiras.
>>>
Quem testa para **mostrar que funciona** escolhe, sem perceber, entradas "felizes", em que o programa obviamente dá certo, e sai com uma falsa sensação de segurança. A postura de Myers é **destrutiva**: o testador tenta **quebrar** o programa e procura as entradas com mais chance de expor defeitos (limites, casos especiais, valores inválidos). Um teste que passa não ensina nada novo, e um teste que falha revela um defeito que pode ser corrigido.

Bons casos para `media(int[] notas)`:
- **vetor vazio** `[]` → deve lançar exceção ou tratar a divisão por zero;
- **`null`** → comportamento especificado (exceção?);
- **um elemento** `[7]` → 7;
- **média não inteira** `[7, 8]` → 7.5 (pega o defeito de **divisão inteira**, que daria 7);
- **valores-limite** `[0, 10]` → 5, e **todas iguais** `[10, 10, 10]` → 10;
- **valores grandes**, que podem causar **overflow** na soma em `int`;
- notas fora da faixa (−1, 11), se a especificação as proibir.

### Q10
Uma equipe executou 200 casos de teste sem nenhuma falha. A aula pergunta: o software é de alta qualidade, ou o teste é de baixa qualidade? Discuta usando o exemplo do método que deveria somar 1 e divide por 30000.
>>>
Não dá para concluir nada só pelo número de testes que passaram. Pelo princípio de Dijkstra, testes que passam não provam ausência de defeitos. No exemplo, o método subtrai 1 em vez de somar e depois divide por 30000. Com as entradas 1, 42, 32000 e −32000, a saída obtida é igual à esperada, porque a divisão inteira "engole" a diferença de 2. Poderíamos ter 200 casos desse tipo, todos passando, com o defeito presente o tempo todo. Só entradas específicas (como 29999) o revelam. A qualidade de um conjunto de teste não está na **quantidade** de casos, e sim em **quão bem eles exercitam o programa**. Para avaliar isso, usamos **técnicas e critérios** (cobertura de ramos, análise de valor-limite, escore de mutação), que medem o teste. Se os 200 casos satisfazem critérios fortes, aumenta a confiança no software. Se são 200 variações do caminho feliz, o teste é que é fraco.

### Q11
Um método recebe dois parâmetros do tipo int, de 32 bits. Quantas combinações de entrada existem? Por que o teste exaustivo é inviável, e o que as técnicas e os critérios de teste oferecem em troca?
>>>
Cada `int` de 32 bits tem 2³² = 4.294.967.296 valores. Dois parâmetros dão **2³² × 2³² = 2⁶⁴ ≈ 1,8 × 10¹⁹ combinações**. Mesmo executando 1 bilhão de testes por segundo, seriam necessários cerca de **585 anos**. E ainda faltaria o oráculo para decidir cada resultado. Como não há tempo para o teste exaustivo, é preciso **selecionar** um subconjunto pequeno do domínio. As técnicas e os critérios oferecem: (1) uma forma **sistemática** de escolher os dados (partições de equivalência, valores-limite, caminhos, mutantes), maximizando a chance de revelar erros com poucos casos; (2) um critério de **parada** (quando os requisitos de teste estiverem satisfeitos); e (3) uma **medida** de progresso e da qualidade do teste (cobertura, escore de mutação).

### Q12
A especificação diz que um ano é bissexto quando é divisível por 4, exceto os divisíveis por 100 que não são divisíveis por 400. A função `boolean bissexto(int ano)` implementa essa regra. Identifique o domínio de entrada, o domínio de saída, três casos de teste e o oráculo.
>>>
- **Domínio de entrada:** os valores de `int` (de −2³¹ a 2³¹−1). Se a especificação restringir, os anos válidos (por exemplo, inteiros positivos).
- **Domínio de saída:** {`true`, `false`}.
- **Casos de teste** ⟨entrada, esperado⟩, um por regra:
  - ⟨2024, **true**⟩: divisível por 4 e não por 100.
  - ⟨1900, **false**⟩: divisível por 100 e não por 400.
  - ⟨2000, **true**⟩: divisível por 400.
  - (extra) ⟨2023, **false**⟩: não divisível por 4.
- **Oráculo:** a própria regra da especificação, aplicada à mão (ou um calendário ou implementação de referência confiável, como `java.time.Year.isLeap`), que decide se o valor devolvido está correto. No JUnit, ela se materializa na asserção `assertTrue(bissexto(2000))`.

### Q13
Explique a relação entre técnica de teste, critério de teste, requisitos de teste e casos de teste, como no diagrama da aula. Ilustre com a técnica estrutural.
>>>
A **técnica** é definida pela **fonte de informação** que usa (especificação, código, histórico de defeitos, modelo) e **possui critérios**. Cada **critério** é um predicado que o conjunto de testes deve satisfazer, e dele **derivam os requisitos de teste**, os elementos concretos que precisam ser exercitados. Os requisitos são **usados para gerar os casos de teste**, e os casos são **usados para satisfazer** os requisitos. A fração de requisitos satisfeitos é a **cobertura**, que mede o progresso e diz quando parar.

**Exemplo estrutural:** fonte = o **código-fonte**, transformado em grafo de fluxo de controle. Critério = **todas-arestas**. Requisitos = **cada aresta** do grafo (por exemplo, o lado verdadeiro e o lado falso de cada `if`). Casos de teste = entradas escolhidas para percorrer cada aresta, como `nota = 10`, `8`, `6` e `3` no método `conceito`. Ao executá-los, mede-se a cobertura de arestas (o JaCoCo mostra isso) e, ao chegar a 100%, o critério está satisfeito.
