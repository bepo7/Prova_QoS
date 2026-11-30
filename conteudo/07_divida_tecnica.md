# Aula 9 — Dívida Técnica
slides: 09_Aula09_Divida_Tecnica.pdf
lista: 07_lista_aula09_divida_tecnica.pdf

## Resumo

**Origem:** **Ward Cunningham**, relato de experiência na **OOPSLA 1992** sobre o sistema financeiro **WyCash**. Ele precisava explicar a **investidores** por que a equipe parava para reescrever código que já funcionava, e usou a linguagem deles: empréstimo, principal e juros. A metáfora nasceu **para conversar com quem decide o orçamento**, não para classificar código. Em 2009, Cunningham esclareceu que ela **nunca foi licença para escrever código ruim**. O perigo não é contrair a dívida, é **não pagar**.

- **Principal:** o custo de **arrumar agora** o que ficou por fazer.
- **Juros:** o **custo extra que toda mudança paga** enquanto não se arruma (cada funcionalidade demora mais, cada correção arrisca mais, quem entra demora para entender). *Não é o principal que quebra o projeto, são os juros.*

**O que a dívida técnica NÃO é:**
- **Defeito** não é dívida. O defeito é **comportamento errado**, e a dívida está em código que **se comporta certo**.
- **Funcionalidade faltando** não é dívida, é escopo.
- Nem toda decisão que hoje parece ruim é dívida, porque o contexto muda. Fowler chama de **cruft** a diferença entre o código como está e como precisaria estar.

**Definição operacional:** *dívida técnica é o que torna a próxima mudança mais cara do que precisaria ser.* O teste prático: **existe uma forma conhecida e melhor que não foi adotada?** Se ninguém sabe qual seria a melhor, é um problema em aberto. Se o custo não aparece em nenhuma mudança futura, a dívida não cobra juros.

**Onde a metáfora quebra:** não se sabe o valor, a taxa nem o prazo; os juros só são cobrados **quando alguém mexe** naquele código (módulo congelado não cobra juros); não há credor; e existe o "calote" (descontinuar o sistema).

**Tipos de dívida**

| Tipo | Onde mora | Sintoma típico |
|---|---|---|
| Código | implementação | duplicação, método longo, nome que engana |
| Projeto e arquitetura | estrutura dos módulos | acoplamento alto, camada que ninguém respeita |
| Teste | suíte de teste | cobertura baixa, teste frágil, teste sem asserção |
| Documentação | registro das decisões | documento desatualizado, decisão sem registro |
| Dependência | bibliotecas de terceiros | versão presa, biblioteca sem manutenção |
| Build e infraestrutura | pipeline e ambiente | build manual, ambiente que só roda na máquina de um |

**Code smells** (Kent Beck, divulgados por Fowler em *Refactoring*, 1999, cap. 3): um **sintoma** na estrutura que sugere um problema mais fundo. O código compila e passa nos testes. **O cheiro não é diagnóstico**, cada um vem com uma refatoração associada.
| Smell | O que se vê | Métrica |
|---|---|---|
| Long Method | método que faz coisas demais | LOC, V(G) |
| Large Class | classe-depósito | LOC, LCOM alta |
| Duplicated Code | mesmo trecho em vários lugares | — |
| Long Parameter List | muitos parâmetros | — |
| **Feature Envy** | método que **só usa dados de outra classe** | acoplamento |
| **Shotgun Surgery** | **uma mudança obriga a mexer em muitas classes** | acoplamento |

No SonarQube, cada problema é Bug, Vulnerability ou **Code Smell** (este último = manutenibilidade = dívida de código).

**Test smells** (van Deursen et al., 2001): um teste com cheiro **esconde defeito** em vez de revelá-lo.
| Test smell | O que é |
|---|---|
| **Assertion Roulette** | várias asserções sem mensagem: quando falha, não se sabe qual foi |
| **Eager Test** | um teste verifica vários comportamentos |
| **Mystery Guest** | depende de **arquivo, banco ou rede externos** e falha por motivo alheio |
| **General Fixture** | setup grande que poucos testes usam inteiro |
| **Sensitive Equality** | asserção sobre o **`toString()`**: quebra quando muda o formato |
| Teste sem asserção | passa sempre e infla a cobertura |

