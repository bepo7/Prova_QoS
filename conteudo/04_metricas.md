# Aula 5 — Métricas de Produto
slides: 05_Aula05_Metricas_de_Produto.pdf
lista: 04_lista_aula05_metricas.pdf

## Resumo

**Medida × métrica × indicador**
- **Medida:** o **valor observado**. "Esta classe tem 320 linhas."
- **Métrica:** a **regra** que produz o valor, com unidade. "LOC = linhas não vazias e não comentadas."
- **Indicador:** a medida lida contra um **critério de decisão**. "Acima de 300 linhas, a classe entra na fila de revisão."

**Escalas** (definem quais operações fazem sentido)
| Escala | Propriedade | Exemplo | Pode |
|---|---|---|---|
| Nominal | só rótulo | linguagem (Java, Python) | contar, moda |
| **Ordinal** | **ordem sem distância** | severidade baixa/média/alta | mediana, ordenar. **Média NÃO faz sentido** |
| Intervalar | distância com sentido, **zero convencional** | data do commit | diferenças |
| Razão | **zero absoluto** | LOC, nº de defeitos, V(G) | razões ("o dobro") |

**Famílias de métrica:** de **produto** (LOC, complexidade, acoplamento, coesão), de **processo** (tempo médio de correção, retrabalho, defeitos por fase) e de **projeto** (custo, prazo, tamanho da equipe).

**LOC: regras de contagem** (exemplo da aula: 13 físicas / 11 sem brancos / **10 SLOC** sem comentários / **6 comandos**, o LOC lógico)
- Linha **com código e comentário** continua contando como SLOC. Só sai a linha **só de comentário**.
- O LOC lógico conta os **comandos** (declaração de variável, if, for, atribuição, return). Não conta a assinatura do método nem as chaves.
- **Serve para:** normalizar (densidade de defeitos = **defeitos/KLOC**), acompanhar o crescimento entre versões e comparar módulos **da mesma linguagem e do mesmo estilo**.
- **Engana quando:** compara linguagens diferentes, depende de estilo ou formatador, inclui código gerado ou **vira meta de produtividade** (o número sobe e o sistema piora).

**Complexidade ciclomática (McCabe, 1976)**: conta os **caminhos independentes** no grafo de fluxo de controle e depende das **decisões**, não do tamanho.
- **V(G) = E − N + 2P** (E = arestas, N = nós, P = componentes conexos, que vale 1 para um método).
- **Atalho: V(G) = nº de pontos de decisão + 1.**
  - **Contam:** `if`, `else if`, `while`, `for`, `do-while`, **cada `case`**, **cada `catch`**, **`&&`, `||`** e o ternário `?:`.
  - **Não contam:** `else`, `default`, chamada de método, sequência.
- Faixas (SEI): 1–10 risco baixo · 11–20 moderado · 21–50 alto · >50 difícil de testar. McCabe propôs 10 como limite.
- **Ligação com teste:** V(G) é o tamanho do **conjunto básico de caminhos**. Cobri-lo garante que todo ramo foi executado. Mais complexidade significa mais casos de teste.
- **Limites:** não distingue um `switch` plano de 15 casos de 15 `if` aninhados (os dois dão 16) e não enxerga complexidade de dados ou de nomes. A **complexidade cognitiva** (SonarQube) penaliza o aninhamento.

**Exemplo da aula (grafo de fluxo de controle):** nó = bloco de comandos executados em sequência; aresta = um desvio possível do fluxo.

