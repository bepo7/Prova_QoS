# Aulas 20 e 21 — Teste Estrutural
slides: 15_Aulas20_21_Teste_Estrutural.pdf
lista: 13_lista_aula20_21_teste_estrutural.pdf

## Resumo

**Teste estrutural (caixa-branca):** deriva os **requisitos de teste da estrutura interna** (o código). Quem testa lê o código e pergunta *o que ainda não foi executado?*. **O resultado esperado continua vindo da especificação.**

**Cobertura** = requisitos exercitados / total de requisitos × 100%.

**Exemplo do Jokenpo** (1 = papel, 2 = pedra, 3 = tesoura; devolve 0 no empate, 1 ou 2 para o vencedor e −1 para escolha inválida):
```java
public int jogar(int jogador1, int jogador2) {
01   int retorno = 0;
02   if ((jogador1 > 0) && (jogador1 <= 3) && (jogador2 > 0) && (jogador2 <= 3)) {
03     if (jogador1 != jogador2) {
04       if ((jogador1 - jogador2) == -1 || (jogador1 - jogador2 == 2))
05         retorno = 1;
06       else
07         retorno = 2;
       }
08   } else
09     retorno = -1;
10   return retorno;
}
```
- Os testes `jogar(1,3)`, `jogar(3,1)` e `jogar(4,1)` dão **100% das linhas**.

| Teste | Linhas executadas | Cobertura acumulada |
|---|---|---|
| `jogar(1, 3)` | 01 02 03 04 06 07 10 | 70% |
| `jogar(3, 1)` | 01 02 03 04 05 10 | 80% |
| `jogar(4, 1)` | 01 02 08 09 10 | 100% |

- A **linha é uma medida frágil**: muda com a **formatação** (o mesmo teste dá 70% com 10 linhas e 85,7% com 7, se o `else` for para a mesma linha). O requisito precisa vir de algo que a formatação não muda: **o grafo**.

**Grafo de fluxo de controle (GFC):** **nó** = bloco de comandos que sempre executam juntos; **aresta** = passagem possível do controle; **nó de decisão** = mais de uma saída. No `for`, inicialização, condição e incremento viram três nós. O **`else` é aresta, não comando** (as linhas 06 e 08 do Jokenpo não viram nó).
- GFC do Jokenpo: nós 1, 2, 3, 4, 5, 7, 9, 10 (8 nós) e arestas (1,2) (2,3) (2,9) (3,4) (3,10) (4,5) (4,7) (5,10) (7,10) (9,10) (10 arestas). **V(G) = 10 − 8 + 2 = 4.**

