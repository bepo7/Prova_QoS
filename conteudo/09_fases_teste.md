# Aulas 12 a 14 — Fases de Teste
slides: 11_Aulas12_14_Fases_de_Teste.pdf
lista: 09_lista_aula12_14_fases_teste.pdf

## Resumo

A pergunta destas aulas: **o que eu ponho sob teste de cada vez?** Testar tudo de uma vez é caro e pouco informativo, porque quando a falha aparece o suspeito é o sistema todo. Cada fase procura um tipo de defeito que a anterior não enxerga. Quanto mais tarde o defeito é encontrado, **mais caro** é corrigi-lo.

| Fase | Alvo | Quem faz | Defeito típico |
|---|---|---|---|
| **Unidade** | método/classe isolados | quem escreveu o código | lógica interna, condição de contorno |
| **Integração** | comunicação entre unidades | equipe de desenvolvimento | interface, contrato, dado que se perde |
| **Sistema** | sistema inteiro, ambiente próximo do real | equipe de teste | requisito não atendido, desempenho, segurança |
| **Aceitação** | sistema × critério do cliente | usuário/cliente | "faz o especificado, mas não o que era preciso" |
| **Reteste** | o que já funcionava | automação, a cada build | efeito colateral de uma mudança |

### Aula 12: Teste de unidade
- A **menor parte** que pode ser exercitada separadamente, **isolada** das outras. Na programação estruturada é a função; em OO, o método (e por extensão a classe).
- **Se o teste precisa de banco, rede ou tela, já não é teste de unidade.**
- Duas peças: o **driver** **chama a unidade, fornece a entrada e confere a saída** (hoje é a **classe de teste** JUnit; antes era um `main` escrito à mão). Os **dublês** **ocupam o lugar das dependências** e devolvem o que o teste combinou.

**Dublês de teste (Meszaros, 2007)**
| Dublê | O que faz | Quando usar | Exemplo |
|---|---|---|---|
| **Dummy** | só **preenche um parâmetro**, nunca é usado | a assinatura exige, o código não usa | `Cotacao cotacao = null;` |
| **Fake** | **implementação de verdade, simplificada** | a dependência é infraestrutura (banco, arquivo) | `EstoqueEmMemoria` com `HashMap` |
| **Stub** | **devolve resposta fixa/combinada** | preciso de um retorno previsível | `CotacaoFixa` → `return 5.0` |
| **Spy** | **registra as chamadas** recebidas | preciso saber **se a chamada aconteceu** | `EmailSpy` com `enviados++` |
| **Mock** | age como stub **e cobra as interações esperadas** | **o comportamento esperado é a própria interação** | `mock()` + `when` + `verify` |

**Verificar estado × verificar interação**
- **Estado:** *qual foi o resultado?* → `assertEquals(500000.0, valorTotal)`.
- **Interação:** *a chamada certa foi feita?* → `verify(email).enviar("ana@ufrj.br", "Pedido confirmado")`.
- **Cuidado:** o teste que **só** verifica interação vira **espelho da implementação** e **quebra na refatoração**.

**Unidade:** é rápida, fácil de controlar e de escrever, e **aponta o lugar do defeito**. Mas **não é real**: alguns defeitos não aparecem, e o excesso de dublês afasta o teste da produção. **Todo dublê é uma suposição sobre a dependência, e a suposição pode estar errada.**

### Aula 13: Teste de integração
Verifica se unidades testadas individualmente **se comunicam como esperado**. Procura defeito **na interface**: dado que se perde, efeito inesperado de uma unidade sobre outra, suposições diferentes sobre **formato, ordem, unidade de medida ou nulo**. *O defeito de integração mora no encontro, não dentro de nenhuma das unidades.*
- **Exemplo da cotação:** `Pedido` supõe a cotação em reais por dólar, e `Cotacao` devolve dólares por real (0,2 em vez de 5). As duas passam nos próprios testes de unidade, cada uma com seu dublê, mas **juntas erram por um fator de 25**.

