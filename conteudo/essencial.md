# O essencial para a prova

*Leia depois de estudar os resumos de cada aula. Aqui está o que **as listas do professor cobram repetidamente**: as definições "de slide" que viram alternativa de múltipla escolha, as contas que caem e as pegadinhas recorrentes. Cada item diz de qual aula vem.*

## 1. Definições que viram alternativa (decore a frase)

| Conceito | Frase da aula |
|---|---|
| Qualidade (IEEE 610) | grau em que atende **(1) aos requisitos especificados e (2) às expectativas e necessidades do cliente** (A2) |
| Garantia × controle | garantia = **preventiva** (define processo e critério **antes**); controle = **detectivo** (examina o que foi produzido) (A2) |
| Teste | atividade para **descobrir erros**, parte do desenvolvimento, que **não garante** encontrá-los (A2) |
| Verificação | cada **produto de trabalho** cumpre os **requisitos especificados** ("produto corretamente") (A3) |
| Validação | o software cumpre o **uso pretendido** no **ambiente desejado** ("produto correto") (A3) |
| Engano / defeito / erro / falha | ação humana / passo incorreto **no produto** / **diferença entre o valor computado e o correto** (estado) / **inabilidade de realizar a função** (saída) (A3) |
| RIP | **alcançar** o defeito → **infectar** o estado → **propagar** até a saída (A3, e de novo em A22 para matar mutantes) |
| Estática × dinâmica | estática **não executa** e serve para qualquer artefato (revisão); dinâmica **executa** (teste) (A3) |
| Atributo de qualidade | **quão bem** faz, não **o que** faz (A4) |
| Discrepância | **possível** defeito, que só vira defeito na **discriminação** (A4) |
| Medida / métrica / indicador | valor observado / regra com unidade / medida contra **critério de decisão** (A5) |
| Caso de teste | par **⟨entrada, resultado esperado⟩** (A6) |
| Oráculo | **mecanismo que decide** se a execução está correta (A6) |
| Critério de teste | **predicado** que o conjunto de testes deve satisfazer, do qual **derivam requisitos de teste** (A6) |
| Depuração | **busca e corrige** o defeito depois que o teste revela a falha; **consequência não previsível** do teste. Depuração **não é** teste (A6) |
| Dívida técnica | o que torna **a próxima mudança mais cara** do que precisaria ser. **Não é defeito**, não é escopo faltando (A9) |
| Principal × juros | custo de **arrumar agora** × **custo extra que cada mudança paga** enquanto não se arruma (A9) |
| Quality gate | **condição binária sobre uma medida**, com **limiar escolhido antes**, que decide se a mudança segue (A24) |
| Estável × capaz | previsível × **previsível e atende ao requisito** (A28) |

## 2. Listas de ordem (sempre caem)

- **Processo de inspeção:** **Planejamento → Detecção → Coleção → Discriminação → Retrabalho → Continuação.** Coleção = agrupar e eliminar repetidas. Discriminação = o moderador e o grupo decidem o que é defeito. Retrabalho = o autor corrige. Continuação = o moderador verifica.
- **Processo de teste:** **Planejamento → Projeto de casos → Execução → Análise.** Os critérios de saída são definidos no **planejamento**; avaliar a testabilidade e o ambiente fica no **projeto**; registrar incidentes, na **execução**.
- **Modelo V:** requisitos ↔ **aceitação**; projeto arquitetural ↔ **sistema**; **projeto detalhado ↔ integração**; implementação ↔ **unidade**.
- **Maven:** validate → compile → test → package → verify → install → deploy. Pedir uma fase roda **todas as anteriores**; um goal (`jacoco:check`) roda só ele.
- **Acoplamento (pior → melhor):** conteúdo → comum → **controle (flag)** → **marca (estrutura inteira)** → dados.
- **Coesão (pior → melhor):** **coincidental (Util)** → lógica → temporal → comunicacional → funcional.
- **JUnit 5:** `@BeforeAll` (1×, **static**) → `@BeforeEach` (antes de cada) → `@Test` → `@AfterEach` → `@AfterAll`. Com N testes, BeforeEach roda N vezes.
- **CMMI:** 0 Incompleto, 1 Inicial, **2 Gerenciado (por projeto)**, **3 Definido (padrão da organização)**, 4 Quantitativamente (estatística), 5 Otimização.
- **MPS.BR:** **G** (projetos + requisitos) → **F** (configuração, medição, GQ) → E → **D (V&V, projeto e construção, integração)** → C → **B (estatística)** → A.