**Dívida visível × invisível:** o usuário vê defeitos e funcionalidades faltando; a equipe vê código, testes e documentação; **ninguém vê a arquitetura até doer**. A dívida de arquitetura é a **mais cara** e a que **menos aparece** em ferramentas (é a "paisagem" de Kruchten, Nord e Ozkaya, 2012).

**Intencional** (decidida conhecendo o custo) × **não intencional** (desconhecimento, aprendizado posterior, contexto que mudou).

**Quadrante de Fowler (2009)**
| | **Imprudente** | **Prudente** |
|---|---|---|
| **Deliberada** | "Não temos tempo para projeto" | "Precisamos entregar agora e lidamos com as consequências depois" |
| **Inadvertida** | "O que é uma camada de serviço?" | "Agora sabemos como deveríamos ter feito" |
- **Deliberada e prudente:** o **único** quadrante que é **decisão de engenharia**.
- **Inadvertida e prudente:** o quadrante **saudável**, porque a equipe **aprendeu**.
- **Deliberada e imprudente:** **sem defesa**.
- O quadrante serve para escolher a conversa: prazo, treinamento ou revisão de processo.

**Casos**
1. **Y2K:** ano com 2 dígitos era uma decisão **deliberada, prudente e correta** no contexto (memória cara). A conta veio em 1999: **US$ 100 bilhões** só nos EUA. *Quem contrai a dívida raramente é quem paga.*
2. **Knight Capital (2012):** reaproveitaram uma **flag** que antes ligava a **Power Peg** (código morto há 8 anos). Um dos 8 servidores não recebeu a versão nova e ninguém conferiu. Resultado: **US$ 460 milhões em 45 minutos**, 4 milhões de negócios. São **três dívidas**: **código** (código morto não removido), **projeto** (**uma flag com dois significados**) e **processo** (implantação manual sem revisão de um segundo técnico). Nenhuma sozinha teria derrubado a empresa.
3. **Log4Shell (2021):** a busca JNDI ficou **ligada por padrão** desde 2013 (2.0-beta9 até 2.14.1), muitas vezes como **dependência de dependência**. Quem mantinha as versões em dia corrigiu em horas. *Dependência desatualizada é dívida cujos juros outra pessoa define.*

**Custo de conviver:** **23%** do tempo de desenvolvimento (Besker et al., 2019).

**Dívida autoadmitida:** `TODO`, `FIXME`, `HACK` (Potdar e Shihab, 2014: entre 2,4% e 31% dos arquivos). Comece o inventário por `grep -rnE "TODO|FIXME|HACK|XXX" src/` e transforme os achados em itens do backlog.

**Medir: SQALE (Letouzey, 2012).** Estima-se o tempo de corrigir cada violação e soma-se tudo, chegando ao **esforço de remediação** (os "dias de dívida" do SonarQube). **Razão de dívida = remediação / desenvolvimento** (0,06 dia por linha): **A ≤ 5%**, B 5–10%, C 10–20%, D 20–50%, E > 50%.

| Nota (SonarQube) | Razão de dívida = remediação / desenvolvimento |
|---|---|
| **A** | até 5% |
| B | de 5% a 10% |
| C | de 10% a 20% |
| D | de 20% a 50% |
| E | acima de 50% |

**O que o número NÃO diz:** o esforço vem de uma **regra fixa** por tipo de violação, não da medição do seu time; a ferramenta **enxerga pouco de arquitetura**; duas bases com a mesma nota podem ter custos muito diferentes. **Use a tendência, não o valor absoluto.**