<figure class="fig"><svg viewBox="0 0 240 170" width="240" role="img" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ah2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs><line class="e" x1="108.0" y1="37.0" x2="73.4" y2="71.6" marker-end="url(#ah2)"/><text class="lb" x="96" y="55">V</text><line class="e" x1="132.0" y1="37.0" x2="166.6" y2="71.6" marker-end="url(#ah2)"/><text class="lb" x="156" y="55">F</text><line class="e" x1="72.0" y1="97.0" x2="106.6" y2="131.6" marker-end="url(#ah2)"/><line class="e" x1="168.0" y1="97.0" x2="133.4" y2="131.6" marker-end="url(#ah2)"/><circle class="n" cx="120" cy="25" r="17"/><text class="t b" x="120" y="29.5" text-anchor="middle">1</text><circle class="n" cx="60" cy="85" r="17"/><text class="t b" x="60" y="89.5" text-anchor="middle">2</text><circle class="n" cx="180" cy="85" r="17"/><text class="t b" x="180" y="89.5" text-anchor="middle">3</text><circle class="n" cx="120" cy="145" r="17"/><text class="t b" x="120" y="149.5" text-anchor="middle">4</text></svg><figcaption><code>if (x &gt; 0) a(); else b(); c();</code> → N = 4 nós, E = 4 arestas, P = 1. <b>V(G) = 4 − 4 + 2 = 2</b> = 1 decisão + 1. Caminhos independentes: 1-2-4 e 1-3-4.</figcaption></figure>


**Acoplamento** (olha para **fora**: quanto depende dos outros). Do **pior para o melhor** (Constantine, Myers, Stevens):
1. **Conteúdo:** um módulo altera o interior do outro.
2. **Comum:** ambos dependem do mesmo **dado global**.
3. **Controle:** passa uma **flag** que decide o que o outro faz (`notificar(p, true)`).
4. **Marca (stamp):** passa a **estrutura inteira** quando precisa de um campo só (`calcularFrete(pedido)` usando só o CEP).
5. **Dados:** passa **só o que precisa**.

**Coesão** (olha para **dentro**: as partes tratam do mesmo assunto?). Do **pior para o melhor**:
1. **Coincidental:** sem relação nenhuma (a classe `Util`).
2. **Lógica:** agrupa por categoria e escolhe por flag.
3. **Temporal:** junta o que roda no mesmo momento (inicialização).
4. **Comunicacional:** opera sobre os mesmos dados.
5. **Funcional:** tudo contribui para **uma tarefa só**.

O objetivo é **acoplamento baixo e coesão alta**: mudança local, teste de unidade viável, reuso. Acoplamento alto é o sintoma que mais vira dívida técnica.

**C&K, Chidamber e Kemerer (1994), para OO**
| Métrica | O que é | Alto sugere |
|---|---|---|
| **WMC** | soma da complexidade dos métodos | faz muita coisa, teste caro |
| **DIT** | profundidade até a **raiz** (raiz = 0) | mais reuso, e uma mudança na raiz atinge tudo |
| **NOC** | nº de **filhas diretas** (não conta netas) | abstração errada ou ponto crítico |
| **CBO** | nº de classes acopladas | mudança se espalha |
| **RFC** | métodos próprios + os que chama | superfície de teste grande |
| **LCOM** | métodos que **não compartilham atributo** | a classe **deveria ser duas** |

<figure class="fig"><svg viewBox="0 0 520 255" width="520" role="img" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ah3" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs><line class="e" x1="235.0" y1="39" x2="95.0" y2="75"/><line class="e" x1="235.0" y1="39" x2="375.0" y2="75"/><line class="e" x1="375.0" y1="109" x2="295.0" y2="145"/><line class="e" x1="375.0" y1="109" x2="455.0" y2="145"/><line class="e" x1="455.0" y1="179" x2="455.0" y2="215"/><rect class="n hot" x="180" y="5" width="110" height="34" rx="8"/><text class="t b" x="235.0" y="26.5" text-anchor="middle">Forma</text><rect class="n" x="40" y="75" width="110" height="34" rx="8"/><text class="t b" x="95.0" y="96.5" text-anchor="middle">Circulo</text><rect class="n" x="320" y="75" width="110" height="34" rx="8"/><text class="t b" x="375.0" y="96.5" text-anchor="middle">Poligono</text><rect class="n" x="240" y="145" width="110" height="34" rx="8"/><text class="t b" x="295.0" y="166.5" text-anchor="middle">Triangulo</text><rect class="n" x="400" y="145" width="110" height="34" rx="8"/><text class="t b" x="455.0" y="166.5" text-anchor="middle">Retangulo</text><rect class="n" x="400" y="215" width="110" height="34" rx="8"/><text class="t b" x="455.0" y="236.5" text-anchor="middle">Quadrado</text></svg><figcaption><b>DIT(Quadrado) = 3</b> (distância até a raiz Forma, que tem DIT 0). <b>NOC(Poligono) = 2</b> (filhas diretas). <b>NOC(Forma) = 2</b>: netas não contam.</figcaption></figure>