## 3. Classificações que viram questão de "qual é?"

**Taxonomia de defeitos da inspeção (A4)**
- Contradiz **a fonte** (necessidades, domínio) → **fato incorreto**.
- Contradiz **outra parte do mesmo artefato** → **inconsistência**.
- Vago ("agradável", "rápido") → **ambiguidade**.
- Algo necessário que não está lá → **omissão**.
- Algo que não serve ao sistema (sala do servidor) → **informação estranha**.

**Segurança (A4, A27):** identidade verdadeira (MFA) → **autenticidade**; não pode negar depois (log assinado) → **não repúdio**; ações atribuídas a alguém → **responsabilidade**; só altera quem pode → **integridade**; não divulga → **confidencialidade**; acesso quando precisa → **disponibilidade**.

**Dublês (A12)**
| Se o dublê... | é |
|---|---|
| só preenche um parâmetro (`null`) | **dummy** |
| tem implementação simplificada (HashMap no lugar do banco) | **fake** |
| devolve valor fixo | **stub** |
| registra as chamadas (lista, contador) | **spy** |
| programa **e cobra** a interação (`verify`) | **mock** |
"Garantir que o e-mail **foi enviado**" pede **mock** (interação). "Preciso de um valor previsível" pede **stub**.

**Integração:** **top-down precisa de stubs** (as funções de base só entram no fim); **bottom-up precisa de drivers** (o sistema inteiro só existe no último passo); **big bang** só começa quando tudo está pronto e a falha pode estar em qualquer conexão.

**Testes de sistema:** rede cai e o pedido não duplica → **recuperação**; níveis reais de uso → **carga**; até quebrar → **stress**; vários ambientes → **disponibilização**. Aceitação no ambiente **do desenvolvedor** → **alfa**; **no cliente, sem o desenvolvedor** → **beta**. Superficial logo após o build, rejeita o build → **fumaça**; profundo, o que já funcionava → **regressão**.

**Quadrante de Fowler (A9)**
| | Imprudente | Prudente |
|---|---|---|
| **Deliberada** | "não temos tempo para projeto" (**sem defesa**) | "entregar agora, lidar depois" (**decisão de engenharia**) |
| **Inadvertida** | "o que é camada de serviço?" | "agora sabemos como deveria ser" (**saudável**) |

**Smells (A9):** uma mudança obriga a mexer em 7 classes → **Shotgun Surgery**; método que usa dados de outra classe → **Feature Envy**; teste depende de arquivo ou rede externos → **Mystery Guest**; asserção sobre `toString()` → **Sensitive Equality**; muitas asserções sem mensagem → **Assertion Roulette**.
**Knight Capital:** código morto da Power Peg = dívida de **código**; **flag com dois significados = dívida de projeto**; implantação manual sem conferência = dívida de **processo**.

**ISO/IEC 25010 (A27):** formato rejeitado por outro sistema → **compatibilidade/interoperabilidade**; testabilidade → **manutenibilidade**; segurança (dados) × **safety (pessoas e bens)**; cache → ganha **desempenho**, perde **corretude**. A norma define característica e subcaracterística; **a medida é escolha de quem aplica**.

## 4. Contas que caem

