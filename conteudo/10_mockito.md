# Aula 13 — Mockito
slides: 12_Aula13_Mockito.pdf
lista: 10_lista_aula13_mockito.pdf

## Resumo

**Mockito:** biblioteca Java que **cria dublês** a partir de uma interface ou classe, **em tempo de execução**. Programa as respostas e **verifica as chamadas** recebidas. A versão 5 exige Java 11+. Dependência: `mockito-junit-jupiter` (escopo `test`). Imports: `import static org.mockito.Mockito.*;`

**API essencial**
```java
List<String> lista = mock(List.class);           // padrão: null, 0 ou false
when(lista.get(0)).thenReturn("Mockito");        // get(0) → "Mockito"; get(1) → null
when(lista.get(0)).thenThrow(new RuntimeException("Erro"));
when(lista.size()).thenReturn(1, 2);             // 1, 2, 2, 2... (o último se repete)
doThrow(new IllegalStateException()).when(lista).clear();  // métodos void: ordem invertida
verify(lista).add("Mockito");                    // exatamente 1 chamada (= times(1))
verify(lista, times(2)).add("x");
verify(lista, never()).clear();
verify(lista, atLeast(1)).add("x");  // também atMost(n)
when(lista.get(anyInt())).thenReturn("qualquer");
verify(email).enviar(eq("ana@ufrj.br"), anyString());  // se um argumento usa matcher, TODOS precisam usar
```
- **Mock sem `when`:** os métodos devolvem o **valor padrão**: `null` para objetos, `0` para números e **`false` para boolean** (então `isEmpty()` devolve false, mesmo com `size()` = 0).
- **`when` programa a resposta; `verify` cobra a chamada.**
- Para métodos **void** não dá para usar `when(lista.clear())` (não compila), então se usa `doThrow / doNothing / doReturn(...).when(mock).metodo()`.

**Valor (estado) → `assertEquals`. Chamada (interação) → `verify`.** Exemplo: "o pedido deu 500 reais e o e-mail foi enviado" vira `assertEquals(500, valor)` mais `verify(email).enviar(...)`.

**Exemplo da classe `Jogo`:**
- Problemas de testabilidade: `Jogo` **cria as dependências com `new`** (não há como trocar o `Dado`), o resultado depende de **sorteio** (o teste não é repetível) e `jogarRodada` é **void**, com o estado escondido no `Jogador`. *Não é o Mockito que falta, é a classe que não deixa ninguém entrar.*
- **Refatoração (injeção de dependência):** as dependências entram **pelo construtor** e o método **devolve o valor**.
```java
@Test
void rodadaComSeisDaBonus() {
    Dado dado = mock(Dado.class);
    Jogador jogador = mock(Jogador.class);
    when(dado.rolar()).thenReturn(6);
    Jogo jogo = new Jogo(dado, jogador);
    assertEquals(6, jogo.jogarRodada());
    verify(jogador).adicionarPontos(6);
    verify(jogador).adicionarPontos(5);           // bônus
}
// sem bônus: thenReturn(3) ... verify(jogador, never()).adicionarPontos(5);
```
- **Com anotações:** `@ExtendWith(MockitoExtension.class)`, `@Mock Dado dado;`, `@Mock Jogador jogador;` e **`@InjectMocks Jogo jogo;`** (monta o objeto sob teste **com os dublês declarados**).

**Testabilidade:** o quanto o software permite estabelecer critérios de teste e verificá-los (na ISO 25010 é subcaracterística de **manutenibilidade**).
- **Aumenta:** dependência **explícita** (pelo construtor), método que **devolve resultado**, pouco estado global.
- **Diminui:** `new` dentro da classe, **singleton**, **tempo** (`LocalTime.now()`) e **aleatoriedade** (`Random`) escondidos.
- *Código difícil de testar costuma ser código difícil de mudar. É dívida técnica.*

**Cuidados**
- **Não mocke o que você não escreveu:** **envolva a biblioteca de terceiros numa classe sua** (adapter/wrapper) e mocke essa classe.
- **Não mocke objeto de valor:** criar um `Produto` de verdade é mais simples.
- **Dublê demais** afasta o teste do comportamento real e esconde defeitos de integração. *Se um teste precisa de sete mocks, o problema está no projeto da classe.*