**Gerenciar não é zerar.** Dívida zero é sintoma de investimento onde não precisava. A pergunta certa é **qual dívida está no caminho**: dívida em código que ninguém vai tocar não cobra juros.
- **Registrar:** no **mesmo backlog** das funcionalidades, dizendo o que está errado, qual mudança fica mais cara e o que se ganha ao pagar.
- **Pagar:** **regra do escoteiro**, refatorando dentro da tarefa e **com teste antes** (refatorar sem teste é reescrever no escuro), priorizando pela proximidade com o que vai mudar.
- **Prevenir:** revisão de código, teste automatizado e **quality gate** no pipeline ("não deixar piorar o que entra hoje").
- **Conversar com quem decide:** não adianta dizer "o código está feio". Funciona dizer "*esta mudança leva 3 dias hoje e levaria 1 se arrumássemos X, que custa 5*". Fale em **prazo e risco**.
- **Três erros:** sprint de refatoração isolada (é a primeira a ser cortada), reescrita do zero (joga fora o aprendizado) e meta de painel (perseguir a nota A).

**Artigo "Technical Debt in the AI Era" (IEEE Software, 2026):** a IA **acelera**, mas pode gerar **mais dívida imprudente**. Experimentar fica fácil e "limpar depois" parece igualmente fácil, e os problemas de manutenibilidade só aparecem meses depois. **A IA amplifica os padrões existentes:** times com boas práticas ganham, times com processos frágeis pioram. Os princípios do **Technical Debt Manifesto** continuam valendo, por exemplo **B3:** *a dívida deve ser gerenciada seja o código produzido por humanos ou por IA*. Outros princípios: tornar a dívida visível, decisões intencionais, contexto, arquitetura e supervisão humana nas ferramentas.

## Lista

### Q1
De onde vem o termo dívida técnica, segundo a aula?

(a) Do SonarQube, que criou a métrica em dias de remediação.
(b) De Kruchten, Nord e Ozkaya, em 2012, para classificar defeitos de arquitetura.
(c) De Fowler, no livro Refactoring, de 1999, como sinônimo de code smell.
(d) De McCabe, em 1976, junto com a complexidade ciclomática.
(e) De Ward Cunningham, num relato de experiência na OOPSLA de 1992 sobre o sistema WyCash, para explicar a investidores por que a equipe reescrevia código que já funcionava.
>>>
**(e).**

### Q2
Na metáfora da dívida técnica, os juros são:

(a) o custo de arrumar agora aquilo que ficou por fazer.
(b) o tempo gasto escrevendo testes.
(c) a multa contratual por atraso na entrega.
(d) o custo extra que toda mudança paga enquanto aquilo não é arrumado.
(e) o número de defeitos encontrados em produção.
>>>
**(d).** A (a) é o **principal**.

### Q3
Qual das situações abaixo NÃO é dívida técnica, pela definição da aula?

(a) O cálculo do imposto devolve um valor errado para notas acima de R$ 10 mil.
(b) Testes que dependem de um banco de dados compartilhado e falham por motivo alheio.
(c) Código duplicado em três telas, que obriga a mesma correção em três lugares.
(d) Decisões de arquitetura sem registro, que ninguém da equipe atual sabe explicar.
(e) Uma biblioteca de log presa numa versão antiga, sem manutenção.
>>>
**(a).** É um **defeito** (comportamento errado). As outras alternativas são dívidas de teste, código, documentação e dependência.

### Q4
No quadrante de Fowler, a frase "precisamos entregar agora e lidamos com as consequências depois" corresponde à dívida:

(a) inadvertida e imprudente. (b) deliberada e prudente. (c) que não cabe no quadrante, por não ser dívida. (d) deliberada e imprudente. (e) inadvertida e prudente.
>>>
**(b) deliberada e prudente.**

### Q5
Qual quadrante de Fowler a aula chama de saudável, por significar que a equipe aprendeu alguma coisa?

(a) Deliberada e imprudente. (b) Inadvertida e imprudente. (c) Inadvertida e prudente. (d) Deliberada e prudente. (e) Nenhum: toda dívida é sinal de problema.
>>>
**(c) Inadvertida e prudente** ("agora sabemos como deveríamos ter feito").