**Abordagens de integração**
| Abordagem | Precisa de | Começa a testar | Custa caro quando |
|---|---|---|---|
| **Big bang** | nada | quando **tudo** está pronto | a falha aparece e **a causa pode estar em qualquer conexão** |
| **Top-down** (desce a hierarquia de controle) | **stubs** | cedo, pelo topo | as **funções de base só entram no fim** |
| **Bottom-up** (sobe a partir da base) | **drivers** | cedo, pela base | o **sistema inteiro só existe no último passo** |
| **Sanduíche** | stubs **e** drivers | cedo, pelas duas pontas | é preciso manter os dois lados |
- Big bang: todas testadas de uma vez, cabe em sistema pequeno, economiza tempo. Mas atrasa o início do teste e torna a falha difícil de localizar.
- Top-down: exercita cedo as **funções de controle principais** e facilita localizar o defeito.
- Bottom-up: casos de teste mais fáceis de projetar, sem stub. Escrever driver costuma ser mais simples que escrever stub.
- Incremental: troca tempo de preparação por facilidade de localizar o defeito, porque quem falha quase sempre é o que acabou de entrar.

### Aula 14: Sistema, aceitação, regressão e fumaça
**Teste de sistema:** exercita **o sistema inteiro** para ver se atende **ao que foi especificado**, em condições próximas às reais. É a primeira fase em que o objeto testado é o mesmo que o usuário recebe. Cobre o **funcional** e o **não funcional** (ISO 25010).
| Tipo | Pergunta | Exemplo |
|---|---|---|
| Funcional | faz o que foi especificado? | pedido aparece no histórico |
| **Recuperação** | **volta depois de falhar?** (tempo de volta e o que se perdeu) | a rede cai no pagamento e o pedido não duplica |
| **Segurança** | quem não pode, consegue? | trocar o id na URL e ver o pedido de outro |
| **Desempenho** | aguenta a carga? **Carga:** níveis e combinações **reais** de uso. **Stress:** aumenta **até a ruptura**, para ver **como** quebra | 500 pedidos/min no Natal |
| **Disponibilização** (configuração) | funciona no ambiente do cliente? | Android antigo, navegador do escritório |

O teste de sistema é o mais realista, mas é lento, difícil de escrever e **quebradiço**.
- **Teste quebradiço (flaky):** passa e falha **sem o código mudar**. Causas: espera por tempo fixo, ordem de execução, dado compartilhado, rede. O custo real é a equipe **aprender a ignorar a falha**, e a suíte perde a função de porta de qualidade no CI. *Teste em que ninguém confia não é teste, é ruído.*

**Pirâmide de teste (Cohn, 2009; Fowler, 2012):** **muitos testes de unidade na base e poucos de sistema no topo.** Subir na pirâmide traz mais realismo, mas também mais custo, lentidão e fragilidade. O **sorvete** (anti-padrão) tem muitos testes de sistema e poucos de unidade: a suíte demora horas, a falha não diz onde está e o teste quebra sozinho. Acontece quando os testes são escritos depois, por fora, pela interface.

**Teste de aceitação:** foco nos **requisitos do cliente**. *O sistema pergunta se o software faz o que foi especificado; a aceitação pergunta se era isso que o cliente queria.*
| | **Alfa** | **Beta** |
|---|---|---|
| Onde | ambiente do **desenvolvedor** | ambiente do **cliente** |
| Quem usa | grupo restrito de usuários finais | usuários finais reais |
| Quem observa | o desenvolvedor, ao vivo | **ninguém**: o usuário relata depois |
- **UAT (User Acceptance Testing, teste de aceitação do usuário):** o usuário final confirma que o software atende aos requisitos de negócio. **Não é caça a defeito, é confirmação de que serve.** Ocorre depois do teste de sistema.
- **Critério como cenário (BDD/Gherkin; BDD = Behavior-Driven Development, desenvolvimento orientado a comportamento):** *Dado* ... *Quando* ... *Então* .... É legível por quem não programa. **BDD é uma abordagem de desenvolvimento, não uma fase.** *Escrever o cenário em Gherkin não torna o teste um teste de aceitação* (Cucumber liga o cenário ao código).

