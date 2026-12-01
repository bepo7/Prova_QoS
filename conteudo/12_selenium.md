# Aula 19 — Selenium
slides: 14_Aula19_Selenium.pdf
lista: 12_lista_aula19_selenium.pdf

## Resumo

**Teste end-to-end (ponta a ponta):** exercita o caminho completo do usuário, da interface ao banco e de volta. O teste não chama métodos: ele **clica, digita e lê a tela**. É o **mais realista** da suíte e também **o mais lento e o mais frágil**.

**Selenium:** código aberto. Criado por Jason Huggins em 2004; o WebDriver é de Simon Stewart (2006). Hoje é **padrão W3C**, e o mesmo teste roda em Chrome, Firefox e Edge trocando uma linha.
| Produto | O que faz |
|---|---|
| **Selenium IDE** | **grava e reproduz** a interação (rascunho; raramente sobrevive à primeira mudança de tela) |
| **Selenium WebDriver** | **controla o navegador por código** (usado na disciplina) |
| **Selenium Grid** | **distribui** a execução em **várias máquinas e navegadores** |

Arquitetura: código de teste → Selenium → **driver do navegador** → navegador. **Desde a 4.6, o Selenium Manager baixa e escolhe o driver sozinho**: basta `new ChromeDriver()`, sem `System.setProperty`. O WebDriverManager resolvia isso antes.

**Ciclo de vida:** `@BeforeEach` abre um **navegador limpo** e `@AfterEach` chama **`driver.quit()`** (mesmo se o teste falhar). Sem o `quit`, cada execução deixa um processo do Chrome aberto. **Reaproveitar o navegador acopla um teste ao outro pela sessão.** *Cada teste começa do zero: custa tempo e paga em independência.*

**WebDriver:** `get(url)`, `getCurrentUrl()`, `getTitle()`, `getPageSource()`, **`findElement`** (devolve um `WebElement` e **lança `NoSuchElementException`** se não achar) e **`findElements`** (devolve uma **lista**, **vazia** se não achar); `close()` fecha a janela e `quit()` encerra a sessão.

**By (localizadores):** `id`, `name`, `className`, `tagName`, `linkText`/`partialLinkText`, **`cssSelector`**, **`xpath`**. *O localizador é a parte do teste que mais quebra quando a tela muda.*
- CSS: `#id`, `.classe`, `tag`, `X Y` (descendente), `X > Y` (filho direto), `X[atributo='valor']`.
- XPath: `//h1`, `/html/body/h1` (caminho absoluto, **o mais frágil**), `//h1[2]`, `//h1[last()]`, `//h2[text()='...']` (seleciona pelo texto, o que o CSS não faz).
- **Regra prática:** comece pelo **CSS** (mais rápido e legível) e recorra ao XPath quando o CSS não der conta. Prefira atributos estáveis (`id`, `data-qa`). O seletor copiado do navegador é ponto de partida, quase nunca o melhor.

**WebElement:** `click()`, `sendKeys()`, `clear()`, `getText()`, `getAttribute()`, `isDisplayed()`, `isSelected()`. Outras classes: Navigation (`back()`), Select, Alert (`switchTo().alert().accept()`), TargetLocator (janela/frame) e Actions (drag and drop).

**Esperas:** são o que separa o teste estável do quebradiço.
| Espera | Como funciona |
|---|---|
| **Implícita** | vale para **toda a sessão**: o `findElement` tenta de novo até o limite (rede de segurança) |
| **Explícita** | `WebDriverWait` + `ExpectedConditions`: espera **uma condição específica** e **termina assim que ela acontece** |
| **Fluente** | explícita com **intervalo de verificação** e exceções ignoradas |
- **Misturar implícita e explícita produz tempo de espera imprevisível.**
- **`Thread.sleep` é sempre errado:** curto demais, o teste falha sem motivo; longo demais, a suíte fica lenta.
- "Passa na minha máquina e falha no servidor de CI": provavelmente **sincronização** (o servidor é mais lento ou mais rápido, a página ainda não carregou), diferenças de ambiente (resolução, modo headless, versão do navegador), dados compartilhados ou rede. A correção mais comum é a **espera explícita**.

