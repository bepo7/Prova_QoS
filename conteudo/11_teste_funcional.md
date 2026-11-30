# Aulas 17 e 18 — Teste Funcional
slides: 13_Aulas17_18_Teste_Funcional.pdf
lista: 11_lista_aula17_18_teste_funcional.pdf

## Resumo

A pergunta da aula: **com quais dados eu testo?** Testar tudo está fora de alcance, então a saída é **dividir o domínio** e tirar **um representante de cada parte**. O critério é o que transforma a amostra numa escolha justificável.

**Teste funcional (caixa-preta):** deriva os requisitos de teste **da especificação**. O testador sabe **o que** o programa deve fazer, não **como**. *A especificação é a fonte do caso de teste **e também o oráculo**.*
- **Vantagens:** acha defeitos que o código não denuncia, **serve em todas as fases**, independe da linguagem e do paradigma e **expõe furos da especificação**.
- **Desvantagens:** **depende de uma boa especificação**, **não garante que trechos críticos do código sejam executados** e é difícil de quantificar e de gerar automaticamente.

| Abordagem | O testador vê |
|---|---|
| Caixa-preta | só a especificação e a interface |
| Caixa-branca | o código e a estrutura interna |
| **Caixa-cinza** | a especificação **mais parte da estrutura** (esquema do banco, API interna), comum na integração |

As três se somam.

### Particionamento em classes de equivalência
**Classe de equivalência:** conjunto de valores que o programa **deveria tratar do mesmo jeito**. Se um valor da classe revela um defeito, os outros revelariam o mesmo. Divide-se a **entrada e também a saída**.
Dois passos: (1) identificar as classes **válidas e inválidas** (é aqui que está o trabalho); (2) definir os casos.

| A condição de entrada... | Válidas | Inválidas |
|---|---|---|
| **1. estabelece um intervalo/quantidade** (ex.: senha de 1 a 8) | **1** | **2** (abaixo e acima) |
| **2. estabelece um conjunto de valores tratados de modos diferentes** (ônibus, caminhão, táxi, moto) | **1 por valor** | **1** (ex.: trailer) |
| **3. é lógica, sim/não** (contém @) | 1 | 1 |
| **4. a classe não é uniforme** | **divida** a classe e repita a análise | idem |

**Duas regras para montar os casos:**
- **Classes válidas:** um caso cobre **o maior número possível** de classes válidas de uma vez.
- **Classes inválidas:** **um caso por classe, sozinha**, por causa do **mascaramento**: o programa para no primeiro erro, e a validação da segunda classe inválida nunca roda. *Um caso de teste, um motivo de falha.*

**Exemplo do IMC** (e-mail, peso, altura → faixa): 11 classes de entrada geraram **8 casos** (o 1º cobre as 4 válidas). **Classes de saída** (baixo peso, normal, sobrepeso, obesidade, obesidade grave) acrescentam casos. *Sem classe de saída, o teste acerta a validação e erra a regra de negócio.*

| Condição de entrada (IMC) | Classes válidas | Classes inválidas |
|---|---|---|
| Tamanho T do e-mail | 5 ≤ T ≤ 100 **(1)** | T < 5 **(2)** e T > 100 **(3)** |
| E-mail contém @ | sim **(4)** | não **(5)** |
| Peso P | 1,0 ≤ P ≤ 999,9 **(6)** | P < 1,0 **(7)** e P > 999,9 **(8)** |
| Altura A | 0,10 ≤ A ≤ 9,99 **(9)** | A < 0,10 **(10)** e A > 9,99 **(11)** |

*Onze classes numeradas: o número amarra a classe ao caso de teste.* Um caso cobre (1), (4), (6) e (9) juntas; cada inválida ganha um caso só para ela (7 casos), o que dá 8.