**Regressão:** dá confiança de que **a mudança não prejudicou o que já funcionava**. É disparada por correção, nova funcionalidade, refatoração, atualização de biblioteca, mudança de ambiente ou novo módulo. *A mudança é local, o risco não é.*
| Estratégia | Vantagem | Desvantagem |
|---|---|---|
| Retestar tudo | cobertura completa, simplicidade | custo elevado, ineficiente |
| Reteste seletivo | eficiência, foco | complexidade, risco de deixar algo de fora |
Como escolher o subconjunto: por **impacto** (o que o código alterado alcança direta ou indiretamente), por **cobertura** (testes que exercitam as linhas alteradas) e por **histórico** (testes que já falharam nessa área). Com CI e suíte rápida, rodar tudo costuma sair mais barato. *A pergunta é quanto risco você aceita não testar.*

**Fumaça × regressão**
| | Fumaça | Regressão |
|---|---|---|
| Quando | **logo após cada build** | após mudança, antes da entrega |
| Profundidade | **superficial**, só o caminho principal | profunda, tudo o que já funcionava |
| Duração | minutos | minutos a horas |
| Se falhar | **o build é rejeitado** | a mudança volta para correção |

**Ferramentas por fase:** unidade (JUnit, Mockito), integração (JUnit, REST-assured, Postman), sistema (Selenium, JMeter, Locust), aceitação (Cucumber), reteste (pipeline de CI).

## Lista

### Q1
Pelo critério da aula, qual dos testes abaixo NÃO é teste de unidade?

(a) Um teste que usa um stub de Cotacao para testar Pedido.realizarPedido.
(b) Um teste que grava um pedido no banco de dados de homologação e o lê de volta.
(c) Um teste que verifica que o construtor de Produto rejeita preço negativo.
(d) Um teste que usa um fake de Estoque em memória.
(e) Um teste que chama calcularDesconto com valores fixos e confere o retorno.
>>>
**(b).** Precisa de um banco real, então já é integração. Os dublês (stub, fake) mantêm o isolamento nas outras alternativas.

### Q2
No teste de unidade, qual é o papel do driver e o dos dublês?

(a) O driver ocupa o lugar das dependências, e os dublês chamam a unidade sob teste.
(b) O driver chama a unidade, fornece a entrada e confere a saída, e os dublês ocupam o lugar das dependências, devolvendo o que o teste combinou.
(c) O driver só existe no teste de sistema.
(d) O driver é o banco de dados de teste, e os dublês são os dados.
(e) Driver e dublê são o mesmo papel, com nomes diferentes no JUnit 4 e no JUnit 5.
>>>
**(b).**

### Q3
```java
// A
class RelogioFixo implements Relogio {
    public int hora() { return 10; }
}
// B
class RepositorioEmMemoria implements Repositorio {
    private Map<String, Aluno> dados = new HashMap<>();
    public void salvar(Aluno a) { dados.put(a.getDre(), a); }
    public Aluno buscar(String dre) { return dados.get(dre); }
}
// C
class NotificadorSpy implements Notificador {
    List<String> enviadas = new ArrayList<>();
    public void notificar(String msg) { enviadas.add(msg); }
}
```
Pela classificação de Meszaros vista em aula, A, B e C são, respectivamente:

(a) dummy, fake e spy. (b) mock, fake e stub. (c) stub, mock e dummy. (d) stub, fake e spy. (e) fake, stub e mock.
>>>
**(d) stub, fake e spy.** A devolve uma resposta fixa (stub). B tem implementação real simplificada (fake). C registra as chamadas (spy).

