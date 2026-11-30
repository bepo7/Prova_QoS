# Aula 24 — CI/CD para Qualidade
slides: 17_Aula24_CI-CD_para_Qualidade.pdf
lista: 14_lista_aula24_ci_cd.pdf

## Resumo

**"Funciona na minha máquina":** o colega não rodou os testes, o Java dele é outro, uma biblioteca só existe no computador de quem escreveu, um arquivo ficou fora do commit. *O build precisa rodar igual em qualquer máquina, sem passo manual.*

**Automação de build:** compilar, testar e empacotar com **um comando, sempre do mesmo jeito** (Maven, Gradle, Ant). O Maven descreve o projeto no `pom.xml`.

**Ciclo de vida do Maven:** **validate → compile → test → package → verify → install → deploy**. **Pedir uma fase roda todas as anteriores** (`mvn package` roda validate, compile, test e package).
- **Fase:** um ponto do ciclo (`mvn test` roda tudo até test).
- **Goal:** uma **tarefa de um plugin** (`mvn jacoco:check` roda **só** aquela tarefa). Um goal pode ser ligado a uma fase no pom. O PIT é chamado como goal, separado.

**Integração contínua (Fowler):** cada integrante integra o próprio trabalho **na linha principal com frequência** (≥ 1×/dia); **cada integração dispara build e testes automáticos**; **build quebrado se conserta antes de qualquer outra coisa**; o build precisa ser **rápido**. O servidor de CI baixa o código numa **máquina limpa** (é ela que pega o arquivo que ficou fora do commit), roda os mesmos comandos e devolve o resultado no commit ou na PR.
*Não confunda:* "teste de integração" é uma fase de teste; integração contínua é uma prática.

**GitHub Actions**
| Termo | O que é |
|---|---|
| workflow | o pipeline, num YAML em `.github/workflows/` |
| evento | o que dispara (push, pull_request, horário) |
| job | conjunto de passos numa mesma máquina |
| **runner** | **a máquina virtual que roda o job, nova a cada execução** |
| step | um comando (`run`) ou uma action (`uses`) |
| action | passo pronto e reutilizável (`actions/checkout`) |

**Proteção de branch:** a main exige o check do pipeline antes do merge. **Sem a proteção, o pipeline vermelho é só um aviso** e o merge pode ser feito.

**Quality gate:** uma **condição sobre uma medida** do código que decide se a mudança segue. É **binária** (passa ou barra) e **o limiar é escolhido antes**, não depois de ver o número. *O relatório informa as medidas; quem decide é o gate.*
- **Gate de cobertura (JaCoCo):** regra `BRANCH COVEREDRATIO minimum 0.80` por `CLASS`, e `mvn jacoco:check` **lê o resultado da fase test** e falha se alguma classe ficar abaixo. Na PR 2, um método `nome()` sem teste levou a classe a 0,70.
- **Gate de mutação (PIT):** **`<mutationThreshold>80</mutationThreshold>`** faz o PIT falhar se o escore ficar abaixo do limiar.

**As 5 PRs do jokenpo-ci (cada uma barrada por um passo):**
1. **PR 1:** `== 2` virou `== 1` → **os testes** falham (`expected <1> but was <2>`).
2. **PR 2:** um método sem teste → **o gate de cobertura** barra (0,70 < 0,80).
3. **PR 3:** **apaga os asserts** → a cobertura continua **100%** e passa, mas o **escore de mutação vai a 0** e o **gate de mutação barra**.
4. **PR 4:** o Checkstyle com **NeedBraces** reprova o Jokenpo **sem nenhuma linha mudar** (o `if/else` sem chaves). A solução do Sonar é o **gate só sobre o código novo**.
5. **PR 5:** `escolha == "papel"` (String com `==`) → testes passam, cobertura 100%, PIT 95%, mas **o SonarQube reprova: nota de confiabilidade C** (regra S4973).

**O gate mede o que mede (Goodhart/Strathern):** a cobertura como meta gera **teste que executa e não confere**. O escore como meta tem a brecha dos **operadores escolhidos e dos equivalentes**. *Dois gates que medem coisas diferentes fecham mais brechas que um. O gate não substitui ler o teste.*