## Lista

### Q1
Considere o trecho abaixo, sem nenhum when.
```java
List<String> lista = mock(List.class);
int a = lista.size();
String b = lista.get(0);
boolean c = lista.isEmpty();
```
Quais são os valores de a, b e c?

(a) 0, null e true. (b) 0, "" e true. (c) 0, null e false. (d) 1, null e false. (e) O trecho lança exceção, porque nada foi programado.
>>>
**(c) 0, null e false.** O mock não tem lógica nenhuma. Cada método devolve o padrão do seu tipo (int → 0, objeto → null, boolean → **false**). A pegadinha é achar que `isEmpty()` seria coerente com `size() == 0`.

### Q2
```java
List<String> lista = mock(List.class);
when(lista.get(0)).thenReturn("Mockito");
lista.get(0);
lista.get(1);
```
Qual é o resultado das duas últimas linhas?

(a) null e "Mockito". (b) "Mockito" e "Mockito". (c) null e null. (d) "Mockito" e uma exceção. (e) "Mockito" e null.
>>>
**(e) "Mockito" e null.** Ninguém programou `get(1)`.

### Q3
```java
when(lista.size()).thenReturn(1, 2);
lista.size();
lista.size();
lista.size();
```
O que devolvem as três chamadas a size()?

(a) 1, 2 e 1. (b) 1, 2 e 2. (c) 1, 2 e uma exceção. (d) 1, 2 e 0. (e) 1, 1 e 1.
>>>
**(b) 1, 2 e 2.** O último valor se repete.

### Q4
O teste executa a unidade e depois chama `verify(lista).add("Mockito")`. Em que situação essa verificação passa?

(a) Quando add("Mockito") foi chamado exatamente uma vez.
(b) Quando add("Mockito") nunca foi chamado.
(c) Quando add("Mockito") foi chamado pelo menos uma vez, qualquer que seja o número de chamadas.
(d) Sempre, porque verify só imprime as chamadas.
(e) Quando add foi chamado com qualquer argumento.
>>>
**(a).** Sem argumento de quantidade, `verify` equivale a `times(1)`. Para "pelo menos uma vez", use `atLeast(1)`.

### Q5
O teste precisa conferir duas coisas: que o pedido deu 500 reais e que o e-mail de confirmação foi enviado. Que comando usar para cada uma?

(a) thenReturn para o valor e never para o e-mail.
(b) assertEquals para os dois.
(c) when para o valor e when para o e-mail.
(d) assertEquals para o valor e verify para o e-mail.
(e) verify para o valor e assertEquals para o e-mail.
>>>
**(d).** O valor é **estado**, então `assertEquals`. O envio é **interação**, então `verify`.

### Q6
Numa classe de teste com `@ExtendWith(MockitoExtension.class)`, o que faz a anotação `@InjectMocks` no campo `Jogo jogo`?

(a) Verifica todas as interações com Jogo ao fim do teste.
(b) Impede que Jogo crie as próprias dependências com new.
(c) Substitui o construtor de Jogo por um stub.
(d) Monta o objeto sob teste, Jogo, com os dublês declarados com @Mock.
(e) Cria um mock de Jogo.
>>>
**(d).** Quem cria os mocks é o `@Mock`.

### Q7
Qual das características abaixo aumenta a testabilidade de uma classe?

(a) Ter métodos void que escondem o resultado no estado interno.
(b) Usar um singleton global para acessar o banco.
(c) Criar as dependências com new dentro da própria classe.
(d) Receber as dependências pelo construtor.
(e) Sortear valores com Random dentro do método.
>>>
**(d).** Todas as outras diminuem a testabilidade.