| Classe de saída | Caso de teste (e-mail; peso; altura) | IMC |
|---|---|---|
| baixo peso (12) | jose@dasilva.com; 40,0; 1,60 | 15,6 |
| normal (13) | jose@dasilva.com; 63,4; 1,60 | 24,8 |
| sobrepeso (14) | jose@dasilva.com; 71,5; 1,60 | 27,9 |
| obesidade (15) | jose@dasilva.com; 85,2; 1,60 | 33,3 |
| obesidade grave (16) | jose@dasilva.com; 150,6; 1,81 | 46,0 |


**O critério não enxerga a implementação.** Uma implementação que compara o IMC **valor a valor** (`if (imc == 18.6)`) deixa buracos (entre 18,6 e 18,7) que **nenhum caso derivado da especificação** encontra, porque os mesmos casos servem para as duas implementações. Isso é trabalho para o **teste estrutural**.

### Análise do valor limite
Exige casos **nas fronteiras** de cada classe. **Complementa** o particionamento, não o substitui: o particionamento diz *quais* classes existem e o valor limite diz *onde* escolher o valor dentro delas. *Defeito gosta de fronteira: é lá que mora a troca de `<` por `≤`.*
| A condição | Valores a testar |
|---|---|
| intervalo de valores | **os dois limites e os dois valores logo fora** |
| quantidade de valores | a quantidade-limite, uma abaixo e uma acima |
| define classes de saída | as **entradas que produzem a saída no limite** |
| outra | criatividade para achar a fronteira escondida |
- Versão da disciplina para um campo de 1 a 100: **0, 1, 100, 101**. No exemplo do peso (1,0 a 999,9), a tabela da aula também lista os valores logo dentro: 0,9 / 1,0 / 1,1 / 999,8 / 999,9 / 1000,0.
- **Limite de saída:** é preciso fazer a conta ao contrário. IMC = 18,5 com altura 2,00 exige peso 74,0 (com 73,6 o IMC vira 18,4).

| Peso | Classe | Por que está na lista |
|---|---|---|
| 0,9 | inválida | logo abaixo do limite inferior |
| **1,0** | válida | o limite inferior |
| 1,1 | válida | logo acima do limite inferior |
| 999,8 | válida | logo abaixo do limite superior |
| **999,9** | válida | o limite superior |
| 1000,0 | inválida | logo acima do limite superior |

*Seis valores para uma condição que o particionamento cobria com três.*


### Tabela de decisão (grafo causa-efeito)
Particionamento e valor limite olham **um campo de cada vez**. Quando a **ação depende da combinação** de condições, usa-se a tabela de decisão. Todas as combinações dão **2ⁿ** (n condições).
1. **Separar condições** (perguntas sim/não) **de ações** (o que o sistema faz).
2. **Enumerar todas as combinações** (3 condições = 8).
3. **Juntar as colunas que não mudam a ação.** O **traço (–)** marca uma **condição que não importa** naquela regra.
4. **Cada regra (coluna) vira um caso de teste**, com valores concretos.

**As partes da tabela:** **condição** = cada linha de cima, uma pergunta de sim ou não sobre a entrada; **ação** = cada linha de baixo, o que o sistema faz; **regra** = cada coluna, uma combinação de respostas com as ações que ela dispara. O **X** marca a ação que a regra dispara e o **traço (–)** marca a condição que ali não importa. *A tabela é a regra de negócio em forma testável: uma coluna, um caso de teste.*

#### Exemplo da aula: política de frete (RF-07)

> A loja dá **frete grátis** para pedido de **200 reais ou mais** feito por **assinante**. Quando **só uma** das duas condições é atendida, o frete sai pela **metade**. Pedido abaixo de 200 reais, de cliente não assinante, paga frete **integral**. **Entrega expressa** paga frete **integral**, qualquer que seja o pedido ou o cliente.

**Passo 1: separar condições e ações.** Condições: C1 pedido de 200 ou mais, C2 cliente assinante, C3 entrega expressa. Ações: A1 frete grátis, A2 frete com metade do preço, A3 frete integral.