Não existe **limiar universal**: depende do domínio, da linguagem e do projeto. O uso defensável é comparar com a **distribuição do próprio sistema** e olhar os extremos. O número indica o que ler primeiro, e a decisão sai da leitura do código.

**GQM, Goal-Question-Metric (Basili e Rombach)**: primeiro a **meta**, depois as **questões** e só então as **métricas**. Se ninguém sabe a que questão a métrica responde, ela não é coletada.
- Gabarito da meta: **Analisar** ⟨objeto⟩ **com o propósito de** ⟨finalidade⟩ **com respeito a** ⟨foco de qualidade⟩ **do ponto de vista de** ⟨quem⟩ **no contexto de** ⟨onde⟩.
- O erro clássico é "ligar a ferramenta, coletar 60 métricas e montar um painel" sem pergunta associada.

<figure class="fig"><svg viewBox="0 0 585 200" width="585" role="img" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ah4" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs><line class="e" x1="300.0" y1="41" x2="110.0" y2="80"/><line class="e" x1="300.0" y1="41" x2="300.0" y2="80"/><line class="e" x1="300.0" y1="41" x2="490.0" y2="80"/><line class="e" x1="110.0" y1="116" x2="50.0" y2="160"/><line class="e" x1="110.0" y1="116" x2="170.0" y2="160"/><line class="e" x1="300.0" y1="116" x2="170.0" y2="160"/><line class="e" x1="300.0" y1="116" x2="290.0" y2="160"/><line class="e" x1="490.0" y1="116" x2="410.0" y2="160"/><line class="e" x1="490.0" y1="116" x2="530.0" y2="160"/><rect class="n hot" x="230" y="5" width="140" height="36" rx="8"/><text class="t b" x="300.0" y="27.5" text-anchor="middle">Meta</text><rect class="n" x="40" y="80" width="140" height="36" rx="8"/><text class="t b" x="110.0" y="102.5" text-anchor="middle">Questão 1</text><rect class="n" x="230" y="80" width="140" height="36" rx="8"/><text class="t b" x="300.0" y="102.5" text-anchor="middle">Questão 2</text><rect class="n" x="420" y="80" width="140" height="36" rx="8"/><text class="t b" x="490.0" y="102.5" text-anchor="middle">Questão 3</text><rect class="n s" x="0" y="160" width="100" height="32" rx="8"/><text class="t b" x="50.0" y="180.5" text-anchor="middle">Métrica A</text><rect class="n s" x="120" y="160" width="100" height="32" rx="8"/><text class="t b" x="170.0" y="180.5" text-anchor="middle">Métrica B</text><rect class="n s" x="240" y="160" width="100" height="32" rx="8"/><text class="t b" x="290.0" y="180.5" text-anchor="middle">Métrica C</text><rect class="n s" x="360" y="160" width="100" height="32" rx="8"/><text class="t b" x="410.0" y="180.5" text-anchor="middle">Métrica D</text><rect class="n s" x="480" y="160" width="100" height="32" rx="8"/><text class="t b" x="530.0" y="180.5" text-anchor="middle">Métrica E</text></svg><figcaption>GQM é de cima para baixo: meta → questões → métricas. Uma métrica pode responder a mais de uma questão (B), e métrica sem questão não é coletada.</figcaption></figure>


