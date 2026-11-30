# Aulas 22 e 23 — Teste Baseado em Defeitos (Mutação)
slides: 16_Aulas22_23_Teste_Baseado_em_Defeitos.pdf
lista:

## Resumo

*Esta aula não tem lista própria no Moodle. Os exercícios abaixo são os dos próprios slides, que o professor resolveu em aula, e caem no mesmo estilo da prova. O tema também aparece na lista de CI/CD (PIT).*

**De onde vem o requisito de teste:** no **funcional**, da especificação; no **estrutural**, do código; no **baseado em defeitos**, **dos defeitos que programadores costumam cometer**. A pergunta passa a ser: *que defeito os meus testes pegariam?*
- Gancho da aula: os 8 testes do Jokenpo dão 100% de linhas e branches. **Se apagarmos todos os `assertEquals`, a cobertura não cai.** E se alguém escreveu `jogador1 >= 0` no lugar de `> 0`, nenhum dos 8 testes pega.

Dois critérios: **semeadura de defeitos** e **teste de mutação**.

### Semeadura de defeitos
Alguém insere **S** defeitos artificiais conhecidos, e quem testa não sabe quantos são nem onde estão. Os testes encontram **s** semeados e **n** reais.
- Hipótese: **s / S = n / N** → **N = n × S / s** (defeitos reais estimados). **Restantes = N − n.**
- Exemplo: S = 10, s = 8, n = 24 → N = 24 × 10 / 8 = **30**, e restam **6**.

| | Semeados | Reais |
|---|---|---|
| No programa | S = 10 (conhecido) | N = ? (desconhecido) |
| Encontrados pelos testes | s = 8 | n = 24 |

s / S = 8 / 10 = 80% dos semeados. Se os testes acharam 80% dos reais também, N = 24 / 0,8 = 30, e ainda há 30 − 24 = 6 no código.

- **A hipótese:** semeados e reais precisam ter **a mesma chance de serem encontrados**. Semeado fácil demais faz s/S ficar alto e N ficar baixo (subestima); semeado difícil demais faz o contrário.
- **n = 0 não significa zero defeitos**: os testes não detectaram, o que é diferente de não existir. (Dijkstra de novo.) Se s = 0, a conta nem existe.
- Limites: depende de semeados parecidos com os reais, é imprecisa com poucos reais, semear à mão é caro (e é preciso remover depois) e vários defeitos na mesma versão interferem uns nos outros. **A mutação automatiza a ideia: um defeito por versão, gerado por regra.**

### Teste de mutação: "o teste dos testes"
Inserir defeitos artificiais (**mutantes**, cada um com **uma única alteração sintática**) para **avaliar os testes**. O conjunto é eficaz quando, para cada mutante, **ao menos um caso falha**.
- **Hipóteses:** **programador competente** (o programa está correto ou difere do correto por defeitos simples) e **efeito de acoplamento** (testes que revelam defeitos simples também revelam os complexos). Por isso cada mutante tem uma alteração só.

**Passos**
1. Rodar o original P com os testes. **Tudo precisa passar** (se algo falha, é defeito real: corrija antes).
2. **Gerar os mutantes** com **operadores de mutação** (regras sintáticas).
3. **Executar** cada mutante contra os testes. **Morto** = algum teste falha (o resultado difere do original). **Vivo** = todos passam.
4. **Analisar os vivos.** É equivalente? Se não for, **falta caso de teste**. Se for, ele sai da conta.

**Para matar um mutante (é o RIP de novo):** **alcançar** (executar o comando mutado), **infectar** (o estado difere logo depois) e **propagar** (a diferença chega à saída **e a asserção confere essa saída**). Exemplo: `jogar(-2, 4)` alcança e infecta o mutante `jogador1 != 0`, mas `jogador2 = 4` impede a propagação. *Cobrir uma condição não é o mesmo que testá-la.*