**Passo 2: enumerar todas as combinações** (3 condições → 2³ = 8 colunas, nenhuma fica de fora)

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| **C3** entrega expressa | S | S | S | S | N | N | N | N |
| **C1** pedido de 200 ou mais | S | S | N | N | S | S | N | N |
| **C2** cliente assinante | S | N | S | N | S | N | S | N |
| **A1** frete grátis | | | | | X | | | |
| **A2** frete com metade do preço | | | | | | X | X | |
| **A3** frete integral | X | X | X | X | | | | X |

**Passo 3: juntar o que não muda a ação.** As colunas 1 a 4 disparam a mesma ação e só diferem no que ali não importa, então viram a regra R1, com traço em C1 e C2.

| | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| **C3** entrega expressa | S | N | N | N | N |
| **C1** pedido de 200 ou mais | – | S | S | N | N |
| **C2** cliente assinante | – | S | N | S | N |
| **A1** frete grátis | | X | | | |
| **A2** frete com metade do preço | | | X | X | |
| **A3** frete integral | X | | | | X |

*Oito combinações, cinco regras, cinco casos de teste.*

**Passo 4: cada regra vira um caso de teste.** A regra responde S ou N; o caso precisa de um **valor concreto** em cada campo.

| Caso | Pedido | Cliente | Entrega | Esperado | Regra |
|---|---|---|---|---|---|
| CT1 | 80,00 | não assinante | expressa | frete integral | R1 |
| CT2 | 250,00 | assinante | padrão | frete grátis | R2 |
| CT3 | 250,00 | não assinante | padrão | metade do preço | R3 |
| CT4 | 80,00 | assinante | padrão | metade do preço | R4 |
| CT5 | 80,00 | não assinante | padrão | frete integral | R5 |

Em CT1, os dois traços de R1 viraram 80 reais e "não assinante" por escolha de quem testa. *Dá para dizer qual regra cada caso cobre.*

#### Exercício da aula: matrícula

> O sistema aceita a inscrição quando o aluno **cumpriu o pré-requisito**, **há vaga** e **não há choque de horário**. Sem vaga (com as outras duas atendidas), o aluno vai para a **lista de espera**. Com choque de horário, a inscrição é **recusada**. Sem o pré-requisito, a inscrição é **recusada**.

| | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| Pré-requisito cumprido | S | S | S | N |
| Sem choque de horário | S | S | N | – |
| Há vaga | S | N | – | – |
| Matrícula efetivada | X | | | |
| Lista de espera | | X | | |
| Recusa por choque de horário | | | X | |
| Recusa por pré-requisito | | | | X |

*Oito combinações, quatro regras. A ordem das condições segue a precedência:* sem pré-requisito, nada mais importa.
- **Compensa** quando a ação depende da combinação de 2+ condições, o requisito está em prosa ou é preciso rastrear qual regra cada caso cobre.
- **Não compensa** quando as condições têm muitos valores (vira classe de equivalência) ou são muitas (10 condições = 1024 colunas).

**Qual critério usar:** particionamento (intervalo, conjunto, condição de um campo), valor limite (um número separa dois comportamentos) e tabela de decisão (várias condições combinadas). Normalmente os três, em camadas.

**O que o teste funcional não vê:** trechos de código que nenhum caso alcança, defeitos da estrutura interna (o buraco 18,6–18,7) e caminhos que existem no código e não na especificação. *Cobrir a especificação inteira não significa cobrir o programa inteiro.*

## Lista

### Q1
Sobre o teste funcional, é correto afirmar:

(a) Ele deriva os requisitos de teste do código-fonte do programa.
(b) Ele garante que todos os trechos críticos do código sejam executados.
(c) Ele só pode ser aplicado no teste de unidade.
(d) Ele exige que o testador conheça a implementação para escolher as entradas.
(e) Ele deriva os requisitos de teste da especificação, e a especificação também serve de oráculo.
>>>
**(e).** A (b) é justamente uma desvantagem do teste funcional (ele **não** garante).