**Lei de Goodhart:** *quando a medida vira meta, deixa de ser boa medida.* Exemplos: LOC por desenvolvedor, 100% de cobertura por decreto (testes sem asserção). Métricas descrevem o **código**, não as **pessoas**.

**Ferramentas:** SonarQube, PMD, Checkstyle, SpotBugs, CK, cloc/scc, JaCoCo, tudo no pipeline com quality gate.

## Lista

### Q1
A frase "acima de 300 linhas, a classe entra na fila de revisão" descreve, pela distinção da aula:

(a) um indicador. (b) uma escala nominal. (c) uma métrica. (d) uma questão do GQM. (e) uma medida.
>>>
**(a) indicador.** É a medida lida contra um critério de decisão.

### Q2
Uma equipe codificou a severidade dos defeitos como baixa = 1, média = 2, alta = 3 e crítica = 4, e relatou que "a severidade média dos defeitos do mês foi 2,7". Qual é o problema?

(a) A severidade está em escala ordinal, que tem ordem mas não tem distância, então a média não tem interpretação.
(b) Nenhum: a média é a medida adequada para resumir severidade.
(c) A média só é inválida porque o resultado não é um número inteiro.
(d) A severidade está em escala de razão, e o correto seria usar a soma.
(e) A severidade está em escala nominal, e o correto seria ordenar os defeitos por data.
>>>
**(a).** Nada garante que a distância entre "baixa" e "média" seja igual à distância entre "alta" e "crítica". O resumo adequado seria a **mediana** ou a **distribuição** (quantos defeitos de cada nível).

### Q3
Considere o método abaixo, com as linhas exatamente como estão.
```java
// soma os elementos pares de v
public int somaPares(int[] v) {

    int s = 0;
    for (int x : v) {
        if (x % 2 == 0) {
            s += x;   // acumula
        }
    }
    return s;
}
```
Seguindo as regras de contagem da aula, quantas são, nesta ordem, as linhas físicas, as linhas sem as em branco, as linhas sem as em branco e sem os comentários (SLOC) e os comandos (LOC lógico)?

(a) 11, 10, 9 e 6. (b) 10, 10, 9 e 5. (c) 11, 9, 9 e 6. (d) 11, 10, 10 e 5. (e) 11, 10, 9 e 5.
>>>
**(e) 11, 10, 9 e 5.**
- Físicas: 11, contando a linha em branco depois da assinatura.
- Sem brancos: 10.
- SLOC: 9. Sai só a linha 1, que é **só** comentário. A linha `s += x; // acumula` tem código e continua contando.
- Comandos: `int s = 0`, `for`, `if`, `s += x`, `return s` = **5**. Assinatura e chaves não contam (no exemplo da aula, `desconto` dá 6 pela mesma regra).

### Q4
Qual é a complexidade ciclomática do método abaixo?
```java
public double tarifa(int idade, boolean feriado, int km) {
    if (idade < 6 || idade >= 65) {
        return 0.0;
    }
    double t = 4.0;
    if (km > 20) {
        t = t + 2.0;
    }
    if (feriado) {
        t = t * 1.5;
    }
    return t;
}
```
(a) 3 (b) 4 (c) 5 (d) 6 (e) 7
>>>
**(c) 5.** Os pontos de decisão são: `if` (1), `||` (2), `if (km > 20)` (3) e `if (feriado)` (4). V(G) = 4 + 1 = **5**. A pegadinha é esquecer que o `||` conta como decisão.

### Q5
O método recebe o pedido inteiro, mas usa só o CEP.
```java
double calcularFrete(Pedido pedido) {
    return tabela.valorPara(pedido.getCep());
}
```
Pela escala de acoplamento de Constantine, Myers e Stevens, esse é o acoplamento de:

(a) conteúdo. (b) dados. (c) comum. (d) marca. (e) controle.
>>>
**(d) marca (stamp).** A estrutura inteira é passada quando só um campo é necessário. O ideal seria `calcularFrete(String cep)`, que é acoplamento de dados.

### Q6
A classe Util de um projeto reúne um método que formata datas, outro que calcula o dígito verificador de CPF e outro que compacta arquivos. Que tipo de coesão ela tem?

(a) Comunicacional. (b) Lógica. (c) Coincidental. (d) Temporal. (e) Funcional.
>>>
**(c) Coincidental.** As partes não têm relação nenhuma entre si. A aula cita literalmente a "classe Util".

### Q7
Considere a hierarquia (a indentação indica herança):
```
Veiculo
    Terrestre
        Carro
            CarroEletrico
        Moto
    Aquatico
```

<figure class="fig"><svg viewBox="0 0 520 255" width="520" role="img" xmlns="http://www.w3.org/2000/svg"><line class="e" x1="270" y1="39" x2="170" y2="75"/><line class="e" x1="270" y1="39" x2="400" y2="75"/><line class="e" x1="170" y1="109" x2="100" y2="145"/><line class="e" x1="170" y1="109" x2="240" y2="145"/><line class="e" x1="100" y1="179" x2="100" y2="215"/><rect class="n hot" x="208" y="5" width="124" height="34" rx="8"/><text class="t b" x="270" y="26.5" text-anchor="middle">Veiculo</text><rect class="n" x="108" y="75" width="124" height="34" rx="8"/><text class="t b" x="170" y="96.5" text-anchor="middle">Terrestre</text><rect class="n" x="338" y="75" width="124" height="34" rx="8"/><text class="t b" x="400" y="96.5" text-anchor="middle">Aquatico</text><rect class="n" x="38" y="145" width="124" height="34" rx="8"/><text class="t b" x="100" y="166.5" text-anchor="middle">Carro</text><rect class="n" x="178" y="145" width="124" height="34" rx="8"/><text class="t b" x="240" y="166.5" text-anchor="middle">Moto</text><rect class="n" x="38" y="215" width="124" height="34" rx="8"/><text class="t b" x="100" y="236.5" text-anchor="middle">CarroEletrico</text></svg><figcaption>A mesma hierarquia desenhada como árvore: cada linha liga a classe mãe (em cima) à filha (embaixo).</figcaption></figure>

Qual alternativa está correta?

(a) DIT(CarroEletrico) = 4 e NOC(Veiculo) = 5.
(b) DIT(Moto) = 1 e NOC(Terrestre) = 3.
(c) DIT(Aquatico) = 2 e NOC(Carro) = 0.
(d) DIT(Veiculo) = 1 e NOC(Terrestre) = 1.
(e) DIT(CarroEletrico) = 3 e NOC(Veiculo) = 2.
>>>
**(e).** DIT é a distância até a raiz, e a raiz vale 0. Assim: Veiculo = 0, Terrestre e Aquatico = 1, Carro e Moto = 2, CarroEletrico = **3**. NOC conta só as filhas **diretas**: NOC(Veiculo) = 2 (Terrestre e Aquatico), NOC(Terrestre) = 2 e NOC(Carro) = 1.

### Q8
Uma classe Conta tem dois grupos de métodos. Um só lê e altera o saldo, o outro só lê e altera o titular, e nenhum método de um grupo usa atributo do outro. Qual métrica de Chidamber e Kemerer denuncia essa situação, e o que ela sugere?

(a) NOC alto: a classe virou ponto crítico do sistema.
(b) CBO alto: a classe depende de muitas outras.
(c) LCOM alto: a classe provavelmente deveria ser duas.
(d) DIT alto: a hierarquia de herança está profunda demais.
(e) WMC baixo: a classe faz pouca coisa.
>>>
**(c) LCOM alto.**

### Q9
No GQM, qual alternativa traz, nesta ordem, uma meta, uma questão e uma métrica?