**Mutante equivalente:** produz **a mesma saída que o original para toda entrada**. Nenhum teste o mata. **A equivalência é indecidível**, então uma pessoa precisa analisar cada vivo, e esse é **o maior custo humano** da técnica.

**Escore de mutação = mortos / (gerados − equivalentes)**, de 0 a 1. Escore 1 significa que os testes matam todo mutante não equivalente. **Escore 100% NÃO significa programa correto.**

**Operadores**
| Sigla | O que faz | Exemplo |
|---|---|---|
| **AOR** | troca operador **aritmético** | `-` vira `+` |
| **ROR** | troca operador **relacional** (6: `< <= > >= == !=`); cada ocorrência gera **5** mutantes | `> 0` vira `>= 0` |
| **COR** | troca operador **lógico** | <code>&amp;&amp;</code> vira <code>&#124;&#124;</code> |
| **SDL** | **apaga** um comando | `retorno = 1;` some |
| **SVR** | troca uma variável por outra do mesmo tipo | `jogador1 != retorno` |
| AMC / IOD / PCI (OO) | muda o modificador de acesso / apaga o método sobrescrito / insere cast | `private` vira `public` |

ROR no Jokenpo inteiro: 7 operadores relacionais × 5 = **35 mutantes**. Só a linha 02 dá 4 × 5 = **20**.

| Linha | Operadores relacionais | Mutantes |
|---|---|---|
| 02 | `>`, `<=`, `>` e `<=` | 4 × 5 = 20 |
| 03 | `!=` | 1 × 5 = 5 |
| 04 | `==` e `==` | 2 × 5 = 10 |
| **Total** | 7 ocorrências | **35** |

#### Exercício da aula: ROR em `jogador1 > 0` (linha 02), contra os 8 testes de condições

| Mutante | Resultado | Morto por |
|---|---|---|
| `jogador1 < 0` | morto | (1, 3), (3, 1), (1, 1) e (1, 2) |
| `jogador1 <= 0` | morto | os mesmos quatro |
| `jogador1 >= 0` | **vivo** | nenhum |
| `jogador1 == 0` | morto | os mesmos quatro |
| `jogador1 != 0` | **vivo** | nenhum |

*Três mortos e dois vivos.* Os vivos não são equivalentes, então faltam testes:

| Mutante | Teste novo | Original | Mutante |
|---|---|---|---|
| `jogador1 >= 0` | `jogar(0, 1)` | −1 | 1 |
| `jogador1 != 0` | `jogar(-1, 1)` | −1 | 2 |

**Contas de escore**

| Situação | Gerados | Mortos | Equiv. | Escore |
|---|---|---|---|---|
| ROR em `jogador1 > 0`, oito testes | 5 | 3 | 0 | 60% |
| O mesmo, mais (0, 1) e (−1, 1) | 5 | 5 | 0 | 100% |
| ROR na linha 02 inteira, oito testes | 20 | 17 | 0 | 85% |
| Linha 02, mais (0, 1), (−1, 1) e (1, 0) | 20 | 20 | 0 | 100% |


**Custo e redução:** cada mutante roda a suíte, e um sistema pode ter dezenas de milhares. Para reduzir: **mutação seletiva** (poucos operadores), **amostragem**, rodar **só os testes que executam a linha mutada** e parar no primeiro que falha (o PIT faz isso) e restringir às classes importantes. **No Google**, os mutantes vivos aparecem como comentário na revisão de código, **só nas linhas alteradas**.

**PIT (pitest.org):** muta o **bytecode** (sem recompilar), mede a cobertura antes e roda só os testes que cobrem cada linha mutada. Precisa do `pitest-junit5-plugin` para enxergar o JUnit 5. Roda com `mvn clean test-compile org.pitest:pitest-maven:mutationCoverage`, fora da fase `test`, e gera `target/pit-reports/index.html`.
- Mutadores padrão do PIT:

| Mutador | O que faz | Operador clássico |
|---|---|---|
| CONDITIONALS_BOUNDARY | `<` vira `<=`, `>` vira `>=`, e o contrário | ROR, na fronteira |
| NEGATE_CONDITIONALS | `==` vira `!=`, `<` vira `>=`, e assim por diante | ROR |
| MATH | `+` vira `-`, `*` vira `/`, e outros | AOR |
| INCREMENTS | `i++` vira `i--` | AOR |
| INVERT_NEGS | `-x` vira `x` | troca de sinal |
| VOID_METHOD_CALLS | apaga a chamada de um método void | SDL |
| Retornos | troca o valor devolvido por 0, false, true, vazio ou null | sem par clássico |
- **Mutation Coverage** considera **todos** os mutantes gerados; **Test Strength** considera só os mutantes **executados por algum teste**.
- **Cuidados:** só roda com todos os testes passando; mutante em **laço infinito** estoura o tempo e **conta como morto**; mutante em linha **não executada** conta como não morto (falta cobertura, não asserção); um **teste instável mata mutante por acaso**; o **escore só se compara com o mesmo conjunto de mutadores** (DEFAULTS 83%, STRONGER 85%, ALL 90% com os mesmos testes).

**Cobertura × escore no Jokenpo**
| Testes | Branches (JaCoCo) | Escore (PIT) |
|---|---|---|
| 3 testes | 64% | 79% |
| 4 (com empate) | 71% | 79% |
| 8 (condições) | **100%** | 86% |
| 8 **sem asserção** | **100%** | **0%** |
| 10 (+ (0,1) e (1,0)) | 100% | **100%** |

***Cobertura diz o que executou. Escore diz o que os testes conferem.***

**Entrega 2:** ≥ 80% de escore (Mutation Coverage, mutadores padrão) nas mesmas classes de todas-arestas. **Nenhum mutante sai da conta**, e a folga até 100% é para os equivalentes.

## Lista

### E1 (exercício do slide)
Foram semeados 20 defeitos. Os testes acharam 15 deles e mais 30 defeitos reais. Quantos defeitos reais ainda estão no código?
>>>
s/S = 15/20 = 75%. N = n × S / s = 30 × 20 / 15 = **40** reais estimados. Ainda no código: 40 − 30 = **10**. A estimativa só vale o que vale a hipótese de que semeados e reais são igualmente fáceis de achar.

### E2 (exercício do slide)
Os testes acharam 18 dos 20 semeados e nenhum defeito real. O software está livre de defeitos?
>>>
**Não.** A conta dá N = 0 × 20 / 18 = 0, mas o zero só diz que **os testes não detectaram** defeito real, não que ele não existe. O teste mostra a presença de defeitos, nunca a ausência. Além disso, com poucos (ou nenhum) reais encontrados, a estimativa é muito imprecisa.

### E3 (exercício do slide)
ROR em `jogador1 > 0` (linha 02 do Jokenpo). Os 8 testes são (1,3)→2, (3,1)→1, (1,1)→0, (4,1)→−1, (−2,4)→−1, (1,−2)→−1, (1,4)→−1, (1,2)→1. Para cada mutante (`jogador1 < 0`, `<= 0`, `>= 0`, `== 0`, `!= 0`), diga se ele morre e por qual teste. Depois escreva os testes que matam os vivos.
>>>
| Mutante | Resultado | Morto por |
|---|---|---|
| `jogador1 < 0` | morto | (1,3), (3,1), (1,1), (1,2) |
| `jogador1 <= 0` | morto | os mesmos quatro |
| `jogador1 >= 0` | **vivo** | — |
| `jogador1 == 0` | morto | os mesmos quatro |
| `jogador1 != 0` | **vivo** | — |

Escore 3/5 = 60%. Para matar os vivos: **`jogar(0, 1)`** (original −1, mutante `>= 0` devolve 1) e **`jogar(-1, 1)`** (original −1, mutante `!= 0` devolve 2). Com eles, 5/5 = 100%.
Por que `jogar(-2, 4)` não mata `!= 0`? Ele **alcança** e **infecta** (−2 != 0 é V, enquanto no original −2 > 0 é F), mas `jogador2 = 4` torna a decisão falsa de qualquer jeito, e a diferença **não se propaga**.