**Custo do teste de ponta a ponta:** segundos em vez de milissegundos, manutenção a cada mudança de tela, falhas que não são defeito. Fica no **topo da pirâmide**: poucos testes, **nos fluxos que pagam a conta**. *O fluxo de compra merece um teste ponta a ponta; a validação de CPF, não* (essa fica no teste de unidade).

**Page Object:** o mesmo localizador repetido em 5 testes é **duplicação de código de teste** (test smell). Se o site muda o atributo, 5 testes quebram juntos.
- **Cada tela vira uma classe** que **guarda os localizadores** e **expõe as ações do usuário**. **O teste chama ações, não localizadores.** Se a tela muda, muda uma classe só.
- `@FindBy(css = "...")` mais `PageFactory.initElements(driver, this)`.
- **Boas práticas:** método **atômico** (uma interação por método), Page Object inicializado no construtor e **a asserção no teste, não na página** (*a página sabe operar a tela; quem decide o que é certo é o caso de teste*). Telas muito dinâmicas pedem uma classe por estado.

**Armadilhas da atividade (automationexercise.com):** o e-mail de cadastro tem de ser novo a cada execução; o TC1 apaga a conta no fim; **campo vazio pode ser barrado pelo próprio navegador (validação HTML5 `required`), sem chegar ao servidor**, e nesse caso se registra o comportamento observado e se ajusta a asserção; o site muda, então conferir os localizadores faz parte do trabalho.

## Lista

### Q1
Dos três produtos do Selenium, qual distribui a execução dos testes em várias máquinas e navegadores?

(a) Selenium IDE. (b) Selenium WebDriver. (c) Selenium Grid. (d) Selenium Manager. (e) PageFactory.
>>>
**(c) Selenium Grid.**

### Q2
Desde a versão 4.6 do Selenium, o que é preciso para abrir o Chrome num teste?

(a) Apenas new ChromeDriver(): o Selenium Manager baixa e escolhe o driver sozinho.
(b) Baixar o chromedriver e apontar o caminho com System.setProperty.
(c) Instalar obrigatoriamente o WebDriverManager.
(d) Gravar o teste na Selenium IDE antes de executá-lo.
(e) Configurar o Selenium Grid na máquina local.
>>>
**(a).**

### Q3
O que acontece quando findElement e findElements não encontram nenhum elemento?

(a) Os dois esperam indefinidamente o elemento aparecer.
(b) Os dois lançam exceção.
(c) findElement devolve uma lista vazia, e findElements lança exceção.
(d) Os dois devolvem null.
(e) findElement lança exceção, e findElements devolve uma lista vazia.
>>>
**(e).** `findElement` lança `NoSuchElementException`.

### Q4
Qual é o localizador mais frágil, aquele que qualquer mudança na estrutura da página tende a quebrar?

(a) `By.id("email")`
(b) `By.name("password")`
(c) `By.linkText("Signup / Login")`
(d) `By.cssSelector("input[data-qa='login-email']")`
(e) `By.xpath("/html/body/div[2]/div/form/input[1]")`
>>>
**(e).** É um XPath **absoluto** baseado em posição: qualquer div a mais quebra o caminho.

### Q5
Por que Thread.sleep é sempre a escolha errada para esperar um elemento aparecer?

(a) Porque, com espera curta, o teste falha sem motivo, e com espera longa a suíte fica lenta. A espera explícita termina assim que a condição acontece.
(b) Porque não compila dentro de um teste JUnit.
(c) Porque Thread.sleep fecha o navegador.
(d) Porque o Selenium proíbe esperas de qualquer tipo.
(e) Porque Thread.sleep só funciona no Firefox.
>>>
**(a).**