### Q2
A especificação diz que a idade do cliente deve estar entre 18 e 65 anos. Pelas diretrizes do particionamento, quantas classes de equivalência essa condição gera?

(a) Duas válidas e uma inválida. (b) Uma válida e duas inválidas. (c) Seis classes, uma para cada valor limite. (d) 48 válidas, uma por idade, e duas inválidas. (e) Uma válida e uma inválida.
>>>
**(b).** Diretriz 1 (intervalo): válida 18 ≤ idade ≤ 65; inválidas < 18 e > 65.

### Q3
A forma de pagamento deve ser pix, boleto ou cartão, e o programa trata cada uma de um jeito diferente. Quantas classes de equivalência essa condição gera?

(a) Três válidas e três inválidas. (b) Uma válida e duas inválidas. (c) Uma válida e uma inválida. (d) Uma válida e três inválidas. (e) Três válidas e uma inválida.
>>>
**(e).** Diretriz 2: uma válida por valor tratado de forma diferente e uma inválida (ex.: "cheque").

### Q4
Por que não se deve cobrir duas classes de equivalência inválidas no mesmo caso de teste?

(a) Porque o programa costuma parar no primeiro erro, e a validação da segunda classe nunca é exercitada: é o mascaramento.
(b) Porque o JUnit não aceita dois valores inválidos no mesmo teste.
(c) Porque o caso de teste ficaria com resultado esperado duplo.
(d) Porque isso aumenta o número de casos de teste.
(e) Porque classes inválidas não precisam de caso de teste.
>>>
**(a).**

### Q5
Um campo inteiro aceita valores de 1 a 100. Na versão da análise do valor limite adotada na disciplina, quais valores devem ser testados?

(a) 1 e 100. (b) -1, 0, 101 e 102. (c) 0, 1, 100 e 101. (d) 0, 1, 2, 99, 100 e 101. (e) 1, 50 e 100.
>>>
**(c).** "Os dois limites e os dois valores logo fora deles."

### Q6
Na calculadora de IMC (peso dividido pelo quadrado da altura), a faixa normal vai até 24,9 e o sobrepeso começa em 25,0. Para testar a saída exatamente no limite de 25,0 com altura de 2,00 m, qual peso deve ser informado?

(a) 125,0 kg (b) 50,0 kg (c) 104,0 kg (d) 92,5 kg (e) 100,0 kg
>>>
**(e) 100,0 kg.** IMC = P / A², então P = 25,0 × 2,00² = 25 × 4 = **100**.

### Q7
Uma regra de negócio depende de quatro condições de sim ou não. Quantas combinações a tabela de decisão completa tem, antes de qualquer redução?

(a) 4 (b) 8 (c) 12 (d) 16 (e) 24
>>>
**(d) 16** = 2⁴.

### Q8
Numa tabela de decisão, o que significa o traço numa célula de condição?

(a) Que a combinação é impossível.
(b) Que a condição não importa para aquela regra: qualquer resposta leva à mesma ação.
(c) Que a ação não deve ser executada.
(d) Que a condição ainda não foi testada.
(e) Que a condição é falsa.
>>>
**(b).**

### Q9
O testador conhece a especificação e também o esquema do banco de dados e o contrato da API interna do sistema. Como a aula chama essa abordagem?

(a) Caixa-preta. (b) Caixa-branca. (c) Teste de mutação. (d) Teste de aceitação. (e) Caixa-cinza.
>>>
**(e) Caixa-cinza.**

### Q10
Um defeito comum é escrever > no lugar de >= na comparação que separa duas faixas de preço. Qual critério procura especificamente esse tipo de defeito?