### Q4
Uma classe exige um objeto Logger no construtor, mas o método sob teste nunca o usa. O teste passa null nessa posição. Que dublê é esse?

(a) Spy. (b) Fake. (c) Mock. (d) Stub. (e) Dummy.
>>>
**(e) Dummy.**

### Q5
O teste precisa garantir que o e-mail de confirmação foi enviado ao fechar o pedido. Que dublê do serviço de e-mail é o mais adequado?

(a) Dummy, porque o serviço de e-mail não importa ao teste.
(b) Stub, porque devolve uma resposta combinada.
(c) Nenhum: o teste deve usar o servidor de e-mail real.
(d) Fake, porque o e-mail precisa de uma implementação simplificada.
(e) Mock, porque o que se quer verificar é a interação, a chamada ter acontecido.
>>>
**(e) Mock.** Um spy também serviria para registrar, mas, pela tabela da aula, quando "o comportamento esperado é a própria interação", o dublê é o mock.

### Q6
Qual abordagem de integração exige stubs, porque integra as unidades descendo a hierarquia de controle?

(a) Top-down. (b) Big bang. (c) Reteste seletivo. (d) Bottom-up. (e) Teste de fumaça.
>>>
**(a) Top-down.**

### Q7
Qual é a principal desvantagem da integração big bang, segundo a aula?

(a) Só serve para sistemas grandes.
(b) Exige escrever muitos drivers.
(c) Exige escrever muitos stubs.
(d) As funções de base só são testadas no fim.
(e) O teste só começa quando tudo está pronto, e quando a falha aparece a causa pode estar em qualquer conexão.
>>>
**(e).** A (d) é a desvantagem do top-down.

### Q8
Qual afirmação distingue corretamente teste de sistema e teste de aceitação?

(a) O teste de sistema exige BDD, e o de aceitação não.
(b) O teste de sistema é feito pelo cliente, e o de aceitação, pela equipe de teste.
(c) O teste de aceitação só verifica requisitos não funcionais.
(d) O teste de sistema pergunta se o software faz o que foi especificado, e o de aceitação pergunta se era isso que o cliente queria.
(e) Os dois são a mesma fase, com nomes diferentes.
>>>
**(d).** É a mesma ideia de verificação × validação.

### Q9
Um teste de aceitação é executado no ambiente do cliente, pelo usuário final, sem o desenvolvedor por perto, e o usuário relata depois o que encontrou. Que teste é esse?

(a) Teste de carga. (b) Teste de fumaça. (c) Teste alfa. (d) Teste de integração. (e) Teste beta.
>>>
**(e) Beta.**

### Q10
Qual é a diferença entre teste de carga e teste de stress?

(a) O teste de stress é feito antes do teste de unidade.
(b) Não há diferença: são nomes do mesmo teste de desempenho.
(c) O teste de carga mede usabilidade, e o de stress mede segurança.
(d) O teste de carga é manual, e o de stress é automatizado.
(e) O teste de carga examina o sistema em níveis e combinações de uso reais, e o de stress aumenta a carga até o ponto de ruptura, para ver como o sistema quebra.
>>>
**(e).**

### Q11
A rede cai no meio do pagamento, e o teste confere se o pedido não fica duplicado e em quanto tempo o sistema volta a operar. Que tipo de teste de sistema é esse?

(a) Teste de segurança. (b) Teste de aceitação do usuário. (c) Teste de disponibilização. (d) Teste de recuperação. (e) Teste de stress.
>>>
**(d) Recuperação.**

### Q12
Qual descrição corresponde ao teste de fumaça?

(a) Teste profundo, que verifica tudo o que já funcionava antes de uma mudança.
(b) Teste feito pelo usuário final no ambiente dele.
(c) Teste de integração feito com todas as unidades ao mesmo tempo.
(d) Teste superficial, aplicado logo depois de gerar um build, que verifica se as funcionalidades principais respondem e rejeita o build se falhar.
(e) Teste que aumenta a carga até o sistema quebrar.
>>>
**(d).** A (a) é regressão, a (b) é beta, a (c) é big bang e a (e) é stress.