- **Complexidade ciclomática:** **V(G) = E − N + 2** = **decisões + 1**. Contam `if`, `else if`, `while`, `for`, cada `case`, cada `catch`, **`&&`, `||`** e `?:`. Não contam `else` e `default`. *A pegadinha clássica é esquecer o `||` dentro do `if`.*
- **JaCoCo × aula:** o JaCoCo conta **por condição** (cada `&&`/`||` vira desvio). No Jokenpo, a aula dá 4 e o JaCoCo dá 8.
- **LOC:** físicas (tudo) / sem brancos / **SLOC** (tira as linhas **só** de comentário; código + comentário fica) / **comandos** (sem a assinatura e as chaves). **Olhe a linha em branco no código impresso!**
- **DIT** = distância até a raiz (**raiz = 0**). **NOC** = filhas **diretas** (não conta netas).
- **Escala ordinal (severidade) não admite média.**
- **IMC no limite:** peso = IMC × altura² (25 × 2,00² = **100 kg**).
- **Tabela de decisão:** **2ⁿ** combinações antes da redução (4 condições = **16**). O **traço** marca uma condição que **não importa** naquela regra.
- **Semeadura:** **N = n × S / s**; restantes = N − n. (S = 20, s = 15, n = 30 → N = 40, **restam 10**.)
- **Escore de mutação** = mortos / (gerados − equivalentes). ROR gera **5 mutantes por operador relacional**.
- **Teste exaustivo:** dois `int` de 32 bits dão 2⁶⁴ ≈ 1,8 × 10¹⁹ combinações.
- **Relatório de análise:** 100 planejados e 78 executados → **22% não executados**. Executado não é o mesmo que aprovado.

## 5. Particionamento e valor limite (A18): as regras que a lista pede

| Condição | Válidas | Inválidas |
|---|---|---|
| intervalo (18 a 65) | 1 | **2** (abaixo e acima) |
| conjunto tratado diferente (pix/boleto/cartão) | **1 por valor** | 1 |
| lógica (tem @) | 1 | 1 |
- **Válidas se acumulam** num caso; **cada inválida vai sozinha** (por causa do **mascaramento**).
- **Valor limite (1..100):** **0, 1, 100, 101**. Procura `>` no lugar de `>=`.
- **Particione também a saída**, senão "o teste acerta a validação e erra a regra de negócio".
- O funcional **não vê a implementação** (o buraco entre 18,6 e 18,7): isso é trabalho do estrutural.

## 6. Critérios estruturais (A20–21)

- **Todas-arestas ⊃ todos-nós.** No Jokenpo falta a aresta (3,10) = **empate `jogar(1,1)`**.
- **Condições:** cada condição V e F. Com `|` (sem curto-circuito), (V,F) e (F,V) satisfazem **condições, mas não decisões**.
- **Laços:** 0, 1, mais de 1, e **max−1, max, max+1**.
- **Todos-caminhos** não se satisfaz com laço (os caminhos são infinitos).
- **Caminho básico:** V(G) caminhos, cada um com uma aresta nova, trocando uma decisão por vez.
- **Fluxo de dados:** **c-uso no nó**, **p-uso nas arestas** de saída da decisão. `x = x + 1` = **uso, depois definição**. **100% de branches não garante todos-usos.**
- **Linha é frágil** (muda com a formatação). **Teste sem assert dá a mesma cobertura**, teste que falha também conta e é preciso rodar com `clean`. **Requisito não executável**: por isso não há promessa de 100%.

## 7. Cobertura × mutação × gates (A22–24): a ideia mais repetida no fim do curso

- ***Cobertura diz o que executou; escore diz o que os testes conferem.*** Testes sem asserção dão **100% de branches e 0% de escore**.
- Mutante vivo = **falta caso de teste** (geralmente de **fronteira**: `>` vs `>=`) **ou** é **equivalente** (indecidível, analisado à mão).
- **Gate de cobertura (JaCoCo)** + **gate de mutação (PIT `mutationThreshold`)**: *dois gates que medem coisas diferentes fecham mais brechas que um*. **Goodhart:** *quando a medida vira meta, deixa de ser boa medida.*
- **Sem proteção de branch, o pipeline vermelho é só um aviso.** O **runner** é a VM nova de cada job. O **passo barato vem primeiro** (Checkstyle).
- O **SonarQube não roda testes**: ele lê o relatório do JaCoCo (sem `mvn test`, a cobertura é 0). O gate vale **só para o código novo** (a dívida antiga não barra, mas não pode crescer).
- **Entrega contínua:** versão pronta e **uma pessoa decide**. **Implantação contínua:** vai para produção **sem intervenção**.

