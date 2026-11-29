# Aula 2 — Fundamentos de Qualidade e Teste
slides: 02_Aula02_Fundamentos_de_Qualidade_e_Teste.pdf
lista: 01_lista_aula02_fundamentos.pdf

## Resumo

**Por que qualidade importa.** Therac-25 (overdose de radiação), Ariane 5 (voo 501, explodiu 40 s após o lançamento) e Knight Capital (US$ 440 milhões em menos de 1 hora). Nenhum desses casos teve um *algoritmo difícil* como causa. Um bom **processo de qualidade** teria evitado os três.

**Definições de qualidade**
- *Sanders (1994):* grau de satisfação das necessidades dos clientes, considerando todos os aspectos do produto.
- *IEEE 610 (1990):* grau em que o sistema, componente ou processo atende **(1) aos requisitos especificados** e **(2) às expectativas e necessidades do cliente/usuário**.

**Qualidade depende da perspectiva.** O desenvolvedor *prioriza* alguns atributos de qualidade e o cliente *gostaria* de outros. Se eles não coincidem, o produto tem baixa qualidade **para o cliente**; se coincidem, tem alta qualidade. A pergunta é sempre: *atende à sua necessidade?* (o exemplo dos carros: "qual é melhor? Depende!").

**Software com defeito pode ter qualidade? Sim, esse é o caso normal.** Todo software não trivial em produção tem defeitos conhecidos. A pergunta útil não é "tem defeito?", e sim:
- *Que* defeitos? Em *que parte* do sistema?
- Com que *frequência* se manifestam?
- Qual o *impacto* quando se manifestam?

Um desalinhamento numa tela pesa muito menos que um erro de cálculo na folha de pagamento.
→ **Qualidade se gerencia**: o trabalho é decidir onde investir esforço, e para decidir são necessárias **medidas**. Exemplo do *Zelda: Ocarina of Time 3D*: no remake, glitches conhecidos foram mantidos de propósito, porque o impacto era baixo ou fazia parte da experiência (speedruns).

**A qualidade do produto depende de 4 fatores:** qualidade do **processo**, **tecnologia** de desenvolvimento, qualidade das **pessoas** e **gerência** (custo e prazo).

Frases do professor: "Fazer é só uma vez, manter é para sempre"; "Você pode fazer certo ou fazer de novo".

**Gerência da qualidade**
| | Garantia da qualidade (QA) | Controle da qualidade (QC) |
|---|---|---|
| Natureza | **Preventiva** | **Detectiva** |
| O que faz | Define processo, padrão e critério **antes** | Examina o que foi produzido para ver se está **conforme** |

**Qualidade × teste.** A qualidade de software abrange a qualidade do processo e a qualidade do produto. Dentro da qualidade do produto ficam V&V, e dentro de V&V fica o **teste**.

**Teste de software:** toda atividade com o objetivo de **descobrir erros**. Faz parte do processo de desenvolvimento e **não garante** a detecção de erros. É a técnica dominante de melhoria da qualidade.
- Exemplo do carro: (1) abastecer, (2) dirigir 200 km = **ações**; (3) verificar se o consumo bate com o esperado = **asserção**.

**Os três eixos dos tipos de teste**
- **Fases:** unidade, integração, sistema.
- **Técnicas:** caixa-branca (estrutural), caixa-preta (funcional), mutação (baseada em defeitos).
- **Aspectos:** comportamento funcional, confiabilidade, usabilidade, desempenho, robustez.

**Automação:** diminui custos, diminui erros (na execução), facilita a **regressão** e apoia as técnicas (geração de dados de teste, oráculos).
- *Manual:* importante e encontra vários erros, mas é maçante, consome tempo e às vezes não é efetivo.
- *Automatizado:* um programa executa, acompanha e mostra resultados. Valida muitos casos rápido e serve para caixa-preta ou branca. É **mais caro no início, mas corta custos a longo prazo**. Normalmente é usado **junto com o manual**.

## Lista

### Q1
Segundo a definição do IEEE 610 (1990) vista em aula, qualidade é o grau em que um sistema, componente ou processo atende:

(a) ao critério de ausência total de defeitos conhecidos.
(b) aos atributos de qualidade priorizados pela equipe de desenvolvimento.
(c) aos requisitos especificados e às expectativas e necessidades do cliente ou usuário.
(d) somente aos requisitos especificados no contrato.
(e) aos padrões de codificação adotados pela organização.
>>>
**(c).** A definição tem duas partes: requisitos especificados **e** expectativas e necessidades do cliente. A (d) fica só com a primeira parte. A (a) contradiz a aula, já que todo software em produção tem defeitos. A (b) é justamente a armadilha da perspectiva do desenvolvedor.

