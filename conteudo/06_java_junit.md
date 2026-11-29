# Aula 8 — Java essencial para teste e Introdução ao JUnit
slides: 07_Aula08-1_Java_essencial_para_teste.pdf; 08_Aula08_Introducao_ao_JUnit.pdf
lista: 06_lista_aula08_java_junit.pdf

## Resumo

**Java para quem vem de Python**
- **Tipagem estática:** o tipo é da **variável**, e o compilador verifica antes de rodar. Em teste, isso é vantagem: o erro de tipo aparece na hora.
- `;` fecha comando, `{}` delimitam bloco (a indentação não importa para o compilador), `else if` (não existe `elif`) e os parênteses na condição são obrigatórios.
- Tipos: `int`/`long`, `double` (o padrão), `boolean` (`true`/`false`), `String` (aspas duplas), `char` (aspas simples), `List<T>`/`ArrayList<T>`, `Map<K,V>` e `null`.
- **Generics:** `List<Produto>`. Sem eles, tudo sai como `Object`.
- Visibilidade `public`/`private` imposta pelo compilador; o tipo de retorno vem antes do nome; `void`; `this` = `self`.
- **Convenções:** PascalCase para classes e camelCase para métodos e campos. **Uma classe `public` precisa estar num arquivo de mesmo nome.** A classe de teste se chama `XxxTest`.
- `&&` (and), `||` (or), `!` (not). O `for` clássico e o **for-each** `for (Produto p : itens)`.

**As armadilhas (caem na prova!)**
1. **`==` em String compara referência; `.equals()` compara conteúdo.** `new String("teste") == new String("teste")` dá **false**, e `.equals` dá **true**. Para tipos primitivos, `==` compara valor normalmente.
2. **Divisão inteira:** `5 / 2` é **2**. `double m = 5 / 2;` dá **2.0**, porque a divisão acontece entre inteiros *antes* da conversão. Basta um operando ser double (`5.0 / 2`) para dar 2.5.
3. **NullPointerException** ao chamar um método numa referência `null`.
4. Esquecer o `;`.
5. Nome do arquivo diferente do nome da classe pública.

**Exceções:** `throw` (raise) e `try/catch` (except). **Exceção verificada** (ex.: `IOException`): o método declara `throws`, e **quem chama é obrigado a tratar ou repassar**. Em teste, o costume é declarar **`throws Exception`** no método de teste.

**Onde o código mora:**
- `src/main/java/br/ufrj/cos482/Produto.java` (produção)
- `src/test/java/br/ufrj/cos482/ProdutoTest.java` (teste)

O pacote espelha o diretório. O teste fica **no mesmo pacote** da classe testada, o que lhe dá **acesso aos membros não privados**.

**static / import static:** um membro `static` pertence à classe. O `@BeforeAll` precisa, por padrão, ser **static**, porque roda uma vez sem instância da classe. Com `import static ...Assertions.assertEquals` dá para escrever só `assertEquals(...)`.

**Lambda:** `() -> new Calculadora().divisao(1, 0)`. A lambda **adia a execução**: o código só roda quando o `assertThrows` executa a lambda, e assim ele consegue observar a exceção. Sem a lambda, a exceção estouraria antes de o assert ser chamado.

**Anatomia de um teste (preparar, agir, verificar, ou Arrange-Act-Assert):**
```java
@Test
void testSoma() {
    Calculadora calc = new Calculadora();  // prepara
    int obtido = calc.soma(2, 3);          // age
    assertEquals(5, obtido);               // verifica
}
```
O método de teste não tem parâmetros nem retorno. A anotação **`@Test`** é o que o marca.

**JUnit:** criado em 1997 por **Erich Gamma e Kent Beck**. Hoje é usado também para testes de integração e de sistema, e se integra a IDEs, Maven e Gradle.

**Ciclo de vida (JUnit 5 / JUnit 4)**
| JUnit 5 | JUnit 4 | Quando |
|---|---|---|
| `@BeforeAll` | `@BeforeClass` | **uma vez** antes de todos os testes (static) |
| `@BeforeEach` | `@Before` | antes de **cada** teste |
| `@Test` | `@Test` | o caso de teste |
| `@AfterEach` | `@After` | depois de **cada** teste |
| `@AfterAll` | `@AfterClass` | **uma vez** depois de todos |

Com 3 testes: BeforeAll roda 1×, BeforeEach 3×, AfterEach 3× e AfterAll 1×. **Uma nova instância da classe de teste por teste**, portanto testes isolados.