### Q13
Sobre a pirâmide de teste, é correto afirmar:

(a) Ela define a ordem em que os testes devem ser executados.
(b) A forma de sorvete, com muitos testes de sistema, é a forma recomendada.
(c) Ela recomenda muitos testes de unidade na base e poucos de sistema no topo, e subir na pirâmide significa mais realismo, mais custo, mais lentidão e mais fragilidade.
(d) Ela só se aplica a sistemas sem interface gráfica.
(e) Ela recomenda muitos testes de sistema na base e poucos de unidade no topo.
>>>
**(c).**

### Q14
Explique a diferença entre verificar estado e verificar interação, com um exemplo de cada. Por que a aula alerta contra testes que só verificam interação?
>>>
- **Verificar estado:** o teste pergunta **qual foi o resultado**, olhando o valor devolvido ou o estado final dos objetos. Exemplo: depois de `pedido.realizarPedido(estoque)`, verificar `assertEquals(500000.0, valorTotal)` e `assertTrue(pedido.isEncerrado())`.
- **Verificar interação:** o teste pergunta **se a chamada certa foi feita** a uma dependência, com os argumentos certos. Exemplo: `verify(email).enviar("ana@ufrj.br", "Pedido confirmado")` ou `verify(estoque).retiraProduto("Computador", 20)`.

**O alerta:** um teste que só verifica interação descreve **como** o método faz o trabalho (quais métodos chama, em que ordem, com que parâmetros), e não **o que** ele entrega. Ele vira um **espelho da implementação**: qualquer **refatoração** que mude a forma sem mudar o comportamento (trocar uma chamada por outra equivalente, juntar duas chamadas) quebra o teste, mesmo com o sistema correto. Ao mesmo tempo, ele pode passar com o resultado errado. A verificação de interação deve ficar para quando **a própria interação é o comportamento esperado** (enviar e-mail, gravar log, chamar um serviço externo). No resto, prefira verificar estado.

### Q15
```java
// Pedido supõe cotação em reais por dólar
valor = quantidade * preco * cotacao.getCotacao(Moeda.DOLAR);

// Cotacao devolve dólares por real
public double getCotacao(Moeda moeda) {
    return 0.2;
}
```
Pedido e Cotacao passam nos próprios testes de unidade, cada uma com o seu dublê. Explique como isso é possível se, juntas, elas erram o valor do pedido, e diga que fase de teste encontraria o defeito.
>>>
No teste de unidade de `Pedido`, `Cotacao` é substituída por um dublê (por exemplo, um stub que devolve 5.0, reais por dólar), escrito com a **mesma suposição** de quem escreveu `Pedido`. Com esse stub, o cálculo está certo e o teste passa. No teste de unidade de `Cotacao`, o teste confere que ela devolve 0,2 dólar por real, **coerente com a especificação que o autor dela entendeu**. Também passa. Cada unidade está correta **segundo a própria suposição**, e o defeito não está dentro de nenhuma delas, e sim no **contrato entre as duas**, entendido de forma diferente por cada ponta (unidade de medida da cotação). Todo dublê é uma suposição sobre a dependência, e aqui a suposição estava errada. Quando as duas reais se encontram, o valor sai errado por um fator de 25 (0,2 em vez de 5). Quem encontra esse defeito é o **teste de integração**, que tira o dublê e põe a conexão entre `Pedido` e `Cotacao` reais como alvo do teste.