### Q2
O sistema de folha de pagamento em produção tem dois defeitos conhecidos: um desalinhamento numa tela de consulta e um erro no cálculo de um desconto num caso específico. Segundo a aula, qual é a postura adequada?

(a) Corrigir primeiro o desalinhamento, que é mais simples, para reduzir a contagem de defeitos.
(b) Considerar o sistema sem qualidade enquanto houver qualquer defeito conhecido.
(c) Suspender o uso do sistema até que a suíte de teste seja refeita.
(d) Ignorar os dois, já que todo software não trivial em produção tem defeitos.
(e) Perguntar que defeitos são, em que parte do sistema estão, com que frequência se manifestam e qual o impacto quando se manifestam, e decidir a partir disso onde investir esforço.
>>>
**(e).** São as quatro perguntas úteis da aula ("qualidade se gerencia"). Nesse caso o erro de cálculo tem impacto muito maior e deve ser priorizado.

### Q3
Considere duas atividades de uma equipe. (I) Antes de o projeto começar, a equipe define o padrão de codificação e o critério de aceitação de cada entrega. (II) Ao fim de cada sprint, um revisor examina o código produzido para ver se ele segue o padrão. Como cada uma se classifica na gerência da qualidade?

(a) As duas são garantia da qualidade.
(b) Nenhuma das duas faz parte da gerência da qualidade, porque nenhuma executa o software.
(c) As duas são controle da qualidade.
(d) (I) é controle da qualidade, que é preventivo, e (II) é garantia da qualidade, que é detectiva.
(e) (I) é garantia da qualidade, que é preventiva, e (II) é controle da qualidade, que é detectivo.
>>>
**(e).** Garantia é preventiva: define processo, padrão e critério **antes**. Controle é detectivo: examina o que **foi produzido** para ver se está conforme.

### Q4
Sobre teste de software, qual afirmação está de acordo com a aula?

(a) Só conta como teste a execução automatizada por uma ferramenta.
(b) Quando bem planejado, o teste garante a detecção de todos os erros.
(c) O teste dispensa as revisões, por ser a técnica dominante de melhoria da qualidade.
(d) O teste tem o objetivo de descobrir erros, faz parte do processo de desenvolvimento e não garante a detecção de erros.
(e) O teste é uma atividade à parte, executada só depois que o desenvolvimento termina.
>>>
**(d).** É literalmente a definição do slide: toda atividade com o objetivo de descobrir erros, que é parte do processo de desenvolvimento e não garante a detecção de erros.

### Q5
No exemplo de como testar o consumo de um carro, os passos são: abastecer completamente, dirigir 200 km numa rodovia e verificar se o consumo está de acordo com o esperado. Qual passo corresponde à asserção do teste?

(a) Os três passos, porque todos fazem parte do teste.
(b) Escolher a rodovia em que o teste será feito.
(c) Dirigir 200 km na rodovia.
(d) Verificar se o consumo está de acordo com o consumo esperado.
(e) Abastecer o carro completamente.
>>>
**(d).** Os passos 1 e 2 são **ações**. A asserção compara o resultado obtido com o **esperado**.

### Q6
Vimos na aula que os tipos de teste podem ser organizados em três eixos: fases, técnicas e aspectos. Qual alternativa associa corretamente cada item ao seu eixo?

(a) Sistema como aspecto, caixa-branca como técnica e desempenho como fase.
(b) Unidade como fase, confiabilidade como técnica e caixa-preta como aspecto.
(c) Mutação como fase, sistema como técnica e funcional como aspecto.
(d) Unidade como técnica, caixa-preta como fase e usabilidade como aspecto.
(e) Integração como fase, mutação como técnica e robustez como aspecto.
>>>
**(e).** Fases: unidade, integração e sistema. Técnicas: caixa-branca, caixa-preta e mutação. Aspectos: funcional, confiabilidade, usabilidade, desempenho e robustez.

### Q7
Qual dos itens abaixo NÃO aparece na aula como consequência de automatizar o teste?

(a) Diminuir erros na execução dos testes.
(b) Dispensar o teste manual, que deixa de ser necessário.
(c) Diminuir custos.
(d) Facilitar o teste de regressão.
(e) Apoiar técnicas de teste, como a geração de dados de teste e os oráculos.
>>>
**(b).** A aula diz que o teste automatizado *normalmente é usado junto com o manual*. O manual "também é importante".