(a) Análise do valor limite. (b) Tabela de decisão. (c) Teste de aceitação. (d) Teste de fumaça. (e) Particionamento em classes de equivalência.
>>>
**(a) Análise do valor limite.**

### Q11
Um sistema acadêmico tem a seguinte especificação para o cadastro de senha: *A senha deve ter de 8 a 20 caracteres e conter ao menos um dígito. O tipo de conta deve ser aluno, professor ou técnico, e cada tipo recebe permissões diferentes. Entradas inválidas geram mensagem de erro.*

(a) Monte a tabela de classes de equivalência, válidas e inválidas, numerando cada classe. (b) Projete os casos de teste seguindo as duas regras vistas em aula, e indique as classes cobertas por cada caso.
>>>
**(a)**
| Condição | Válidas | Inválidas |
|---|---|---|
| Tamanho T da senha (intervalo) | 8 ≤ T ≤ 20 **(1)** | T < 8 **(2)**; T > 20 **(3)** |
| Contém dígito (lógica) | sim **(4)** | não **(5)** |
| Tipo de conta (conjunto tratado diferente) | aluno **(6)**; professor **(7)**; técnico **(8)** | outro, ex. "visitante" **(9)** |

**(b)** As classes válidas se acumulam; as inválidas vão uma por caso, com todos os outros campos válidos.
| CT | Senha | Tipo | Esperado | Classes |
|---|---|---|---|---|
| CT1 | `segredo1` (8) | aluno | conta criada com permissões de aluno | (1)(4)(6) |
| CT2 | `segredo1` | professor | conta com permissões de professor | (1)(4)(7) |
| CT3 | `segredo1` | técnico | conta com permissões de técnico | (1)(4)(8) |
| CT4 | `abc1` (4) | aluno | erro: tamanho | (2) |
| CT5 | `senhamuitolonga12345x` (21, com dígito) | aluno | erro: tamanho | (3) |
| CT6 | `semdigito` (9, sem dígito) | aluno | erro: falta dígito | (5) |
| CT7 | `segredo1` | visitante | erro: tipo inválido | (9) |

Como cada tipo de conta é uma classe válida separada, são precisos 3 casos válidos para cobrir (6), (7) e (8).

### Q12
Aplique a análise do valor limite à condição de tamanho da senha da questão anterior, de 8 a 20 caracteres. Que valores testar, e em qual classe cada um cai?
>>>
Os dois limites e os dois valores logo fora (todos com pelo menos um dígito e um tipo válido, para isolar o tamanho):
| Tamanho | Classe | Esperado |
|---|---|---|
| **7** | inválida (2), T < 8 | erro |
| **8** | válida (1), limite inferior | aceita |
| **20** | válida (1), limite superior | aceita |
| **21** | inválida (3), T > 20 | erro |

Opcionalmente, também os valores logo dentro (9 e 19), como na tabela do peso da aula. Vale ainda pensar na senha vazia (0), que pode seguir outro caminho no código.

### Q13
A biblioteca tem a seguinte regra de empréstimo: *Livro de consulta local nunca sai da biblioteca. Para os demais livros, o leitor com multa pendente tem o empréstimo negado por multa, mesmo que já esteja no limite de livros. O leitor sem multa que já tem três livros emprestados tem o empréstimo negado por limite. Nos outros casos, o empréstimo é realizado.*

(a) Separe condições e ações. (b) Monte a tabela de decisão reduzida, usando o traço. (c) Escreva um caso de teste por regra.
>>>
**(a)** Condições: **C1** o livro é de consulta local? **C2** o leitor tem multa pendente? **C3** o leitor já tem três livros emprestados?
Ações: **A1** negar (livro de consulta), **A2** negar por multa, **A3** negar por limite, **A4** realizar o empréstimo.