<figure class="fig"><svg viewBox="0 0 320 355" width="320" role="img" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ah6" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs><line class="e" x1="170.0" y1="42.0" x2="170.0" y2="61.0" marker-end="url(#ah6)"/><line class="e" x1="157.1" y1="91.1" x2="114.4" y2="127.6" marker-end="url(#ah6)"/><text class="lb" x="141" y="110">V</text><line class="e" x1="180.9" y1="93.1" x2="257.8" y2="185.4" marker-end="url(#ah6)"/><text class="lb" x="226" y="140">F</text><line class="e" x1="100.0" y1="157.0" x2="100.0" y2="181.0" marker-end="url(#ah6)"/><text class="lb" x="106" y="170">V</text><path class="e" d="M114.2,149.3 Q215,215 176.9,312.3" marker-end="url(#ah6)"/><text class="lb" x="181" y="225">F</text><line class="e" x1="89.0" y1="213.0" x2="57.3" y2="250.5" marker-end="url(#ah6)"/><text class="lb" x="78" y="232">V</text><line class="e" x1="110.4" y1="213.5" x2="138.4" y2="249.9" marker-end="url(#ah6)"/><text class="lb" x="131" y="232">F</text><line class="e" x1="60.1" y1="272.8" x2="153.1" y2="321.2" marker-end="url(#ah6)"/><line class="e" x1="155.0" y1="281.2" x2="164.4" y2="311.8" marker-end="url(#ah6)"/><line class="e" x1="259.6" y1="213.5" x2="181.6" y2="314.9" marker-end="url(#ah6)"/><g class="nd" tabindex="0" role="button" aria-label="Nó 1: Nó 1 · linha 01 (início do método)" data-tip="Nó 1 · linha 01 (início do método)" data-code="int retorno = 0;"><circle class="n" cx="170" cy="25" r="17"/><text class="t b" x="170" y="29.5" text-anchor="middle">1</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 2: Nó 2 · linha 02 · decisão: as 4 condições juntas viram um nó só" data-tip="Nó 2 · linha 02 · decisão: as 4 condições juntas viram um nó só" data-code="if ((jogador1 &gt; 0) &amp;&amp; (jogador1 &lt;= 3) &amp;&amp;&#10;    (jogador2 &gt; 0) &amp;&amp; (jogador2 &lt;= 3))"><circle class="n" cx="170" cy="80" r="17"/><text class="t b" x="170" y="84.5" text-anchor="middle">2</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 3: Nó 3 · linha 03 · decisão: empate?" data-tip="Nó 3 · linha 03 · decisão: empate?" data-code="if (jogador1 != jogador2)"><circle class="n" cx="100" cy="140" r="17"/><text class="t b" x="100" y="144.5" text-anchor="middle">3</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 9: Nó 9 · linha 09 (saída F do nó 2: escolha inválida). A linha 08, o else, é aresta" data-tip="Nó 9 · linha 09 (saída F do nó 2: escolha inválida). A linha 08, o else, é aresta" data-code="retorno = -1;"><circle class="n" cx="270" cy="200" r="17"/><text class="t b" x="270" y="204.5" text-anchor="middle">9</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 4: Nó 4 · linha 04 · decisão: quem venceu?" data-tip="Nó 4 · linha 04 · decisão: quem venceu?" data-code="if ((jogador1 - jogador2) == -1 ||&#10;    (jogador1 - jogador2 == 2))"><circle class="n" cx="100" cy="200" r="17"/><text class="t b" x="100" y="204.5" text-anchor="middle">4</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 5: Nó 5 · linha 05 (saída V do nó 4: jogador 1 vence)" data-tip="Nó 5 · linha 05 (saída V do nó 4: jogador 1 vence)" data-code="retorno = 1;"><circle class="n" cx="45" cy="265" r="17"/><text class="t b" x="45" y="269.5" text-anchor="middle">5</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 7: Nó 7 · linha 07 (saída F do nó 4). A linha 06, o else, é aresta e não vira nó" data-tip="Nó 7 · linha 07 (saída F do nó 4). A linha 06, o else, é aresta e não vira nó" data-code="retorno = 2;"><circle class="n" cx="150" cy="265" r="17"/><text class="t b" x="150" y="269.5" text-anchor="middle">7</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 10: Nó 10 · linha 10 (onde todos os caminhos se juntam)" data-tip="Nó 10 · linha 10 (onde todos os caminhos se juntam)" data-code="return retorno;"><circle class="n" cx="170" cy="330" r="17"/><text class="t b" x="170" y="334.5" text-anchor="middle">10</text></g></svg><figcaption>GFC do Jokenpo (por decisão): 8 nós, 10 arestas, <b>V(G) = 10 − 8 + 2 = 4</b>. Os 3 testes de 100% de linhas não passam pela aresta (3,10): falta o empate <code>jogar(1,1)</code>. <b>Passe o mouse (ou toque) num nó para ver de que linha ele vem.</b></figcaption></figure>


**Critérios de fluxo de controle**
- **Todos-nós (comandos):** cada nó executado ao menos uma vez. É o que a cobertura de linhas tenta medir.
- **Todas-arestas (decisões):** cada aresta percorrida, ou seja, **cada decisão sai pelos dois lados**. No Jokenpo, os 3 testes deixam **(3,10)** sem passar e falta o **empate `jogar(1,1)`**. **Todas-arestas inclui todos-nós** (o contrário não vale).
- **Condições:** **cada condição** de uma decisão composta assume V e F. Atenção ao **curto-circuito** do Java (`&&`, `||`): em `jogar(-2, 4)` as outras três condições nem são avaliadas, então **cada condição falsa da linha 02 precisa de um teste só para ela**. No Jokenpo, são 8 testes: (1,3), (3,1), (1,1), (4,1), (−2,4), (1,−2), (1,4), (1,2).

| Teste | Entrada | O que ele acrescenta |
|---|---|---|
| papel perde para tesoura | (1, 3) | 4.1 falsa e 4.2 falsa |
| tesoura ganha de papel | (3, 1) | 4.2 verdadeira |
| empate | (1, 1) | 3 falsa |
| escolha inválida | (4, 1) | 2.2 falsa |
| jogador 1 negativo | (−2, 4) | 2.1 falsa |
| jogador 2 negativo | (1, −2) | 2.3 falsa |
| jogador 2 acima de 3 | (1, 4) | 2.4 falsa |
| papel ganha de pedra | (1, 2) | 4.1 verdadeira |

*Os quatro de todas-arestas e mais quatro, um por condição* (2.1 a 2.4 são as quatro condições da linha 02; 4.1 e 4.2, as duas da linha 04).


| Critério | Requisitos para <code>if (A &#124;&#124; B)</code> |
|---|---|
| Decisões | (A \|\| B) verdadeira e falsa |
| Condições | A V e F, B V e F |
| Decisões/condições | as duas exigências juntas |
| Condições múltiplas | as **4 combinações** de A e B |

Com `|` (sem curto-circuito), os testes (A=V,B=F) e (A=F,B=V) satisfazem **condições**, mas **não decisões** (a decisão dá V nas duas vezes).
- **Todos-caminhos:** o critério mais forte, mas **com laço não há conjunto finito** (cada volta a mais é um caminho novo).
- **Teste de laços:** o laço **não executa, executa 1 vez e executa mais de 1 vez**. Se há máximo: também **max−1, max e max+1**. É o valor limite aplicado ao número de voltas.

#### Exemplo da aula: teste de laços no somatório (max = 3)

O slide mostra o grafo de 4 nós e a tabela de caminhos. Um código compatível com esse grafo, supondo que a especificação limita o laço a **no máximo 3 voltas** (max = 3):

```java
int somatorio(int n) {     // soma 1 + 2 + ... + n
    int soma = 0;          // nó 1
    int i = 1;             // nó 1
    while (i <= n) {       // nó 2 (decisão: volta de novo?)
        soma = soma + i;   // nó 3 (corpo)
        i++;               // nó 3
    }
    return soma;           // nó 4
}
```

- **Todos-caminhos é impossível:** 1-2-4, 1-2-3-2-4, 1-2-3-2-3-2-4… cada volta a mais é um caminho novo, e eles não acabam.
- **O teste de laços escolhe as voltas pelas fronteiras**, como o valor limite: 0, 1, mais de 1 e, havendo máximo, max − 1, max e max + 1.
- **n = 4 (max + 1)** testa o que acontece quando se pede **uma volta além do permitido**. É ali que mora o defeito de fronteira (`<` trocado por `<=` na condição do laço).

<figure class="fig loopfig" data-paths='{"0":"1-2-4","1":"1-2-3-2-4","2":"1-2-3-2-3-2-4","3":"1-2-3-2-3-2-3-2-4","4":"1-2-3-2-3-2-3-2-3-2-4"}'><svg viewBox="0 0 290 215" width="290" role="img" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ah8" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs><line class="e" data-e="1-2" x1="120.0" y1="47.0" x2="120.0" y2="86.0" marker-end="url(#ah8)"/><path class="e" data-e="2-3" d="M133.2,94.2 Q175,60 215.3,93.0" marker-end="url(#ah8)"/><text class="lb" x="181" y="82">V</text><path class="e" data-e="3-2" d="M216.8,115.8 Q175,150 134.7,117.0" marker-end="url(#ah8)"/><line class="e" data-e="2-4" x1="120.0" y1="122.0" x2="120.0" y2="166.0" marker-end="url(#ah8)"/><text class="lb" x="126" y="145">F</text><g class="nd" tabindex="0" role="button" aria-label="Nó 1: Nó 1 · antes do laço" data-tip="Nó 1 · antes do laço" data-code="int soma = 0;&#10;int i = 1;"><circle class="n" data-n="1" cx="120" cy="30" r="17"/><text class="t b" x="120" y="34.5" text-anchor="middle">1</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 2: Nó 2 · decisão do laço: volta mais uma vez?" data-tip="Nó 2 · decisão do laço: volta mais uma vez?" data-code="while (i &lt;= n)"><circle class="n" data-n="2" cx="120" cy="105" r="17"/><text class="t b" x="120" y="109.5" text-anchor="middle">2</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 3: Nó 3 · corpo do laço (uma volta)" data-tip="Nó 3 · corpo do laço (uma volta)" data-code="soma = soma + i;&#10;i++;"><circle class="n" data-n="3" cx="230" cy="105" r="17"/><text class="t b" x="230" y="109.5" text-anchor="middle">3</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 4: Nó 4 · depois do laço" data-tip="Nó 4 · depois do laço" data-code="return soma;"><circle class="n" data-n="4" cx="120" cy="185" r="17"/><text class="t b" x="120" y="189.5" text-anchor="middle">4</text></g></svg><div class="runbar"><span>Percorrer com</span><button data-run="0">n = 0</button><button data-run="1">n = 1</button><button data-run="2">n = 2</button><button data-run="3">n = 3</button><button data-run="4">n = 4</button></div><div class="runout">Escolha um n para ver o caminho no grafo.</div><figcaption>GFC do somatório: 4 nós, 4 arestas, <b>V(G) = 4 − 4 + 2 = 2</b> (um laço = uma decisão). A aresta (3,2) é a volta do laço. Passe o mouse num nó para ver o código.</figcaption></figure>

| Requisito | Entrada | Caminho |
|---|---|---|
| não executa | n = 0 | 1-2-4 |
| executa uma vez | n = 1 | 1-2-3-2-4 |
| mais de uma vez, e max − 1 | n = 2 | 1-2-3-2-3-2-4 |
| max | n = 3 | 1-2-3-2-3-2-3-2-4 |
| max + 1 | n = 4 | 1-2-3-2-3-2-3-2-3-2-4 |

*Cinco caminhos no lugar de infinitos.*


**Exemplo da inserção** (ordenação): nós 1 (linha 16 + `i = 1`), 2 (`i < size`), 3 (linhas 18–19), 4 (condição do while), 5 (linhas 21–22), 6 (linha 24 + `i++`), 7 (saída). Arestas: (1,2) (2,3) (2,7) (3,4) (4,5) (4,6) (5,4) (6,2), **V(G) = 8 − 7 + 2 = 3**. Um teste para todas-arestas: `a = {2,1}`, `size = 2`. While 0, 1 e 2 vezes: {1,2}, {2,1} e {3,2,1}.

**Caminho básico (McCabe):** reduz os caminhos aos **independentes** (cada um traz **ao menos uma aresta nova**). Quantos? **V(G) = E − N + 2 = decisões binárias + 1.** Escolha um caminho base e **troque a saída de uma decisão por vez**. O conjunto **não é único** e **sempre cobre todos-nós e todas-arestas**.
- **JaCoCo diz 8 para o Jokenpo, a aula diz 4:** **GFC por decisão** (10 arestas, 8 nós, V = 4) × **GFC por condição** (18 arestas, 12 nós, V = 8). O JaCoCo conta **cada `&&` e `||` como um desvio a mais**. A classe aparece com 9 (8 + 1 do construtor). *Antes de comparar complexidades, veja de que grafo a ferramenta fala.*

**Fluxo de dados (Rapps e Weyuker, 1985):** segue o valor de cada variável e testa a ligação **definição → uso**.
- **Definição:** a variável recebe valor (`max = v[i]`).
- **Uso:** o valor é lido. **c-uso** (computacional: conta, `return`) fica **no nó**. **p-uso** (predicativo: condição) fica **nas arestas que saem da decisão**.
- `x = x + 1`: primeiro um **c-uso** do valor antigo, depois a **definição** do novo.
- **Par def-uso:** uma definição e um uso que ela alcança **sem redefinição no caminho**.
- **Todas-definições:** cada definição chega a **ao menos um** uso. **Todos-usos:** cada definição chega a **todos** os seus usos.
- Exemplo `maximo`: `max` é definido nos nós 1 e 4 e usado em (3,4), (3,5) e 6, o que dá **6 pares**. `{3,5}` e `{5,3}` dão **100% de branches**, mas **não** todos-usos. O defeito `if (v[i] > v[0])` só é pego por `{1,5,2}` (par <4,(3,5)>). ***100% de branches no JaCoCo não garante todos-usos.***

Os seis pares def-uso de `max` (definições nos nós 1 e 4; usos nas arestas (3,4) e (3,5), que saem do `if`, e no nó 6):

| Par | O que acontece | Uma entrada que cobre |
|---|---|---|
| <1,(3,4)> | o max inicial perde a comparação | {3, 5} |
| <1,(3,5)> | o max inicial vence a comparação | {5, 3} |
| <1,6> | o max inicial chega ao return | {5, 3} |
| <4,(3,4)> | um max novo perde a comparação seguinte | {1, 2, 3} |
| <4,(3,5)> | um max novo vence a comparação seguinte | {1, 5, 2} |
| <4,6> | um max novo chega ao return | {3, 5} |


**Requisito não executável:** não existe entrada que o exercite (caminho inviável, combinação impossível). Por isso nenhuma ferramenta promete 100% em todo critério.

**JaCoCo** (Java Code Coverage): **instrumenta o bytecode** durante os testes, sem mexer no fonte. Gera HTML, XML e CSV (EclEmma é o JaCoCo no Eclipse). `mvn clean test` gera `target/site/jacoco/index.html`.
| Contador | Mede | Na aula |
|---|---|---|
| Instructions | instruções de bytecode | a mais fina |
| Lines | linhas com ≥ 1 instrução executada | ≈ todos-nós |
| **Branches** | saídas de cada desvio, **por condição** | **todas-arestas no grafo separado** (usado na Entrega 2) |
| Cxty | complexidade ciclomática **contando condições** | tamanho do caminho básico |
| Methods/Classes | ≥ 1 instrução executada | a mais grossa |
- Cores: **verde** = executado, **amarelo** = desvio com saídas sem teste, **vermelho** = não executado.
- **Cuidados:** o `jacoco.exec` **acumula** (rode com `clean`); **teste que falha também conta** cobertura; **teste sem `assert` dá a mesma cobertura** que um teste correto. O **JaCoCo não mede fluxo de dados**. *Cobertura diz o que não foi testado, não que o resto foi bem testado.*

## Lista

### Q1
No teste estrutural, de onde vêm os requisitos de teste e de onde vem o resultado esperado?

(a) Os requisitos vêm do histórico de defeitos, e o resultado esperado do cliente.
(b) Os requisitos vêm da estrutura interna do programa, e o resultado esperado continua vindo da especificação.
(c) Os requisitos vêm da especificação, e o resultado esperado vem do código.
(d) Os dois vêm da especificação.
(e) Os dois vêm do código.
>>>
**(b).** Se o esperado viesse do código, o teste só confirmaria o que o código faz, inclusive os defeitos.

### Q2
O mesmo teste jogar(1, 3) deu 70% de cobertura de linhas numa versão do Jokenpo e 85,7% em outra, sem nenhum teste novo. O que mudou?

(a) O JUnit mudou de versão. (b) O JaCoCo passou a contar condições. (c) O defeito foi corrigido. (d) O teste passou a percorrer mais arestas. (e) A formatação: o else foi para a mesma linha do comando, e a contagem de linhas mudou.
>>>
**(e).** 7/10 = 70% e 6/7 = 85,7%. A linha é uma medida frágil.

### Q3
Considere o Jokenpo da aula (código no resumo). Os testes jogar(1, 3), jogar(3, 1) e jogar(4, 1) cobrem todos os nós. Que aresta fica sem passar, e que teste a cobre?

(a) Nenhuma: os três testes já cobrem todas as arestas.
(b) (9,10), coberta por jogar(0, 0).
(c) (4,5), coberta por jogar(2, 1).
(d) (2,9), coberta por jogar(5, 5).
(e) (3,10), coberta por jogar(1, 1).
>>>
**(e).** A aresta (3,10) é o lado falso de `jogador1 != jogador2`, ou seja, o **empate**.

### Q4
Qual relação entre os critérios todos-nós e todas-arestas está correta?

(a) Os dois critérios são equivalentes.
(b) Todas-arestas inclui todos-nós: quem percorre toda aresta passa por todo nó, e a volta não vale.
(c) Todos-nós inclui todas-arestas.
(d) Todas-arestas só se aplica a programas sem laço.
(e) Nenhum inclui o outro.
>>>
**(b).**

### Q5
Para `if (A | B)`, em que o operador `|` do Java avalia sempre as duas condições, os testes (A verdadeira, B falsa) e (A falsa, B verdadeira) satisfazem:

(a) o critério de decisões, mas não o de condições.
(b) nenhum critério.
(c) o critério de condições, mas não o de decisões, porque a decisão dá verdadeiro nas duas vezes.
(d) o critério de condições múltiplas.
(e) os critérios de decisões e de condições.
>>>
**(c).** Cada condição foi V e F, mas `A | B` foi V nos dois testes. Falta o caso (F, F).

### Q6
Um laço pode repetir no máximo 10 vezes. Pelo critério de teste de laços, quais quantidades de voltas devem ser exercitadas?

(a) 0, 1, mais de uma, 9, 10 e 11. (b) Todas as quantidades de 0 a 10. (c) 0 e 10. (d) 1, 5 e 10. (e) Só 10.
>>>
**(a).** 0, 1, mais de uma, e max − 1, max e max + 1.

### Q7
No comando `if (saldo > limite)`, que tipo de uso as variáveis saldo e limite têm, e onde ele fica no grafo def-uso?

(a) Uso computacional, nas arestas que saem do nó. (b) Uso computacional, no nó da decisão. (c) Nenhum uso, porque a comparação não altera as variáveis. (d) Definição, no nó da decisão. (e) Uso predicativo, nas arestas que saem do nó de decisão.
>>>
**(e) p-uso**, associado às arestas de saída da decisão.

### Q8
No comando `x = x + 1`, o que acontece com a variável x?

(a) Só definição. (b) Primeiro um uso computacional do valor antigo, depois a definição do novo. (c) Primeiro a definição, depois o uso. (d) Só uso computacional. (e) Uso predicativo.
>>>
**(b).**

### Q9
A conta feita em aula deu complexidade ciclomática 4 para o método jogar, e o JaCoCo informa 8. Qual é a explicação?

(a) A conta da aula está errada.
(b) O JaCoCo conta as linhas, não as decisões.
(c) O JaCoCo conta pelo grafo com as condições separadas: cada && e cada || vira um desvio a mais.
(d) O JaCoCo soma a complexidade dos testes.
(e) O JaCoCo está errado.
>>>
**(c).** São 3 decisões + 1 = 4, contra 7 condições (4 na linha 02, 1 na 03 e 2 na 04) + 1 = 8.

### Q10
Qual afirmação sobre a cobertura medida pelo JaCoCo está correta?

(a) 100% de branches garante que todos os defeitos foram encontrados.
(b) Rodar sem o clean sempre dá um número mais preciso.
(c) O JaCoCo mede os critérios de fluxo de dados.
(d) Teste que falha não conta para a cobertura.
(e) Um teste sem nenhum assert dá a mesma cobertura que um teste correto.
>>>
**(e).**

### Q11
Por que o critério todos-caminhos não pode ser satisfeito num programa com laço?

(a) Porque laço não gera caminho no GFC.
(b) Porque todos-caminhos só se aplica a fluxo de dados.
(c) Porque o JaCoCo não mede caminhos.
(d) Porque cada volta a mais no laço é um caminho novo, e os caminhos não têm fim.
(e) Porque laços sempre têm requisitos não executáveis.
>>>
**(d).**

### Q12
```java
public int contaNegativos(int[] v) {
    int c = 0;
    int i = 0;
    while (i < v.length) {
        if (v[i] < 0) {
            c++;
        }
        i++;
    }
    return c;
}
```
(a) Desenhe o GFC e numere os nós. (b) Liste os requisitos de todos-nós e de todas-arestas. (c) Dê um único caso de teste que satisfaça todas-arestas, com o resultado esperado. (d) Calcule V(G) e liste os caminhos do teste do caminho básico. (e) Dê as entradas que o teste de laços pede para 0, 1 e mais de uma volta.
>>>
**(a)** Nós:
1. `int c = 0; int i = 0;`
2. `while (i < v.length)`
3. `if (v[i] < 0)`
4. `c++`
5. `i++`
6. `return c`

<figure class="fig"><svg viewBox="0 0 320 330" width="320" role="img" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ahq12e" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs><line class="e" data-e="1-2" x1="150.0" y1="42.0" x2="150.0" y2="76.0" marker-end="url(#ahq12e)"/><line class="e" data-e="2-3" x1="150.0" y1="112.0" x2="150.0" y2="146.0" marker-end="url(#ahq12e)"/><text class="lb" x="156" y="130">V</text><line class="e" data-e="2-6" x1="167.0" y1="95.0" x2="261.0" y2="95.0" marker-end="url(#ahq12e)"/><text class="lb" x="221" y="95">F</text><line class="e" data-e="3-4" x1="162.4" y1="176.6" x2="211.1" y2="222.0" marker-end="url(#ahq12e)"/><text class="lb" x="194" y="200">V</text><line class="e" data-e="3-5" x1="150.0" y1="182.0" x2="150.0" y2="286.0" marker-end="url(#ahq12e)"/><text class="lb" x="156" y="235">F</text><line class="e" data-e="4-5" x1="212.6" y1="246.6" x2="163.9" y2="292.0" marker-end="url(#ahq12e)"/><path class="e" data-e="5-2" d="M137.0,294.1 Q25,200 135.5,107.2" marker-end="url(#ahq12e)"/><text class="lb" x="94" y="200">volta</text><g class="nd" tabindex="0" role="button" aria-label="Nó 1: Nó 1 · início" data-tip="Nó 1 · início" data-code="int c = 0;&#10;int i = 0;"><circle class="n" data-n="1" cx="150" cy="25" r="17"/><text class="t b" x="150" y="29.5" text-anchor="middle">1</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 2: Nó 2 · decisão do laço" data-tip="Nó 2 · decisão do laço" data-code="while (i &lt; v.length)"><circle class="n" data-n="2" cx="150" cy="95" r="17"/><text class="t b" x="150" y="99.5" text-anchor="middle">2</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 6: Nó 6 · saída F do laço" data-tip="Nó 6 · saída F do laço" data-code="return c;"><circle class="n" data-n="6" cx="280" cy="95" r="17"/><text class="t b" x="280" y="99.5" text-anchor="middle">6</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 3: Nó 3 · decisão" data-tip="Nó 3 · decisão" data-code="if (v[i] &lt; 0)"><circle class="n" data-n="3" cx="150" cy="165" r="17"/><text class="t b" x="150" y="169.5" text-anchor="middle">3</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 4: Nó 4 · saída V do nó 3" data-tip="Nó 4 · saída V do nó 3" data-code="c++;"><circle class="n" data-n="4" cx="225" cy="235" r="17"/><text class="t b" x="225" y="239.5" text-anchor="middle">4</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 5: Nó 5 · fim do corpo; volta para o nó 2" data-tip="Nó 5 · fim do corpo; volta para o nó 2" data-code="i++;"><circle class="n" data-n="5" cx="150" cy="305" r="17"/><text class="t b" x="150" y="309.5" text-anchor="middle">5</text></g></svg><figcaption>GFC de <code>contaNegativos</code>: 6 nós e 7 arestas, com a aresta de volta (5,2) do laço. <b>V(G) = 7 − 6 + 2 = 3</b>. Passe o mouse (ou toque) num nó para ver o código.</figcaption></figure>

Arestas: (1,2), (2,3), (2,6), (3,4), (3,5), (4,5), (5,2).

**(b)** Todos-nós: {1, 2, 3, 4, 5, 6}. Todas-arestas: {(1,2), (2,3), (2,6), (3,4), (3,5), (4,5), (5,2)}.

**(c)** `v = {-1, 2}` → esperado **1**. Caminho: 1-2-3-4-5-2-3-5-2-6, que percorre as 7 arestas.

**(d)** V(G) = 7 − 6 + 2 = **3** (ou 2 decisões + 1). Caminhos independentes:
| Caminho | Entrada | Esperado |
|---|---|---|
| 1-2-6 | `{}` | 0 |
| 1-2-3-5-2-6 | `{4}` | 0 |
| 1-2-3-4-5-2-6 | `{-4}` | 1 |

(Cada um traz uma aresta nova: (2,6); depois (2,3), (3,5) e (5,2); depois (3,4) e (4,5).)

**(e)** 0 voltas: `v = {}` → 0. 1 volta: `v = {-3}` → 1. Mais de uma: `v = {-1, 5, -2}` → 2. O laço não tem máximo fixo, então não há max − 1, max e max + 1.

### Q13
```java
public int desconto(int valor, boolean vip) {
    int d = 0;              // nó 1
    if (valor > 100) {      // nó 1
        d = 10;             // nó 2
    }
    if (vip) {              // nó 3
        d = d + 5;          // nó 4
    }
    return valor - d;       // nó 5
}
```

<figure class="fig"><svg viewBox="0 0 470 330" width="470" role="img" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ahq13a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs><line class="e" data-e="1-2" x1="237.2" y1="36.2" x2="184.3" y2="82.5" marker-end="url(#ahq13a)"/><text class="lb" x="216" y="60">V</text><line class="e" data-e="1-3" x1="250.0" y1="42.0" x2="250.0" y2="146.0" marker-end="url(#ahq13a)"/><text class="lb" x="256" y="95">F</text><line class="e" data-e="2-3" x1="182.8" y1="106.2" x2="235.7" y2="152.5" marker-end="url(#ahq13a)"/><line class="e" data-e="3-4" x1="237.2" y1="176.2" x2="184.3" y2="222.5" marker-end="url(#ahq13a)"/><text class="lb" x="216" y="200">V</text><line class="e" data-e="3-5" x1="250.0" y1="182.0" x2="250.0" y2="286.0" marker-end="url(#ahq13a)"/><text class="lb" x="256" y="235">F</text><line class="e" data-e="4-5" x1="182.8" y1="246.2" x2="235.7" y2="292.5" marker-end="url(#ahq13a)"/><g class="nd" tabindex="0" role="button" aria-label="Nó 1: Nó 1" data-tip="Nó 1" data-code="int d = 0;&#10;if (valor &gt; 100)"><circle class="n" data-n="1" cx="250" cy="25" r="17"/><text class="t b" x="250" y="29.5" text-anchor="middle">1</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 2: Nó 2 · saída V do nó 1" data-tip="Nó 2 · saída V do nó 1" data-code="d = 10;"><circle class="n" data-n="2" cx="170" cy="95" r="17"/><text class="t b" x="170" y="99.5" text-anchor="middle">2</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 3: Nó 3" data-tip="Nó 3" data-code="if (vip)"><circle class="n" data-n="3" cx="250" cy="165" r="17"/><text class="t b" x="250" y="169.5" text-anchor="middle">3</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 4: Nó 4 · saída V do nó 3" data-tip="Nó 4 · saída V do nó 3" data-code="d = d + 5;"><circle class="n" data-n="4" cx="170" cy="235" r="17"/><text class="t b" x="170" y="239.5" text-anchor="middle">4</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 5: Nó 5" data-tip="Nó 5" data-code="return valor - d;"><circle class="n" data-n="5" cx="250" cy="305" r="17"/><text class="t b" x="250" y="309.5" text-anchor="middle">5</text></g><text class="t" x="276" y="30" text-anchor="start">d = 0; if (valor > 100)</text><text class="t" x="144" y="100" text-anchor="end">d = 10</text><text class="t" x="276" y="170" text-anchor="start">if (vip)</text><text class="t" x="144" y="240" text-anchor="end">d = d + 5</text><text class="t" x="276" y="310" text-anchor="start">return valor − d</text></svg><figcaption>GFC de <code>desconto</code>: as 6 arestas do enunciado. Passe o mouse (ou toque) num nó para ver o código.</figcaption></figure>

As arestas são (1,2), (1,3), (2,3), (3,4), (3,5) e (4,5). (a) Liste as definições e os usos da variável d e todas as associações def-uso de d, no formato ⟨definição, uso, variável⟩. (b) Mostre que os testes desconto(150, true) e desconto(50, false) satisfazem todas-arestas, mas não todos-usos. (c) Que testes faltam para todos-usos?
>>>
**(a)** Definições de `d`: nó **1** (`d = 0`), nó **2** (`d = 10`) e nó **4** (`d = d + 5`). Usos de `d` (todos **c-usos**, não há p-uso de `d`): nó **4** (`d + 5`, uso do valor antigo antes de redefinir) e nó **5** (`valor - d`).

<figure class="fig"><svg viewBox="0 0 470 330" width="470" role="img" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ahq13b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs><line class="e" data-e="1-2" x1="237.2" y1="36.2" x2="184.3" y2="82.5" marker-end="url(#ahq13b)"/><text class="lb" x="216" y="60">V</text><line class="e" data-e="1-3" x1="250.0" y1="42.0" x2="250.0" y2="146.0" marker-end="url(#ahq13b)"/><text class="lb" x="256" y="95">F</text><line class="e" data-e="2-3" x1="182.8" y1="106.2" x2="235.7" y2="152.5" marker-end="url(#ahq13b)"/><line class="e" data-e="3-4" x1="237.2" y1="176.2" x2="184.3" y2="222.5" marker-end="url(#ahq13b)"/><text class="lb" x="216" y="200">V</text><line class="e" data-e="3-5" x1="250.0" y1="182.0" x2="250.0" y2="286.0" marker-end="url(#ahq13b)"/><text class="lb" x="256" y="235">F</text><line class="e" data-e="4-5" x1="182.8" y1="246.2" x2="235.7" y2="292.5" marker-end="url(#ahq13b)"/><g class="nd" tabindex="0" role="button" aria-label="Nó 1: Nó 1" data-tip="Nó 1" data-code="int d = 0;&#10;if (valor &gt; 100)"><circle class="n" data-n="1" cx="250" cy="25" r="17"/><text class="t b" x="250" y="29.5" text-anchor="middle">1</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 2: Nó 2 · saída V do nó 1" data-tip="Nó 2 · saída V do nó 1" data-code="d = 10;"><circle class="n" data-n="2" cx="170" cy="95" r="17"/><text class="t b" x="170" y="99.5" text-anchor="middle">2</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 3: Nó 3" data-tip="Nó 3" data-code="if (vip)"><circle class="n" data-n="3" cx="250" cy="165" r="17"/><text class="t b" x="250" y="169.5" text-anchor="middle">3</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 4: Nó 4 · saída V do nó 3" data-tip="Nó 4 · saída V do nó 3" data-code="d = d + 5;"><circle class="n" data-n="4" cx="170" cy="235" r="17"/><text class="t b" x="170" y="239.5" text-anchor="middle">4</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 5: Nó 5" data-tip="Nó 5" data-code="return valor - d;"><circle class="n" data-n="5" cx="250" cy="305" r="17"/><text class="t b" x="250" y="309.5" text-anchor="middle">5</text></g><text class="t" x="276" y="30" text-anchor="start"><tspan class="b">def</tspan> d</text><text class="t" x="144" y="100" text-anchor="end"><tspan class="b">def</tspan> d</text><text class="t" x="276" y="170" text-anchor="start">(não usa d)</text><text class="t" x="144" y="240" text-anchor="end"><tspan class="b">uso</tspan> d, depois <tspan class="b">def</tspan> d</text><text class="t" x="276" y="310" text-anchor="start"><tspan class="b">uso</tspan> d</text></svg><figcaption>Definições e usos de <code>d</code>. Cada par liga uma <b>def</b> a um <b>uso</b> alcançado sem outra def no meio: ⟨1,4⟩ ⟨1,5⟩ ⟨2,4⟩ ⟨2,5⟩ ⟨4,5⟩.</figcaption></figure>

Associações:
- ⟨1, 4, d⟩ (caminho 1-3-4)
- ⟨1, 5, d⟩ (caminho 1-3-5)
- ⟨2, 4, d⟩ (caminho 2-3-4)
- ⟨2, 5, d⟩ (caminho 2-3-5)
- ⟨4, 5, d⟩ (caminho 4-5)

**(b)** `desconto(150, true)` percorre 1-2-3-4-5, ou seja, as arestas (1,2), (2,3), (3,4) e (4,5). `desconto(50, false)` percorre 1-3-5, ou seja, (1,3) e (3,5). Juntos, cobrem as **6 arestas**, e todas-arestas está satisfeito. Mas cobrem só os pares ⟨2,4⟩, ⟨4,5⟩ (primeiro teste) e ⟨1,5⟩ (segundo). Ficam de fora **⟨1,4,d⟩** e **⟨2,5,d⟩**, então todos-usos não está satisfeito.

**(c)**
- ⟨1,4,d⟩: valor ≤ 100 e vip, caminho 1-3-4-5 → **`desconto(50, true)`**, esperado **45**.
- ⟨2,5,d⟩: valor > 100 e não vip, caminho 1-2-3-5 → **`desconto(150, false)`**, esperado **140**.

### Q14
O que é um requisito de teste não executável? Por que a existência desses requisitos faz com que nenhuma ferramenta prometa 100% de cobertura em todo critério? Use o exemplo do método de inserção visto em aula.
>>>
Um **requisito de teste não executável** (ou não factível) é um elemento exigido pelo critério (um nó, uma aresta, um caminho, uma combinação de condições ou um par def-uso) para o qual **não existe nenhuma entrada** capaz de exercitá-lo, porque a lógica do programa torna aquele trecho ou percurso impossível (condições contraditórias, código morto, laços com número de voltas amarrado).

Como **decidir se um requisito é executável é, em geral, indecidível**, nenhuma ferramenta consegue identificar e descontar automaticamente todos eles. Então ela não pode prometer que 100% seja sempre alcançável: o máximo atingível pode ser menor que 100%, e cabe a uma pessoa analisar os requisitos restantes. Quanto mais exigente o critério (caminhos, todos-usos, condições múltiplas), mais requisitos não executáveis tendem a aparecer.

**Exemplo na inserção** (GFC: 1 início/`i=1`, 2 `i<size`, 3 `aux`/`j=i-1`, 4 condição do while, 5 corpo do while, 6 `a[j+1]=aux; i++`, 7 saída): na **primeira** iteração do `for` (i = 1), `j` começa em 0, então o `while` pode executar **no máximo uma vez** (depois do `j--`, `j = -1` e a condição `j >= 0` fica falsa). Um caminho como **1-2-3-4-5-4-5-4-6-2-7** (duas voltas do while na primeira e única iteração do for, e depois sair) é exigido por um critério de caminhos ou de laços, mas **não existe entrada que o percorra**: é um requisito não executável. Da mesma forma, dentro do `for` a primeira avaliação de `j >= 0` nunca é falsa (j = i − 1 ≥ 0), o que torna inviáveis os caminhos que dependem disso.