### Q8
```java
public class Saudacao {
    public String mensagem(String nome) {
        int hora = LocalTime.now().getHour();
        if (hora < 12) {
            return "Bom dia, " + nome;
        }
        return "Boa tarde, " + nome;
    }
}
```
(a) Por que é difícil escrever um teste repetível para o caso "Bom dia"? (b) Que mudança no projeto da classe torna o teste possível? (c) Que tipo de dublê você usaria no teste, e por quê? Não é preciso escrever o código.
>>>
**(a)** A hora vem de `LocalTime.now()`, uma dependência **escondida** do relógio do sistema. O resultado depende de **quando** o teste roda: de manhã devolve "Bom dia", à tarde "Boa tarde". O teste não é **repetível** (passa ou falha conforme o horário, ou seja, é flaky) e o teste não controla a entrada.

**(b)** **Injetar a dependência do tempo.** A classe passa a receber pelo construtor um `Relogio` (interface própria com `int hora()`) ou um `java.time.Clock`, e usa `LocalTime.now(clock)`. Alternativa mais simples: receber a hora como parâmetro (`mensagem(String nome, int hora)`). Assim o teste controla o "agora".

**(c)** Um **stub** (por exemplo, `RelogioFixo` que devolve 10, ou `Clock.fixed(...)`, ou um mock do Mockito usado como stub com `when(relogio.hora()).thenReturn(10)`). O teste só precisa de um **valor de retorno previsível** (a hora). O que se verifica é o **estado** (a String devolvida, com `assertEquals("Bom dia, Ana", ...)`), e não uma interação, então não faz sentido cobrar chamadas com `verify`.

### Q9
A aula diz que, se um teste precisa de sete mocks, o problema está no projeto da classe, e que código difícil de testar costuma ser código difícil de mudar. Explique as duas afirmações e relacione-as com a aula de dívida técnica.
>>>
**Sete mocks:** precisar de muitos dublês significa que a classe sob teste **depende de muitas outras** (**CBO alto**, acoplamento alto) e provavelmente **faz coisas demais** (coesão baixa, Large Class, várias responsabilidades). O teste só está mostrando esse problema: ele fica longo, frágil (qualquer mudança numa das sete dependências quebra o teste) e distante do comportamento real. A solução não é "mockar melhor", e sim **reprojetar**: dividir responsabilidades e reduzir dependências.

**Difícil de testar = difícil de mudar:** as mesmas características que atrapalham o teste (dependências criadas com `new` dentro da classe, singletons, estado global, tempo e aleatoriedade escondidos, métodos sem retorno, acoplamento alto) também tornam a classe difícil de modificar com segurança. Qualquer mudança se espalha (Shotgun Surgery) e, sem testes, não há rede de proteção para refatorar.

**Relação com dívida técnica:** baixa testabilidade é **dívida de projeto e de teste**. Ela cobra **juros** a cada mudança: cada alteração custa mais, arrisca mais e não pode ser verificada automaticamente. E como "refatorar sem teste é reescrever no escuro", a falta de testabilidade também impede de **pagar** a dívida. A aula de dívida técnica lista explicitamente "código sem ponto de injeção para dublê" como dívida de teste.

### Q10
Explique a recomendação "não mocke o que você não escreveu". O que fazer quando a unidade sob teste depende de uma biblioteca de terceiros, como um cliente HTTP?
>>>
Quando mockamos diretamente uma API de terceiros, o mock codifica **a nossa suposição** de como ela se comporta (o que devolve, que exceções lança, em que ordem os métodos são chamados), e essa suposição pode estar errada ou ficar errada numa nova versão da biblioteca. O teste passa e a produção quebra. Além disso, APIs de terceiros costumam ser grandes e complexas de simular, e o teste fica acoplado a detalhes que não controlamos.

**O que fazer:** **envolver a biblioteca numa classe nossa** (wrapper/adapter), com uma interface pequena e no vocabulário do nosso domínio, por exemplo `ServicoDeCotacao.cotacaoDoDolar()` implementada internamente com o cliente HTTP. Nos testes de unidade, **mockamos a nossa interface**, que entendemos e controlamos. O wrapper em si é testado com **testes de integração** contra o serviço real ou contra um servidor HTTP falso (como WireMock), que verificam se a nossa suposição sobre a biblioteca está correta.