**(b)** São 2³ = 8 combinações, reduzidas a **4 regras**. A ordem das condições segue a precedência.
| | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| C1 consulta local | S | N | N | N |
| C2 multa pendente | – | S | N | N |
| C3 três livros | – | – | S | N |
| A1 negado: consulta local | X | | | |
| A2 negado por multa | | X | | |
| A3 negado por limite | | | X | |
| A4 empréstimo realizado | | | | X |

**(c)**
- **CT1 (R1):** livro de consulta local, leitor sem multa e com 0 livros → **negado (consulta local)**. Os traços viraram valores concretos à escolha.
- **CT2 (R2):** livro comum, leitor **com multa** e **com 3 livros** → **negado por multa** (verifica a precedência da multa sobre o limite, como diz o "mesmo que já esteja no limite").
- **CT3 (R3):** livro comum, sem multa, com 3 livros → **negado por limite**.
- **CT4 (R4):** livro comum, sem multa, com 1 livro → **empréstimo realizado**.

### Q14
No exemplo do IMC, onze classes de equivalência de entrada geraram oito casos de teste. A aula diz que, sem classes de saída, "o teste acerta a validação e erra a regra de negócio". Explique essa frase. Depois explique por que nenhum caso de teste derivado da especificação encontraria a implementação que compara o IMC valor a valor e deixa um buraco entre 18,6 e 18,7.
>>>
As 11 classes de entrada tratam só da **validação dos campos** (tamanho e formato do e-mail, faixa do peso, faixa da altura). Dos 8 casos, 7 testam entradas inválidas e **apenas 1** chega ao cálculo, caindo na faixa "baixo peso". A **regra de negócio**, que é classificar o IMC em 5 faixas, quase não é exercitada: um defeito na faixa "sobrepeso" ou "obesidade" passaria despercebido. Por isso é preciso **particionar também o domínio de saída** (uma classe por faixa, casos 12 a 16) e aplicar **valor limite na saída** (18,5; 25,0; 30,0; 40,0).

**O buraco 18,6–18,7:** o teste funcional deriva os casos **da especificação**, que é a mesma para a implementação correta (`if (imc < 18.5) ... else if (imc < 25.0)`) e para a defeituosa (`if (imc == 18.5) ...; if (imc == 18.6) ...`). Os mesmos casos servem para as duas, e os valores escolhidos (representantes e limites, como 18,5 e 25,0) são justamente os que a implementação "valor a valor" acerta. Nada na especificação diz que 18,65 é um valor especial, então nenhum critério funcional o escolheria. O defeito está na **estrutura interna** e só um critério que olha o código (teste **estrutural**, aulas 20–21) o revelaria. *Cobrir a especificação inteira não significa cobrir o programa inteiro.*

### Q15
Se os critérios funcionais saem da especificação, o que acontece com o teste quando a especificação está errada ou incompleta? Discuta o lado negativo e o lado positivo, usando um dos exemplos da aula.
>>>
**Lado negativo:** o teste herda o erro. Como a especificação é a fonte dos casos **e o oráculo**, se ela estiver errada o teste vai **confirmar o comportamento errado** (o programa "passa" fazendo a coisa errada). Se estiver incompleta, partes do comportamento simplesmente não terão casos. Exemplo: no frete (RF-07), se a especificação esquecesse a frase "entrega expressa paga frete integral", nenhum caso cobriria essa combinação e o defeito passaria. O teste funcional **depende de uma boa especificação**.

**Lado positivo:** **o próprio ato de projetar os casos expõe os furos da especificação**. Ao montar a tabela de decisão do frete, enumerando as 8 combinações, aparece logo quando uma combinação não tem ação definida ou tem duas ações conflitantes (por exemplo, "e se for expresso **e** assinante com pedido ≥ 200?"), e a pergunta volta ao cliente **antes** de virar código. O mesmo acontece no particionamento: ao perguntar "o que acontece com um e-mail de 101 caracteres?", o testador descobre que a especificação não dizia. Por isso o teste funcional é também uma forma de **validar e revisar a especificação**, e encontra defeitos que o código não denuncia.