(a) "Onde os defeitos se concentram?", "defeitos por módulo" e "Analisar os módulos do sistema".
(b) "Defeitos por KLOC", "Analisar os módulos com o propósito de caracterizar" e "Onde os defeitos se concentram?".
(c) "Instalar o SonarQube", "coletar sessenta métricas" e "montar um painel".
(d) "V(G) por release", "defeitos por KLOC" e "A complexidade cresceu?".
(e) "Analisar os módulos do sistema com o propósito de caracterizar, com respeito à propensão a defeito, do ponto de vista da equipe de manutenção", "Onde os defeitos relatados se concentram?" e "defeitos por módulo".
>>>
**(e).** A meta segue o gabarito, a questão é uma pergunta e a métrica é um dado.

### Q10
Uma empresa passa a exigir 100% de cobertura de teste para aceitar qualquer entrega, e os times começam a escrever testes sem asserção para atingir o número. Esse fenômeno é descrito:

(a) pela métrica RFC, que mede a superfície de teste.
(b) pela Lei de Goodhart: quando a medida vira meta, deixa de ser boa medida.
(c) pela complexidade cognitiva, que penaliza o aninhamento.
(d) pela escala ordinal, que não permite calcular cobertura.
(e) pelo GQM, que manda coletar toda métrica disponível.
>>>
**(b).**

### Q11
Considere o método abaixo.
```java
public String conceito(int nota) {
    String c = "C";
    if (nota >= 9) {
        c = "A";
    } else if (nota >= 7) {
        c = "B";
    }
    if (nota < 5) {
        c = "R";
    }
    return c;
}
```
(a) Desenhe o grafo de fluxo de controle, numerando os nós. (b) Calcule V(G) pela fórmula E − N + 2P e pelo número de pontos de decisão, e confira que as duas contas dão o mesmo resultado. (c) Liste um conjunto de caminhos independentes e, para cada um, uma nota que o percorra.
>>>
**(a) Nós:**
1. `c = "C"; if (nota >= 9)`
2. `c = "A"`
3. `else if (nota >= 7)`
4. `c = "B"`
5. `if (nota < 5)`
6. `c = "R"`
7. `return c`

**Arestas:** 1→2, 1→3, 2→5, 3→4, 3→5, 4→5, 5→6, 5→7, 6→7.