## 8. Java e Mockito: os "o que imprime?"

- `new String("a") == new String("a")` → **false**; `.equals` → **true**. Literais iguais com `==` dão true **por coincidência** (pool), que é o defeito da PR 5, pego pelo **Sonar (confiabilidade C, S4973)**.
- `double m = 5 / 2;` → **2.0**.
- `assertEquals(esperado, obtido)`: trocar a ordem **só inverte a mensagem**.
- `assertThrows(E.class, () -> ...)`: a lambda **adia a execução**.
- Exceção verificada no método testado → **`throws Exception`** no teste.
- Teste em `src/test/java/<mesmo pacote>` → acesso aos membros **não privados**.
- **Mock sem `when`:** `null`, `0` e **`false`** (`isEmpty()` = false!). `thenReturn(1, 2)` → 1, 2, **2, 2...** `get(1)` sem programação → **null**.
- `verify(m).metodo()` = **exatamente 1 vez**. Use `atLeast`, `never` ou `times(n)` para outras quantidades.
- **Valor → `assertEquals`; chamada → `verify`.** `@InjectMocks` monta o objeto sob teste com os `@Mock`.
- **Testabilidade:** **dependência pelo construtor** aumenta; `new` interno, singleton, `Random` e `LocalTime.now()` escondidos diminuem. **Não mocke o que não escreveu** (use um wrapper). **Sete mocks** indicam um problema de projeto.

## 9. Selenium (A19)

**Grid** distribui a execução; desde a 4.6, `new ChromeDriver()` basta (Selenium Manager). `findElement` **lança exceção** e `findElements` devolve **lista vazia**. O localizador mais frágil é o **XPath absoluto**. **`Thread.sleep` é sempre errado**: use **espera explícita**, e **não misture** implícita com explícita. **Page Object:** localizadores numa classe, **asserção no teste**. Use `@BeforeEach` com navegador novo e `quit()` no `@AfterEach`. Ponta a ponta **só nos fluxos que pagam a conta**. Campo vazio pode ser **barrado pelo navegador** (HTML5).

## 10. As frases que respondem as discursivas

- "Todo software não trivial em produção tem defeitos conhecidos": **que defeitos, onde, com que frequência e com que impacto?** Qualidade **se gerencia**, com **medidas**.
- "Teste só mostra a presença de falhas, nunca a ausência" (Dijkstra). 200 testes passando: o software é bom **ou o teste é fraco**? Use critérios.
- "Nenhuma das falhas (Therac, Ariane, Knight) foi algoritmo difícil": foi **processo**.
- "Todo dublê é uma suposição sobre a dependência" (exemplo da cotação 0,2 × 5, encontrado pelo **teste de integração**).
- "Teste que só verifica interação vira espelho da implementação e quebra na refatoração."
- "Teste em que ninguém confia não é teste, é ruído" (flaky: espera explícita e isolamento). A suíte de 40 minutos é um **sorvete** e precisa descer a pirâmide.
- "Gerenciar dívida não é zerar: priorize a que está **no caminho**." Para convencer o gestor, fale em **prazo e risco** ("leva 3 dias hoje, levaria 1 se arrumássemos X, que custa 5").
- "Código difícil de testar é código difícil de mudar: é dívida técnica."
- "O nível de maturidade avalia o **processo**, não o **produto**." Validação, aceitação e requisitos verificáveis continuam com quem contrata.
- "Se toda característica ficou Alta, nenhuma decisão foi tomada." As características **competem**, e a justificativa **cita o sistema e a consequência da falha**.
- "Escrever o cenário em Gherkin não torna o teste um teste de aceitação": o que o torna de aceitação é o **critério do cliente**.