### Q8
Therac-25, Ariane 5 e Knight Capital são três casos de falha de software com consequências graves. A aula observa que nenhuma dessas falhas foi causada por um algoritmo difícil. Que conclusão se tira disso sobre o papel da qualidade no desenvolvimento de software?
>>>
Os desastres não vieram de problemas computacionalmente difíceis. Vieram de falhas de **processo**: projeto mal revisado (Therac-25), reaproveitamento de código sem verificar se valia no novo contexto (Ariane 5) e implantação de uma atualização defeituosa sem controle adequado (Knight Capital). A conclusão é que qualidade não é questão de talento algorítmico, e sim de **disciplina de processo**: revisões, testes, critérios de aceitação, gerência de configuração e de implantação. Um bom processo de qualidade teria evitado os três casos. Por isso a qualidade tem de fazer parte do desenvolvimento do começo ao fim, e não ser uma etapa opcional no final.

### Q9
Explique a frase "qualidade depende da perspectiva". Use o exemplo do desenvolvedor e do cliente que valorizam atributos de qualidade diferentes.
>>>
Um software tem vários atributos de qualidade (desempenho, usabilidade, segurança, manutenibilidade etc.). O desenvolvedor **prioriza** alguns deles, como código manutenível e desempenho, e o cliente **gostaria** de outros, como facilidade de uso e confiabilidade. Se o que a equipe priorizou não coincide com o que o cliente valoriza, o mesmo produto tem **baixa qualidade para o cliente**, mesmo bem feito tecnicamente. Se coincide, tem **alta qualidade para o cliente**. Assim, não existe "o melhor software" em termos absolutos, da mesma forma que não existe "o melhor carro": depende de atender à necessidade de quem usa. Por isso a definição do IEEE inclui as expectativas e necessidades do usuário, e não só os requisitos.

### Q10
A aula afirma que "qualidade se gerencia" e que, para tomar decisões, são necessárias medidas. Explique o que isso significa, partindo do fato de que todo software não trivial em produção tem defeitos conhecidos. Comente também o exemplo dos defeitos deixados de propósito no remake de Zelda: Ocarina of Time 3D.
>>>
Como todo software real tem defeitos, buscar "zero defeitos" não é um objetivo viável. O trabalho de qualidade passa a ser **decidir onde investir esforço** (corrigir, testar mais, revisar), priorizando pelo **tipo** do defeito, pela **parte** do sistema, pela **frequência** e pelo **impacto**. Para decidir isso de forma racional, e não por intuição, é preciso **medir**: quantos defeitos, onde se concentram, com que frequência ocorrem e qual o custo de cada um. No remake de Zelda: OoT 3D, a equipe conhecia alguns glitches do original e decidiu mantê-los, porque o impacto era baixo e, para a comunidade (speedrunners), eles faziam parte do jogo. Corrigir teria custo e risco sem benefício. É um exemplo de qualidade gerenciada: o defeito é conhecido, avaliado e mantido por decisão consciente.

### Q11
Na aula, a qualidade do produto aparece ligada a quatro outros fatores. Quais são eles? Cite pelo menos dois e dê um exemplo de como cada um afeta a qualidade do produto.
>>>
Os quatro fatores são: **qualidade do processo**, **tecnologia de desenvolvimento**, **qualidade das pessoas** e **gerência** (custo e prazo).
- *Processo:* se não há revisão de código nem testes de regressão, defeitos chegam à produção.
- *Pessoas:* uma equipe sem experiência no domínio (por exemplo, regras tributárias) escreve requisitos e código errados.
- *Tecnologia:* linguagem, frameworks e ferramentas de teste/CI adequados reduzem certas classes de defeitos. Tipagem forte, por exemplo, evita erros de tipo.
- *Gerência:* um prazo apertado demais faz cortar testes e revisões, e a qualidade cai (dívida técnica).

### Q12
Compare o teste manual e o teste automatizado quanto a custo, tempo e efetividade. Por que a aula recomenda usar os dois juntos?
>>>
- **Custo:** o manual tem custo inicial baixo, mas paga de novo a cada execução. O automatizado é **mais caro de criar**, mas **corta custos a longo prazo**, porque reexecutar é quase de graça.
- **Tempo:** o manual é lento e maçante. O automatizado valida um grande número de casos rapidamente e facilita a **regressão**.
- **Efetividade:** o manual às vezes não é efetivo (cansaço, falta de repetibilidade), mas permite explorar, julgar usabilidade e encontrar erros inesperados. O automatizado é repetível e diminui os erros de execução, mas só verifica o que foi programado para verificar.

Os dois se complementam: a automação cobre o repetitivo e a regressão, e o teste manual cobre exploração, usabilidade e cenários difíceis de automatizar. Por isso normalmente são usados juntos.