**Asserções:** `assertEquals(esperado, obtido)`. **O esperado vem primeiro.** Trocar a ordem não muda o resultado, mas **inverte a mensagem** de erro ("expected 18 but was 20"). Outras: `assertTrue/False`, `assertNull/NotNull`, `assertSame/NotSame` (mesma instância), `assertArrayEquals`, `fail`. Só no JUnit 5: **`assertAll`** (agrupa as asserções e reporta todas as falhas juntas), `assertIterableEquals`, `assertLinesMatch`, `assertNotEquals`, **`assertThrows`**, `assertTimeout` (não aborta) e `assertTimeoutPreemptively` (aborta). Bibliotecas de terceiros: Hamcrest, AssertJ, Truth.

**De pytest para JUnit 5**
| pytest | JUnit 5 |
|---|---|
| `test_` no nome | `@Test` |
| `assert x == y` | `assertEquals(esperado, obtido)` |
| `with pytest.raises(E)` | `assertThrows(E.class, () -> ...)` |
| `@pytest.fixture` | `@BeforeEach` |
| `@pytest.mark.parametrize` | `@ParameterizedTest` + `@CsvSource` |

## Lista

### Q1
O que o trecho abaixo imprime?
```java
String a = new String("teste");
String b = new String("teste");
System.out.println(a == b);
System.out.println(a.equals(b));
```
(a) true e false (b) O trecho não compila. (c) false e false (d) false e true (e) true e true
>>>
**(d) false e true.** `==` compara as **referências** (são dois objetos distintos), e `.equals` compara o **conteúdo**.

### Q2
Qual é o valor de m depois da linha abaixo?
```java
double m = 5 / 2;
```
(a) 0.5 (b) O trecho não compila. (c) 2.5 (d) 2.0 (e) 3.0
>>>
**(d) 2.0.** `5 / 2` é uma divisão **inteira** e dá 2. Só depois o resultado é convertido para double, virando 2.0.

### Q3
No JUnit 5, qual anotação marca um método que é executado uma única vez antes de todos os testes da classe e que, por padrão, precisa ser static?

(a) @AfterAll (b) @BeforeAll (c) @BeforeEach (d) @Test (e) @Before
>>>
**(b) @BeforeAll.** `@Before` é a anotação do JUnit 4 e equivale ao `@BeforeEach`.

### Q4
Uma classe de teste tem um método @BeforeAll, um @BeforeEach, um @AfterEach, um @AfterAll e três métodos @Test. Ao executar a classe, quantas vezes rodam o @BeforeAll e o @BeforeEach, respectivamente?

(a) 1 e 4 (b) 1 e 1 (c) 1 e 3 (d) 3 e 3 (e) 3 e 1
>>>
**(c) 1 e 3.**

### Q5
Um aluno escreveu `assertEquals(obtido, esperado)`, com os argumentos trocados. O que acontece?

(a) O resultado do teste não muda, mas a mensagem de erro, quando o teste falha, sai invertida.
(b) O teste passa a passar sempre.
(c) O JUnit corrige a ordem automaticamente.
(d) O teste deixa de compilar.
(e) O teste passa a falhar sempre.
>>>
**(a).**

### Q6
Por que a verificação de exceção é escrita com uma lambda, como abaixo?
```java
assertThrows(ArithmeticException.class,
             () -> new Calculadora().divisao(1, 0));
```
(a) Porque a lambda adia a execução do código: ele só roda quando assertThrows o executa, e assim a exceção pode ser observada.
(b) Porque o JUnit 5 não aceita chamar métodos diretamente dentro de asserções.
(c) Porque a lambda torna o teste mais rápido.
(d) Porque a lambda captura a exceção e impede que o teste falhe.
(e) Porque divisao é um método static.
>>>
**(a).**

### Q7
O método carregar, da classe sob teste, declara throws IOException, que é uma exceção verificada. O que acontece com o método de teste que chama carregar?

(a) Ele precisa ser static.
(b) Ele precisa tratar a exceção ou repassá-la, e em teste o costume é declarar throws Exception na assinatura do método de teste.
(c) Ele não pode chamar carregar, porque testes não podem lançar exceção.
(d) Nada: exceções verificadas não afetam o teste.
(e) Ele precisa obrigatoriamente usar assertThrows.
>>>
**(b).** Se a exceção ocorrer, o JUnit marca o teste como erro.

### Q8
Onde fica o teste da classe br.ufrj.cos482.Produto, num projeto organizado como visto em aula, e por que ele fica no mesmo pacote?

(a) No mesmo arquivo Produto.java, numa segunda classe pública.
(b) Em src/main/java/br/ufrj/cos482/ProdutoTest.java, para ser compilado junto com o código de produção.
(c) Em src/test/java/ProdutoTest.java, fora de pacote, para não poluir o código.
(d) Em qualquer pasta, porque o pacote não precisa espelhar o diretório.
(e) Em src/test/java/br/ufrj/cos482/ProdutoTest.java, no mesmo pacote, o que lhe dá acesso aos membros não privados de Produto.
>>>
**(e).**