### E4 (exercício do slide)
```java
public boolean aprovado(double media, double frequencia) {
    return media >= 5.0 && frequencia >= 0.75;
}
@Test void boaNotaBoaFrequencia() { assertTrue(a.aprovado(7.0, 0.9)); }
@Test void notaBaixa()            { assertFalse(a.aprovado(3.0, 0.9)); }
@Test void frequenciaBaixa()      { assertFalse(a.aprovado(7.0, 0.5)); }
```
Gere os mutantes ROR das duas condições, diga quais os três testes matam, calcule o escore e acrescente testes até chegar a 100%.
>>>
| Mutante | Morto por |
|---|---|
| `media > 5.0` | **vivo** |
| `media < 5.0` | boaNota e notaBaixa |
| `media <= 5.0` | boaNota e notaBaixa |
| `media == 5.0` | boaNota |
| `media != 5.0` | notaBaixa |
| `frequencia > 0.75` | **vivo** |
| `frequencia < 0.75` | boaNota e frequenciaBaixa |
| `frequencia <= 0.75` | boaNota e frequenciaBaixa |
| `frequencia == 0.75` | boaNota |
| `frequencia != 0.75` | frequenciaBaixa |

10 mutantes, 8 mortos: **80%**. Os dois vivos são de **fronteira**. Para matá-los: **`aprovado(5.0, 0.9)` → true** (o mutante `> 5.0` dá false) e **`aprovado(7.0, 0.75)` → true** (o mutante `> 0.75` dá false). Escore **100%**. É a análise do valor limite aparecendo de novo.

### E5 (exercício do slide)
```java
public double precoFinal(double preco, int quantidade) {
    double total = preco * quantidade;
    if (quantidade >= 10)
        total = total - total * 0.1;
    return total;
}
@Test void semDesconto() { assertEquals(20.0,  p.precoFinal(10.0, 2),  0.001); }
@Test void comDesconto() { assertEquals(180.0, p.precoFinal(10.0, 20), 0.001); }
```
Que mutantes os mutadores padrão do PIT geram? Quais os dois testes matam? Que teste falta?
>>>
| Onde | Mutante | Resultado |
|---|---|---|
| `preco * quantidade` | `*` vira `/` | morto pelos dois |
| `quantidade >= 10` | `>=` vira `>` (boundary) | **vivo** |
| `quantidade >= 10` | `>=` vira `<` (negate) | morto pelos dois |
| `total - total * 0.1` | `-` vira `+` | morto por comDesconto |
| `total * 0.1` | `*` vira `/` | morto por comDesconto |
| `return total` | devolve 0.0 | morto pelos dois |

5 de 6. Falta **`precoFinal(10.0, 10)` esperando 90.0**: com `>`, o mutante não dá desconto e devolve 100.

### E6 (exercício do slide)
O PIT diz 94%, e o único mutante vivo é equivalente. Qual é o escore de mutação? E: um colega diz que o projeto dele tem 95% de escore e o de vocês 80%. O dele está mais bem testado?
>>>
O **Mutation Coverage** do PIT não desconta os equivalentes, porque ele não sabe quais são. Se o único vivo é equivalente, **escore = mortos / (gerados − equivalentes) = 100%**: os testes matam todos os mutantes que podiam ser mortos.
Quanto ao colega: **não dá para comparar** assim. O escore só se compara com o **mesmo conjunto de operadores/mutadores** (DEFAULTS, STRONGER e ALL dão números diferentes para os mesmos testes), no mesmo código e com o mesmo tratamento dos equivalentes. Um projeto com código mais simples, ou com menos mutadores, tem escore mais alto com testes piores. E escore 100% não significa programa correto.