<figure class="fig"><svg viewBox="0 0 320 385" width="320" role="img" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ahq11" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs><line class="e" data-e="1-2" x1="147.2" y1="36.2" x2="94.3" y2="82.5" marker-end="url(#ahq11)"/><text class="lb" x="126" y="60">V</text><line class="e" data-e="1-3" x1="172.8" y1="36.2" x2="225.7" y2="82.5" marker-end="url(#ahq11)"/><text class="lb" x="206" y="60">F</text><path class="e" data-e="2-5" d="M78.2,111.9 Q70,190 142.6,222.3" marker-end="url(#ahq11)"/><line class="e" data-e="3-4" x1="231.6" y1="109.8" x2="209.4" y2="148.5" marker-end="url(#ahq11)"/><text class="lb" x="226" y="130">V</text><path class="e" data-e="3-5" d="M246.2,110.8 Q275,185 177.7,223.1" marker-end="url(#ahq11)"/><text class="lb" x="244" y="174">F</text><line class="e" data-e="4-5" x1="191.1" y1="179.5" x2="170.0" y2="213.8" marker-end="url(#ahq11)"/><line class="e" data-e="5-6" x1="148.0" y1="242.0" x2="108.4" y2="281.6" marker-end="url(#ahq11)"/><text class="lb" x="134" y="262">V</text><path class="e" data-e="5-7" d="M170.7,243.2 Q225,310 175.1,348.4" marker-end="url(#ahq11)"/><text class="lb" x="198" y="302">F</text><line class="e" data-e="6-7" x1="107.0" y1="307.0" x2="146.6" y2="346.6" marker-end="url(#ahq11)"/><g class="nd" tabindex="0" role="button" aria-label="Nó 1: Nó 1 · início + 1ª decisão" data-tip="Nó 1 · início + 1ª decisão" data-code="String c = &quot;C&quot;;&#10;if (nota &gt;= 9)"><circle class="n" data-n="1" cx="160" cy="25" r="17"/><text class="t b" x="160" y="29.5" text-anchor="middle">1</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 2: Nó 2 · saída V do nó 1" data-tip="Nó 2 · saída V do nó 1" data-code="c = &quot;A&quot;;"><circle class="n" data-n="2" cx="80" cy="95" r="17"/><text class="t b" x="80" y="99.5" text-anchor="middle">2</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 3: Nó 3 · saída F do nó 1 · decisão" data-tip="Nó 3 · saída F do nó 1 · decisão" data-code="else if (nota &gt;= 7)"><circle class="n" data-n="3" cx="240" cy="95" r="17"/><text class="t b" x="240" y="99.5" text-anchor="middle">3</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 4: Nó 4 · saída V do nó 3" data-tip="Nó 4 · saída V do nó 3" data-code="c = &quot;B&quot;;"><circle class="n" data-n="4" cx="200" cy="165" r="17"/><text class="t b" x="200" y="169.5" text-anchor="middle">4</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 5: Nó 5 · onde os caminhos do 1º if se juntam · decisão" data-tip="Nó 5 · onde os caminhos do 1º if se juntam · decisão" data-code="if (nota &lt; 5)"><circle class="n" data-n="5" cx="160" cy="230" r="17"/><text class="t b" x="160" y="234.5" text-anchor="middle">5</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 6: Nó 6 · saída V do nó 5" data-tip="Nó 6 · saída V do nó 5" data-code="c = &quot;R&quot;;"><circle class="n" data-n="6" cx="95" cy="295" r="17"/><text class="t b" x="95" y="299.5" text-anchor="middle">6</text></g><g class="nd" tabindex="0" role="button" aria-label="Nó 7: Nó 7 · fim" data-tip="Nó 7 · fim" data-code="return c;"><circle class="n" data-n="7" cx="160" cy="360" r="17"/><text class="t b" x="160" y="364.5" text-anchor="middle">7</text></g></svg><figcaption>GFC de <code>conceito</code>: 7 nós, 9 arestas, <b>V(G) = 9 − 7 + 2 = 4</b>. Passe o mouse (ou toque) num nó para ver o código dele.</figcaption></figure>

**(b)** E = 9, N = 7, P = 1 → V(G) = 9 − 7 + 2 = **4**. Pontos de decisão: `nota >= 9`, `nota >= 7` e `nota < 5` = 3, então 3 + 1 = **4**. As duas contas batem.

**(c)** Base de 4 caminhos:
| Caminho | Nota | Saída |
|---|---|---|
| 1-2-5-7 | 10 | "A" |
| 1-3-4-5-7 | 8 | "B" |
| 1-3-5-7 | 6 | "C" |
| 1-3-5-6-7 | 3 | "R" |

Observação: o caminho 1-2-5-6-7 é **inviável** (nota ≥ 9 e < 5 ao mesmo tempo), por isso a base usa 1-3-5-6-7.

### Q12
Uma gerente quer comparar a produtividade de duas equipes pelo total de linhas de código escritas no mês. Uma equipe programa em Java, a outra em Python. Explique por que essa comparação não se sustenta e diga para que LOC serve de fato.
>>>
LOC depende da **linguagem**: 100 linhas de Java não equivalem a 100 de Python, porque Java é mais verboso e a mesma funcionalidade ocupa mais linhas. Depende também do **estilo e do formatador** do time e de código gerado, e cada ferramenta conta de um jeito. Além disso, usar LOC como medida de produtividade das **pessoas** cai na **Lei de Goodhart**: a equipe passa a escrever mais linhas (código prolixo, duplicado), o número sobe e o sistema piora. Escrever menos código para resolver o mesmo problema costuma ser *melhor*. LOC serve de fato para **dimensionar e normalizar** outras medidas (densidade de defeitos = defeitos/KLOC), **acompanhar o crescimento** do sistema entre versões e **comparar módulos do mesmo projeto**, na mesma linguagem e estilo.

### Q13
```java
void notificar(Pedido p, boolean porEmail) {
    if (porEmail) {
        enviaEmail(p.cliente().email());
    } else {
        enviaSms(p.cliente().telefone());
    }
}
// quem chama:
notificar(pedido, true);
```
Que tipo de acoplamento existe entre quem chama e o método? Por que ele é problemático? Que efeito teria, na complexidade ciclomática, separar o método em notificarPorEmail e notificarPorSms?
>>>
É **acoplamento de controle**: quem chama passa uma **flag** (`porEmail`) que decide o fluxo interno do método. É problemático porque quem chama precisa conhecer a lógica interna do método (o que `true` significa), a chamada fica ilegível (`notificar(pedido, true)`) e qualquer novo canal (WhatsApp, por exemplo) obriga a mudar a flag, o método e todos os chamadores. Além disso, o método passa a ter **duas responsabilidades** (coesão lógica). Há também acoplamento de **marca**, já que ele recebe o `Pedido` inteiro e usa só o e-mail ou o telefone.

**Efeito em V(G):** `notificar` tem V(G) = 2 (um `if`). Separado em `notificarPorEmail(String email)` e `notificarPorSms(String telefone)`, cada método fica com **V(G) = 1**: sem decisão, um caminho só, testável com um único caso. A decisão sai de dentro do método. Como o chamador já sabe o que quer, ele chama o método certo e não precisa de `if`. E de quebra o acoplamento vira de **dados** (passa só o e-mail ou o telefone).

### Q14
A equipe do sistema de matrícula quer saber se a suíte de testes está protegendo as partes do sistema que mais mudam. Usando o GQM, escreva a meta no gabarito visto em aula, duas questões e ao menos uma métrica para cada questão.
>>>
**Meta:** *Analisar* a suíte de testes do sistema de matrícula *com o propósito de* avaliar *com respeito à* proteção (cobertura e capacidade de detectar defeitos) das partes que mais mudam, *do ponto de vista da* equipe de desenvolvimento/manutenção, *no contexto da* graduação.

- **Q1: Quais módulos mudam mais?**
  - número de commits por módulo nos últimos N meses (churn);
  - linhas alteradas por módulo por release.
- **Q2: Os módulos que mais mudam estão bem cobertos pelos testes?**
  - cobertura de arestas/ramos (JaCoCo) por módulo, cruzada com o churn;
  - escore de mutação (PIT) por módulo.
- *(Q3 opcional): Os defeitos que escapam para produção vêm dos módulos que mais mudam?*
  - defeitos de produção por módulo, defeitos/KLOC.

### Q15
A aula diz que não existe valor de referência universal para as métricas de Chidamber e Kemerer. Por que não? Como, então, usá-las de forma defensável?
>>>
Porque o valor "normal" depende do **domínio**, da **linguagem**, do framework e do **próprio projeto**. Um DIT de 5 pode ser natural num framework de GUI e excessivo num sistema de negócio, e um CBO alto pode ser esperado numa classe fachada. Os estudos empíricos mostram correlação das métricas com propensão a defeito, mas não um limiar que valha para qualquer sistema. Para usá-las de forma defensável: **comparar cada classe com a distribuição do próprio sistema** (percentis, outliers), **olhar os extremos** e tratar o número como um **indicador de onde ler primeiro**, não como sentença. A decisão de refatorar sai da **leitura do código**. Melhor ainda é ligar a métrica a uma **questão GQM** (por exemplo, "as classes com maior CBO são as que concentram mais defeitos?") e acompanhar a tendência entre versões.