**Ordem dos passos:** **o barato vem antes** (testes 10 s → JaCoCo 3 s → PIT 14 s → Sonar 32 s; Checkstyle em segundos e **primeiro**). O erro aparece cedo e o resto nem roda. Em projeto grande o PIT leva horas, então roda só nas classes alteradas ou fora da PR (à noite).

<figure class="fig"><svg viewBox="0 0 825 90" width="825" role="img" xmlns="http://www.w3.org/2000/svg"><defs><marker id="ah7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs><line class="e" x1="125" y1="50.0" x2="147" y2="50.0" marker-end="url(#ah7)"/><line class="e" x1="270" y1="50.0" x2="292" y2="50.0" marker-end="url(#ah7)"/><line class="e" x1="415" y1="50.0" x2="437" y2="50.0" marker-end="url(#ah7)"/><line class="e" x1="560" y1="50.0" x2="582" y2="50.0" marker-end="url(#ah7)"/><line class="e" x1="705" y1="50.0" x2="727" y2="50.0" marker-end="url(#ah7)"/><rect class="n" x="5" y="25" width="120" height="50" rx="8"/><text class="t b" x="65.0" y="47.0" text-anchor="middle">Checkstyle</text><text class="t" x="65.0" y="62.0" text-anchor="middle">segundos</text><rect class="n" x="150" y="25" width="120" height="50" rx="8"/><text class="t b" x="210.0" y="47.0" text-anchor="middle">Compilar e testar</text><text class="t" x="210.0" y="62.0" text-anchor="middle">10 s</text><rect class="n" x="295" y="25" width="120" height="50" rx="8"/><text class="t b" x="355.0" y="47.0" text-anchor="middle">Gate JaCoCo</text><text class="t" x="355.0" y="62.0" text-anchor="middle">3 s</text><rect class="n" x="440" y="25" width="120" height="50" rx="8"/><text class="t b" x="500.0" y="47.0" text-anchor="middle">Gate PIT</text><text class="t" x="500.0" y="62.0" text-anchor="middle">14 s</text><rect class="n" x="585" y="25" width="120" height="50" rx="8"/><text class="t b" x="645.0" y="47.0" text-anchor="middle">Gate Sonar</text><text class="t" x="645.0" y="62.0" text-anchor="middle">32 s</text><rect class="n hot" x="730" y="25" width="90" height="50" rx="8"/><text class="t b" x="775.0" y="47.0" text-anchor="middle">merge</text><text class="t" x="775.0" y="62.0" text-anchor="middle">+ .jar</text></svg><figcaption>Ordem do pipeline: o passo barato vem antes. Se um passo falha, os seguintes nem rodam e a PR fica barrada (com proteção de branch).</figcaption></figure>


**Análise estática** (sem executar, baseada em regras): **Checkstyle** (convenção: chaves, nomes, tamanho de linha), **SpotBugs** (padrões de defeito no bytecode, possível NPE), **PMD** (código morto, catch vazio, complexidade) e **SonarQube** (tudo isso, com histórico e quality gate).

| Ferramenta | O que procura |
|---|---|
| Checkstyle | violações de convenção de código: chaves, nomes, tamanho de linha |
| SpotBugs | padrões de defeito no bytecode, como possível NullPointerException |
| PMD | más práticas: código morto, bloco catch vazio, complexidade alta |
| SonarQube | todas as anteriores e mais, com histórico e quality gate |


**SonarQube no pipeline:** o **scanner** (`mvn sonar:sonar`) roda no pipeline, analisa o código e **lê o relatório do JaCoCo**. **Ele não roda os testes nem o PIT** (sem `mvn test` antes, a cobertura aparece **zero**). O **servidor** guarda as análises, aplica o gate e comenta na PR (SonarQube Cloud é gratuito para projeto público). O token fica em **Secrets**, nunca no código.
- **Quality gate "Sonar way"** (sobre o **código novo**): notas de confiabilidade, segurança e manutenibilidade **A**; security hotspots revisados **100%**; cobertura **≥ 80%**; duplicação **≤ 3%**.

| Condição sobre o código novo (Sonar way) | Limiar | PR 5 do jokenpo-ci | Resultado |
|---|---|---|---|
| Nota de confiabilidade (bugs) | A | **C** | **reprovada** |
| Nota de segurança (vulnerabilidades) | A | A | ok |
| Nota de manutenibilidade (dívida) | A | A | ok |
| Security hotspots revisados | 100% | 100% | ok |
| Cobertura | ao menos 80% | 100% | ok |
| Linhas duplicadas | no máximo 3% | 0% | ok |

- **Código novo:** o gate olha só o que mudou desde uma referência (na PR, a diferença para a main). **A dívida antiga não barra, mas também não pode crescer.**

**Integração × entrega × implantação contínuas**
| Prática | A cada mudança aprovada... |
|---|---|
| Integração contínua | o código é integrado à main e verificado |
| **Entrega contínua** | sai **uma versão pronta para liberar**, e **uma pessoa decide quando** |
| **Implantação contínua** | a versão vai **para produção sem intervenção** |

No jokenpo-ci, o `.jar` só existe se todos os gates passaram, e os relatórios são guardados mesmo quando um gate falha (`if: always()`).

## Lista

### Q1
Sobre a integração contínua, é correto afirmar:

(a) É a fase de teste em que os módulos são combinados e testados juntos.
(b) É liberar cada mudança em produção sem intervenção humana.
(c) É rodar todos os testes uma vez, antes de cada versão do sistema.
(d) É a prática de integrar o trabalho de cada integrante na linha principal com frequência, com build e testes automáticos a cada integração.
(e) É o nome da ferramenta GitHub Actions.
>>>
**(d).** A (a) é o teste de integração e a (b) é a implantação contínua.

### Q2
Um aluno roda `mvn package` num projeto Maven. Quais fases do ciclo de vida são executadas?

(a) Todas as fases do ciclo de vida. (b) Só package. (c) compile e package. (d) package, verify, install e deploy. (e) validate, compile, test e package.
>>>
**(e).** Pedir uma fase roda todas as anteriores.

### Q3
No pipeline do jokenpo-ci, o passo de cobertura roda `mvn jacoco:check`, e não `mvn verify`. Qual a diferença?

(a) Nenhuma: os dois comandos fazem a mesma coisa.
(b) jacoco:check é um goal e roda só a verificação do JaCoCo, sobre o resultado dos testes do passo anterior. verify é uma fase e rodaria de novo tudo o que vem antes dela.
(c) jacoco:check gera o relatório HTML e verify o apaga.
(d) jacoco:check roda os testes e verify não.
(e) verify só existe em projetos Gradle.
>>>
**(b).**

### Q4
No GitHub Actions, o que é o runner?

(a) A máquina virtual que executa o job, criada nova a cada execução. (b) O arquivo YAML que descreve o pipeline. (c) O evento que dispara o workflow, como um push. (d) O botão que aprova o merge. (e) Um passo pronto e reutilizável, como baixar o código.
>>>
**(a).** A (b) é o workflow, a (c) é o evento e a (e) é uma action.

### Q5
Um repositório tem um pipeline que roda em toda pull request, mas a main não tem proteção de branch. O que acontece com uma pull request cujo pipeline falhou?

(a) O pipeline roda de novo até passar. (b) O GitHub apaga a pull request. (c) O GitHub reverte o último commit da main. (d) O merge pode ser feito normalmente: o pipeline vermelho vira só um aviso. (e) O merge fica bloqueado do mesmo jeito.
>>>
**(d).**

### Q6
Qual a diferença entre o relatório do JaCoCo da aula 21 e o gate de cobertura do jokenpo-ci?

(a) Não há diferença: gate é outro nome para relatório.
(b) O gate corrige a cobertura automaticamente.
(c) O relatório informa a cobertura. O gate compara a cobertura com um limiar escolhido antes e barra a mudança que fica abaixo dele.
(d) O relatório só funciona na máquina do aluno, e o gate só no GitHub.
(e) O gate mede um tipo de cobertura diferente do relatório.
>>>
**(c).**

### Q7
Uma pull request remove todas as asserções dos testes e mantém as chamadas aos métodos. O pipeline tem gate de cobertura de branches e gate de escore de mutação, os dois com limiar de 80%. O que acontece?

(a) O gate de cobertura passa, porque as chamadas executam os mesmos desvios, e o de mutação barra, porque nenhum teste confere o resultado.
(b) O pipeline falha antes, porque teste sem asserção não compila.
(c) Os dois gates barram a mudança.
(d) Nenhum gate barra: os testes continuam passando.
(e) O gate de cobertura barra, e o de mutação passa.
>>>
**(a).** É a PR 3. A cobertura fica em 100% e o escore em 0.

### Q8
Por que o passo de estilo, com o Checkstyle, vem antes dos testes no pipeline?

(a) Porque estilo é mais importante que teste.
(b) Porque roda em segundos: se ele falhar, o erro aparece cedo e os passos mais caros nem rodam.
(c) Porque o Checkstyle altera o código antes dos testes.
(d) Porque o Checkstyle precisa do código compilado pelos testes.
(e) Porque o GitHub Actions exige essa ordem.
>>>
**(b).**

### Q9
A PR 4 ligou o Checkstyle com a regra NeedBraces sem mudar nenhuma linha do Jokenpo, e o pipeline falhou. Que solução a aula associou ao SonarQube para esse tipo de situação?

(a) Rodar o Checkstyle só na máquina do aluno.
(b) Aplicar o gate só ao código novo: o que mudou desde uma referência, como a main, na pull request.
(c) Apagar o código antigo que viola a regra.
(d) Desligar a regra até o fim do projeto.
(e) Aumentar o limiar do gate até a regra passar.
>>>
**(b).**

### Q10
Um grupo pôs o SonarQube no pipeline, mas tirou o passo `mvn test` para o pipeline ficar mais rápido. Que cobertura o SonarQube vai mostrar?

(a) O SonarQube calcula a cobertura a partir do escore de mutação.
(b) A cobertura estimada pela complexidade ciclomática.
(c) A mesma de antes, porque o SonarQube roda os testes.
(d) Zero, porque o SonarQube não roda testes: ele lê o relatório do JaCoCo, que não foi gerado.
(e) A cobertura da última análise, guardada no servidor.
>>>
**(d).** E, com o gate "cobertura ≥ 80%" do Sonar way, a PR seria reprovada.

### Q11
Sobre entrega contínua e implantação contínua, é correto afirmar:

(a) A entrega contínua é feita só uma vez, no fim do projeto.
(b) A implantação contínua só existe em projetos sem pipeline.
(c) A entrega contínua dispensa testes automáticos.
(d) São nomes diferentes para a mesma prática.
(e) Na entrega contínua, toda mudança aprovada gera uma versão pronta para liberar, e uma pessoa decide quando liberar. Na implantação contínua, a versão vai para produção sem intervenção.
>>>
**(e).**

### Q12
A aula citou a frase "quando uma medida vira meta, ela deixa de ser uma boa medida". Explique a frase com um exemplo de quality gate de cobertura, e diga por que o gate de escore de mutação também não está livre do problema.
>>>
É a lei de Goodhart, na formulação de Strathern. Uma medida é útil enquanto **indica** algo que nos interessa (aqui, "os testes exercitam e conferem bem o código"). Quando ela vira **alvo** com consequência (bloquear o merge), as pessoas passam a otimizar **o número**, e não a coisa que ele deveria indicar, e o número deixa de significar o que significava.

**Gate de cobertura:** com "≥ 80% de branches ou a PR não entra", o caminho mais curto é escrever testes que **apenas chamam** os métodos, sem asserções. A cobertura vai a 100%, o gate passa, e os testes não conferem nada (é a PR 3: cobertura 100%, escore 0). A cobertura diz o que **executou**, não o que foi **verificado**.

**Gate de mutação:** fecha essa brecha, porque teste sem asserção não mata mutante, mas tem as suas próprias. O escore depende do **conjunto de operadores** escolhido (com menos mutadores ou mutadores mais fracos, o escore sobe sem os testes melhorarem; DEFAULTS × STRONGER × ALL dão números diferentes). Dá para **restringir `targetClasses`** às classes fáceis. Mutantes **equivalentes** distorcem o número (e "tratar como equivalente" pode virar desculpa). Também é possível escrever asserções específicas só para matar mutantes, sem testar o comportamento relevante. Por isso: **dois gates que medem coisas diferentes fecham mais brechas que um**, e o gate **não substitui ler o teste** (revisão de código).

### Q13
Na PR 5, o método abaixo foi acrescentado ao Jokenpo, com cinco testes que chamam o jogar com literais como "papel" e "pedra". Os testes passaram, a cobertura do código novo foi 100% e o PIT deu 95%.
```java
private int codigo(String escolha) {
    if (escolha == "papel") {
        return 1;
    }
    if (escolha == "pedra") {
        return 2;
    }
    if (escolha == "tesoura") {
        return 3;
    }
    return -1;
}
```
(a) Qual é o defeito? (b) Por que os testes passaram? (c) Dê uma entrada que faria o jogo errar. (d) Que passo do pipeline barrou a pull request, e com que condição do quality gate?
>>>
**(a)** As Strings são comparadas com **`==`**, que compara **referência**, e não conteúdo. O correto é `"papel".equals(escolha)`. É a "armadilha número 1" da aula 8.

**(b)** Os testes usam **literais** (`jogar("papel", "pedra")`). Em Java, literais iguais são **internados** no *string pool*: o `"papel"` do teste e o `"papel"` do método são **o mesmo objeto**, então `==` dá `true` por coincidência. Cobertura e mutação não ajudam: os testes executam todos os ramos e conferem o resultado para essas entradas, mas nenhuma entrada usa uma String construída em tempo de execução.

**(c)** Qualquer String igual em conteúdo, mas criada em tempo de execução: `jokenpo.jogar(new String("papel"), "pedra")`, ou o valor lido do teclado, de um formulário ou de um arquivo (`scanner.nextLine()` com "papel"), ou `"pap" + "el"` montado dinamicamente. `codigo` devolve −1 e o jogo responde **−1 (escolha inválida)** em vez de 1.

**(d)** O passo do **SonarQube Cloud** (`mvn sonar:sonar -Dsonar.qualitygate.wait=true`). O quality gate **Sonar way** reprovou a condição **"Nota de confiabilidade (bugs) do código novo = A"**: a nota foi **C**, por causa da regra **S4973** ("Strings and Boxed types should be compared using equals()"), disparada três vezes. Todas as outras condições (cobertura 100%, segurança A, manutenibilidade A, duplicação 0%) passaram.

### Q14
Um grupo quer que o pipeline do trabalho confira, a cada push, os 80% de escore de mutação da Entrega 2. Que configuração faz isso no PIT?
>>>
No `pom.xml`, no plugin `pitest-maven` (com a dependência `pitest-junit5-plugin` para enxergar o JUnit 5), configurar **`<mutationThreshold>80</mutationThreshold>`**, além de `targetClasses` apontando para as classes de alta complexidade escolhidas:
```xml
<plugin>
  <groupId>org.pitest</groupId>
  <artifactId>pitest-maven</artifactId>
  <configuration>
    <targetClasses><param>br.ufrj.grupo.classe.*</param></targetClasses>
    <mutationThreshold>80</mutationThreshold>
  </configuration>
</plugin>
```
E, no workflow do GitHub Actions (disparado em `push` e `pull_request`), acrescentar um passo depois dos testes que chame o goal: `mvn -B test-compile org.pitest:pitest-maven:mutationCoverage`. Se o escore ficar abaixo de 80, o PIT falha o build ("Mutation score of X is below threshold of 80") e, com **proteção de branch** na main, a mudança não entra. Use os mutadores padrão (DEFAULTS), porque a Entrega 2 vale o Mutation Coverage com eles.