### Q6
Um teste lê um arquivo de configuração numa pasta de rede compartilhada e falha sempre que a rede está fora do ar, sem que o código tenha mudado. Qual é o test smell?

(a) Sensitive Equality. (b) Mystery Guest. (c) Eager Test. (d) General Fixture. (e) Assertion Roulette.
>>>
**(b) Mystery Guest.**

### Q7
Toda vez que a regra de cálculo de frete muda, a equipe precisa alterar sete classes diferentes. Qual é o code smell?

(a) Shotgun Surgery. (b) Feature Envy. (c) Large Class. (d) Long Method. (e) Long Parameter List.
>>>
**(a) Shotgun Surgery.**

### Q8
No caso da Knight Capital, qual das três dívidas é a dívida de projeto?

(a) A implantação manual em oito servidores, sem revisão de um segundo técnico.
(b) A falta de cobertura de teste nos oito servidores.
(c) O código da Power Peg, sem uso havia oito anos, que nunca foi removido.
(d) Uma mesma flag com dois significados em versões diferentes do sistema.
(e) A biblioteca de log desatualizada.
>>>
**(d).** A (c) é a dívida de **código** e a (a) é a de **processo**.

### Q9
O painel do SonarQube diz que o projeto tem 47 dias de dívida técnica. Qual é a orientação da aula?

(a) Priorizar a dívida que está no caminho das próximas mudanças, porque dívida em código que ninguém vai tocar não cobra juros.
(b) Fazer uma sprint isolada de refatoração.
(c) Reescrever o sistema do zero.
(d) Parar as funcionalidades novas até zerar a dívida.
(e) Perseguir a nota A do painel.
>>>
**(a).** As alternativas (b), (c) e (e) são os "três erros comuns", e a (d) contraria "gerenciar não é zerar".

### Q10
Classifique cada frase abaixo num quadrante de Fowler e justifique. (1) "Vamos lançar com a validação duplicada em três telas para chegar à feira, e na sprint seguinte unificamos." (2) "Teste? A gente testa em produção mesmo." (3) "Nunca ouvimos falar em injeção de dependência." (4) "Depois de seis meses de projeto, percebemos que pagamento e pedidos deveriam ser módulos separados." Diga também qual quadrante a aula considera sem defesa.
>>>
1. **Deliberada e prudente.** A equipe sabe do custo, decide por um motivo concreto (a feira) e já tem plano de pagamento (a próxima sprint).
2. **Deliberada e imprudente.** A equipe sabe que deveria testar e escolhe não fazê-lo, sem justificativa nem plano. É descaso.
3. **Inadvertida e imprudente.** A equipe nem conhece a prática. A dívida vem de falta de conhecimento ("O que é uma camada de serviço?"). A conversa aqui é sobre treinamento.
4. **Inadvertida e prudente.** A equipe fez o melhor que sabia e **aprendeu** com o projeto ("agora sabemos como deveríamos ter feito"). É o quadrante saudável.

**Sem defesa:** o quadrante **deliberado e imprudente** (frase 2).

### Q11
No caso da Knight Capital havia três dívidas somadas: código morto, uma flag com dois significados e implantação manual sem conferência. Qual delas era a mais barata de pagar antes do acidente? Justifique.
>>>
A **dívida de código, o código morto da Power Peg**. Pagá-la era só **apagar** um código sem uso havia oito anos: custo muito baixo, risco quase nulo (nada dependia dele) e nenhuma mudança de processo ou de arquitetura. E remover esse código bastaria para neutralizar as outras duas. Mesmo com a flag reaproveitada e com o oitavo servidor desatualizado, ligar a flag não teria nenhum código antigo para executar, e o desastre de US$ 460 milhões não aconteceria. Já mudar o significado da flag exigia redesenho, e automatizar ou conferir a implantação exigia mudar o processo e as ferramentas, ambos mais caros. É um bom exemplo de que dívida barata deixada sem pagar pode se combinar com outras e cobrar juros enormes. Também é razoável argumentar que exigir a conferência por um segundo técnico era barato, mas a remoção do código morto é a resposta mais direta.