### Q6
Segundo a aula, o que acontece ao misturar espera implícita e espera explícita no mesmo teste?

(a) A espera implícita passa a valer só para o primeiro elemento. (b) O teste fica mais estável. (c) O tempo de espera fica imprevisível. (d) O teste não compila. (e) A espera explícita é ignorada.
>>>
**(c).**

### Q7
Pelas boas práticas de Page Object vistas em aula, onde fica a asserção?

(a) No @AfterEach.
(b) No construtor da classe de página.
(c) Dentro do método da classe de página, para não repetir código.
(d) No teste. A página sabe operar a tela, e quem decide o que é certo é o caso de teste.
(e) Em lugar nenhum: Page Object dispensa asserção.
>>>
**(d).** A classe de página **opera a tela** (preenche, clica, lê textos) e **devolve o que leu**. Quem diz se o resultado está certo é **o teste**, porque o "certo" muda de um caso para outro: a mesma tela de login dá sucesso num teste e erro em outro.
```java
// Página: só opera e lê, sem assert
class PaginaLogin {
    void entrar(String email, String senha) { /* preenche e clica */ }
    String mensagemDeErro() { return driver.findElement(ERRO).getText(); }
}
// Teste: decide o que é certo
@Test void senhaErrada() {
    pagina.entrar("a@b.com", "errada");
    assertEquals("Your email or password is incorrect!", pagina.mensagemDeErro());
}
```
Se o `assert` ficasse **dentro** da página (c), ela só serviria para um resultado esperado: o teste de login válido e o de login inválido não poderiam usar o mesmo método. A (a) e a (b) estão no lugar errado do ciclo, porque o `@AfterEach` é para limpeza e o construtor para inicialização. A (e) está errada porque teste sem asserção não verifica nada.

### Q8
Por que cada teste de interface abre um navegador novo no @BeforeEach e o fecha com quit() no @AfterEach, em vez de reaproveitar o mesmo navegador?

(a) Porque o JUnit exige que todo teste abra um navegador.
(b) Porque o navegador novo é mais rápido que o reaproveitado.
(c) Porque o WebDriver só aceita um teste por sessão.
(d) Porque o quit apaga os dados do site testado.
(e) Porque reaproveitar o navegador acopla um teste ao outro pela sessão, e sem o quit cada execução deixa um processo do navegador aberto.
>>>
**(e).**

### Q9
Cinco testes de login repetem o mesmo localizador, como abaixo.
```java
@Test void loginInvalido() {
    driver.findElement(By.cssSelector("input[data-qa='login-email']"))...
}
@Test void loginSemSenha() {
    driver.findElement(By.cssSelector("input[data-qa='login-email']"))...
}
// ... e mais três testes iguais
```
O que acontece no dia em que o site trocar o atributo do campo? Que test smell é esse, e como o padrão Page Object resolve o problema?
>>>
No dia em que o site trocar o `data-qa` (ou outro atributo) do campo, **os cinco testes quebram de uma vez** com `NoSuchElementException`, mesmo sem nenhum defeito no sistema, e é preciso corrigir o localizador em cinco lugares (e esquecer um é fácil). O problema não está no teste, e sim na **duplicação do conhecimento sobre a tela**: é o test smell de **código de teste duplicado** (Duplicated Code no código de teste, a dívida de teste da aula 9).

O **Page Object** resolve isso criando uma classe por tela (`PaginaLogin`) que **guarda os localizadores num único lugar** (`private static final By CAMPO_EMAIL = ...`) e **expõe ações do usuário** (`preencher(email, senha)`, `entrar()`, `mensagemDeErro()`). Os testes chamam essas ações e nunca veem um seletor. Quando a tela muda, **muda uma classe só**, e os cinco testes continuam iguais. De quebra, o teste fica legível na "língua do usuário".