### Q16
Escreva um critério de aceitação, na forma de cenário com dado, quando e então, para a funcionalidade de recuperar a senha de uma loja virtual. Depois explique por que escrever o cenário nesse formato não torna o teste, por si só, um teste de aceitação.
>>>
```gherkin
Funcionalidade: Recuperação de senha

  Cenário: Solicitação com e-mail cadastrado
    Dado que existe um cliente cadastrado com o e-mail "ana@ufrj.br"
    E que ele está na página "Esqueci minha senha"
    Quando ele informa "ana@ufrj.br" e clica em "Enviar"
    Então o sistema exibe "Enviamos um link para o seu e-mail"
    E um e-mail com um link de redefinição válido por 30 minutos é enviado para "ana@ufrj.br"

  Cenário: E-mail não cadastrado
    Dado que não existe cliente com o e-mail "x@y.com"
    Quando ele solicita a recuperação para "x@y.com"
    Então o sistema exibe a mesma mensagem genérica, sem revelar que o e-mail não existe
```
**Por que o formato não basta:** "dado, quando, então" (Gherkin/BDD) é só uma **forma de escrever**. O BDD é uma **abordagem de desenvolvimento**, não uma fase de teste. O que torna um teste **de aceitação** é **o seu propósito e quem o define e executa**: verificar se o sistema satisfaz **os critérios do cliente** (se é o que ele queria), com os critérios vindos do cliente e validados por usuários finais, no sistema completo. Dá para escrever em Gherkin um teste de unidade ou de sistema, e um teste de aceitação pode ser escrito como uma lista de passos sem Gherkin. *Escrever cenário em Gherkin não torna o teste um teste de aceitação.*

### Q17
A suíte de testes de um projeto demora 40 minutos e falha sem motivo aparente uma vez a cada cinco execuções. Diagnostique o problema com os conceitos da aula 14 e diga o que você faria primeiro.
>>>
**Diagnóstico:** são dois sintomas clássicos. (1) A **lentidão** (40 min) indica uma suíte com formato de **sorvete**: muitos testes de sistema/interface e poucos de unidade, ou seja, a **pirâmide invertida**. (2) A **falha intermitente** são **testes quebradiços (flaky)**, que passam e falham sem o código mudar, por causa de espera por tempo fixo (`sleep`), dependência da ordem de execução, dado compartilhado entre testes ou rede/serviços externos. O maior custo é que a equipe **aprende a ignorar a falha** e a suíte deixa de ser uma porta de qualidade no CI.

**O que fazer primeiro:** atacar a **confiabilidade**. Identificar os testes flaky (reexecutar e ver quais falham de forma intermitente), **colocá-los em quarentena** (tirar do gate, mas com um item no backlog) e corrigir a causa: trocar esperas fixas por **esperas explícitas** por condição, isolar os dados de cada teste (setup e teardown próprios), eliminar a dependência de ordem e substituir dependências externas por dublês ou ambiente controlado. Depois, atacar o **tempo**: **descer a pirâmide**, trocando testes de sistema que verificam regras de negócio por testes de unidade e integração, e deixar poucos testes ponta a ponta para os fluxos principais. Paralelizar a execução e usar um teste de fumaça rápido logo após o build também ajudam.

### Q18
Compare as estratégias de retestar tudo e de reteste seletivo. No reteste seletivo, como se escolhe o subconjunto de testes a reexecutar?
>>>
- **Retestar tudo:** executa a suíte inteira, independente de onde foi a mudança. Vantagens: **cobertura completa** e **simplicidade** (não há decisão a tomar nem risco de esquecer algo). Desvantagens: **custo elevado** e ineficiência quando a suíte é grande e lenta.
- **Reteste seletivo:** executa só o **subconjunto afetado** pela mudança. Vantagens: **eficiência e foco**. Desvantagens: **complexidade** para escolher e **risco de deixar de fora** justamente o que importava.

**Como escolher o subconjunto:**
1. **Por impacto:** o que o código alterado alcança, **direta ou indiretamente** (quem chama, quem depende).
2. **Por cobertura:** os testes que **exercitam as linhas que mudaram**.
3. **Por histórico:** os testes que **já falharam nessa área** antes.

Com integração contínua e uma suíte rápida, rodar tudo costuma sair mais barato do que selecionar. A pergunta é **quanto risco você aceita não testar**.