### Q12
O que o número de dívida técnica do SonarQube não diz? Como ele deve ser usado?
>>>
O número (SQALE, em dias de remediação) **não diz**: (1) quanto custa **para o seu time**, porque vem de uma **regra fixa** de tempo por tipo de violação e não de medição real; (2) quase nada sobre a **dívida de arquitetura**, que é justamente a mais cara; (3) **onde a dívida cobra juros**, já que dívida em código que ninguém mexe pesa igual à que está no caminho; (4) o custo real de manutenção, porque duas bases com a mesma nota podem ser muito diferentes. **Uso correto:** olhar a **tendência** (a dívida está subindo ou descendo?), usar como **mapa** para localizar problemas de código e priorizar a dívida que está **no caminho das próximas mudanças**, e usar o **quality gate** para não deixar entrar dívida nova. Perseguir a nota A não é meta, porque isso muda a métrica e não o custo de manutenção (Goodhart).

### Q13
A equipe precisa de duas semanas para refatorar o módulo de pagamento, que vai ser alterado nas próximas três entregas. Escreva o argumento que você levaria a quem decide o prazo, seguindo a orientação da aula.
>>>
Fale em **prazo e risco**, que é a moeda de quem decide, e não em "código feio". Por exemplo:

> "As próximas três entregas mexem no módulo de pagamento. Hoje, por causa de como ele está estruturado, cada uma dessas mudanças está estimada em cerca de 3 semanas, porque cada alteração exige mexer em várias classes e retestar tudo à mão. Se investirmos 2 semanas agora para reorganizar o módulo (com testes automatizados antes), estimamos que cada entrega caia para 1 a 1,5 semana. Nas três entregas, economizamos de 4 a 5 semanas e o investimento se paga já na segunda. Também reduzimos o risco de erro em pagamento, que afeta diretamente a receita e os clientes. A refatoração não vai ser uma sprint isolada: ela acontece junto com a primeira dessas entregas."

Os pontos-chave são: a dívida está **no caminho** das próximas mudanças (cobra juros toda semana), o custo e o ganho são quantificados em prazo, o risco é mencionado e a refatoração fica **dentro da tarefa**, e não como sprint isolada.

### Q14
Na atividade em grupo, a turma leu o artigo "Technical Debt in the AI Era" (IEEE Software, 2026). Segundo o artigo, por que o uso de ferramentas de IA pode aumentar a dívida técnica imprudente, e por que os princípios de gestão da dívida continuam valendo?
>>>
**Por que pode aumentar a dívida imprudente:** a IA torna muito rápido gerar e experimentar código, e a equipe pode achar que "limpar depois" será igualmente fácil. Assim, aceita código gerado sem entender ou revisar, e acumula dívida **imprudente** (no sentido do quadrante de Fowler). Alguns problemas, como vulnerabilidades, aparecem logo, mas os de **manutenibilidade e evolução** só aparecem meses depois. Além disso, a IA **amplifica os padrões existentes**: times com práticas sólidas e contexto compartilhado se beneficiam, e times com processos frágeis e conhecimento implícito veem essas falhas ficarem ainda maiores. Quem não gerenciava bem a dívida sem IA tende a piorar com IA. A capacidade liberada também leva a sistemas mais complexos e a novas dívidas.

**Por que os princípios continuam valendo:** a dívida é sobre o **custo de mudar o software no futuro**, e isso não depende de quem escreveu o código. O software continua precisando ser mantido contra a entropia. O *Technical Debt Manifesto* diz explicitamente (crença B3) que a dívida deve ser gerenciada **seja o artefato produzido por humanos ou por IA**. Por isso continuam valendo: tornar a dívida visível, tomar decisões intencionais, gerenciar no contexto, valorizar a arquitetura, compartilhar a responsabilidade e usar ferramentas automatizadas **com supervisão humana**.