### Q10
Um teste de interface passa na sua máquina e falha no servidor de integração contínua, sem que o código tenha mudado. Quais são as causas prováveis, e qual é a correção mais comum?
>>>
É um **teste quebradiço (flaky)**. Causas prováveis:
- **Sincronização/tempo:** o servidor de CI é mais lento (ou mais rápido) e o teste tenta usar um elemento antes de a página terminar de carregar ou de o JavaScript renderizá-lo. Esperas fixas (`Thread.sleep`) calibradas para a sua máquina não servem lá.
- **Diferenças de ambiente:** navegador headless, resolução de tela (elemento fora da área visível), versão do navegador ou driver, fuso horário ou idioma.
- **Dados e estado compartilhados:** testes que dependem da ordem de execução ou de dados deixados por outro teste (por exemplo, e-mail de cadastro já usado).
- **Rede e serviços externos** instáveis.

**Correção mais comum:** substituir esperas fixas ou implícitas por **espera explícita** (`WebDriverWait` + `ExpectedConditions.visibilityOfElementLocated(...)`), que espera a condição real e termina assim que ela acontece. Sem misturar implícita com explícita. Além disso: garantir **isolamento** (navegador novo por teste, dados únicos) e fixar o ambiente (tamanho da janela, versões).

### Q11
Quanto custa um teste de ponta a ponta, comparado a um teste de unidade? A aula diz que o fluxo de compra merece um teste de ponta a ponta e a validação de CPF não. Explique o critério.
>>>
**Custo:** um teste ponta a ponta leva **segundos** (abrir o navegador, carregar páginas, rede, banco), contra **milissegundos** de um teste de unidade. Exige **manutenção a cada mudança de tela** (localizadores) e produz **falhas que não são defeito** (flakiness). Quando falha, não aponta onde está o problema. Em troca, dá **evidência de que o caminho completo funciona** do jeito que o usuário usa.

**Critério:** pela **pirâmide de teste**, os testes ponta a ponta ficam no topo, **poucos e reservados aos fluxos que pagam a conta**: caminhos críticos para o negócio que **atravessam várias camadas e integrações** (interface, carrinho, pagamento, estoque, banco), onde o defeito de integração custaria caro e nenhum teste menor dá a mesma garantia. O **fluxo de compra** é esse caso. A **validação de CPF** é uma regra **local**, uma função pura com muitas variações de entrada (dígitos verificadores, formatos, valores-limite). Testá-la pela interface seria lento e frágil, e cada variação custaria segundos. Ela é muito melhor testada por **testes de unidade** (rápidos, numerosos, que apontam exatamente o defeito), com no máximo um caso de interface garantindo que a tela chama a validação.

### Q12
Na atividade de Selenium, um caso de teste projetado no papel pedia o login com o campo de e-mail vazio. Ao executar, o formulário nem chegou ao servidor. Explique por quê, e o que fazer com esse caso de teste.
>>>
**Por quê:** o campo de e-mail do site tem **validação no próprio navegador** (atributo HTML5 `required` e/ou `type="email"`). Ao clicar em "Login" com o campo vazio, o **navegador bloqueia o envio** e mostra o balão nativo ("Preencha este campo"). A requisição nunca chega ao servidor, então a mensagem de erro do site ("Your email or password is incorrect!") nunca aparece, e uma asserção esperando por ela falha (ou um `findElement` lança `NoSuchElementException`).

**O que fazer:** o caso continua válido, porque é uma classe inválida legítima (e-mail vazio). O que muda é o **resultado esperado**, que deve refletir o comportamento real especificado. Conforme a orientação da aula: **registrar o comportamento observado e ajustar a asserção**, por exemplo verificando que a página **continua na tela de login** (a URL não mudou e o usuário não foi logado) e/ou que o campo está inválido (`getAttribute("validationMessage")` não vazio, ou o atributo `required`). Se o comportamento divergir da especificação, isso deve ser registrado como observação ou incidente. E vale lembrar que essa validação do lado do cliente **não substitui** a do servidor, que precisaria ser testada por outro caminho (por exemplo, uma requisição direta à API).