### Q9
Considere o teste abaixo, do exemplo do carro.
```java
@Test
public void testaConsumo() {
    Carro c = new Carro(45);
    c.abastecer(c.getCapacidadeTanque());
    c.dirigir(200);
    Assertions.assertEquals(20, c.ultimoConsumo());
}
```
(a) Separe o teste em preparar, agir e verificar. (b) Que relação ele tem com o teste de consumo de carro descrito na aula 2? (c) Se ultimoConsumo() devolver 18, o que o JUnit informa, e o que o teste diz sobre a classe Carro?
>>>
**(a)**
- **Preparar:** `Carro c = new Carro(45);` e `c.abastecer(c.getCapacidadeTanque());` (cria o carro e enche o tanque).
- **Agir:** `c.dirigir(200);`
- **Verificar:** `assertEquals(20, c.ultimoConsumo());`

**(b)** É a automatização do teste da Aula 2: "abasteça completamente, dirija 200 km na rodovia e verifique se o consumo está de acordo com o esperado". Os dois primeiros passos são as **ações** (preparar e agir), e o terceiro é a **asserção**. O valor 20 é o resultado esperado e a asserção faz o papel de **oráculo**.

**(c)** O teste **falha** e o JUnit informa algo como `AssertionFailedError: expected: <20> but was: <18>`, apontando a linha da asserção. Isso indica uma **falha**: para essa entrada, `Carro` não produziu o consumo esperado. Pode haver um defeito em `dirigir`, `abastecer` ou `ultimoConsumo`, ou o valor esperado de 20 pode estar errado. Para descobrir qual, é preciso **depurar**. O teste revela a falha, mas não localiza o defeito.

### Q10
Um colega escreveu `assertTrue(nome == "Ana")` para verificar o nome devolvido por um método. O teste às vezes passa e às vezes falha, sem que o código mude. Explique o problema e diga qual asserção ele deveria usar.
>>>
Em Java, `==` entre objetos compara **referências** (se são o mesmo objeto na memória), e não o conteúdo. Às vezes as duas strings acabam sendo a mesma instância, por exemplo porque literais são "internados" no *string pool*, e o teste passa. Quando o método constrói a String de outro jeito (concatenação, leitura de arquivo ou banco, `new String`), é outro objeto com o mesmo conteúdo, e o teste falha. Por isso ele é "instável" sem que o código mude. Ele deveria comparar o conteúdo com **`assertEquals("Ana", nome)`**, que usa `.equals()` e ainda gera uma mensagem de erro útil ("expected: <Ana> but was: <...>"). `assertTrue("Ana".equals(nome))` também funciona, mas dá mensagens piores.

### Q11
Numa classe de teste, cada um dos seis métodos @Test começa criando um Carrinho e adicionando o mesmo Produto. Como o ciclo de vida do JUnit ajuda a eliminar essa repetição? Por que é importante que cada teste comece com um Carrinho novo, e não com o carrinho deixado pelo teste anterior?
>>>
Basta mover a preparação comum para um método anotado com **`@BeforeEach`**, que o JUnit executa **antes de cada** `@Test`:
```java
private Carrinho carrinho;

@BeforeEach
void setUp() {
    carrinho = new Carrinho();
    carrinho.adicionar(new Produto("caneta", 2.50));
}
```
Os seis testes passam a usar o campo `carrinho` já pronto. O `@BeforeAll` **não** serviria, porque criaria um único carrinho compartilhado.

É importante que cada teste comece com um carrinho **novo** para garantir **isolamento e independência**. Se um teste herdasse o carrinho modificado pelo anterior (com um item a mais ou removido), o resultado passaria a depender da **ordem de execução**, que o JUnit não garante. Surgiriam testes que passam sozinhos e falham juntos, ou falhas em cascata. Também ficaria difícil saber a causa de uma falha. Cada teste precisa ter pré-condições conhecidas e ser repetível.

### Q12
Um colega que vem do pytest pergunta como fazer três coisas no JUnit 5: uma fixture, um teste parametrizado e a verificação de que uma exceção foi lançada. Indique o recurso do JUnit para cada uma.
>>>
- **Fixture:** método com **`@BeforeEach`** (ou `@BeforeAll` para algo caro e compartilhado), com a limpeza em `@AfterEach`/`@AfterAll`.
- **Teste parametrizado:** **`@ParameterizedTest`** junto com uma fonte de dados, como **`@CsvSource`** (ou `@ValueSource`, `@MethodSource`). Exemplo: `@CsvSource({"2,3,5", "0,0,0"}) void soma(int a, int b, int esperado)`.
- **Exceção:** **`assertThrows(TipoDaExcecao.class, () -> codigo())`**, que ainda devolve a exceção para verificar a mensagem.
