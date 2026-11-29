# Aula 4 — Qualidade do Produto e Inspeção de Requisitos
slides: 04_Aula04_Inspecao.pdf
lista: 03_lista_aula04_inspecao.pdf

## Resumo

*Aula convidada (Prof. Bruno Pedraça / Travassos).*

**Requisito:** descrição clara e detalhada de uma funcionalidade, comportamento ou restrição que o sistema deve atender.
- **Funcional (RF):** o que o sistema **faz** (emitir boleto, lançar nota).
- **Não funcional (RNF):** **como/quão bem** faz, sob que restrições (desempenho, usabilidade, segurança...).
- **Conjectural:** parece uma hipótese e precisa ser avaliado antes de virar requisito real.

**Características de um bom requisito:** voz ativa; completo, claro e objetivo; **mensurável, testável e viável**; **sem advérbios vagos** ("facilmente", "rapidamente", "agradavelmente"); frases curtas e consistentes.
→ "O sistema deve ser fácil de usar" é ruim. "Bloqueia a conta após 5 tentativas malsucedidas em 10 minutos" é bom.

**Atributo de qualidade:** característica que define **o quão bem** o software realiza suas funções, e **não o que** ele faz. Exemplos: desempenho, segurança, confiabilidade, portabilidade, usabilidade, manutenibilidade.

**Subcaracterísticas de segurança (decore com os exemplos):**
| Sub | Definição | Exemplo |
|---|---|---|
| **Confidencialidade** | não divulgar informação a quem não tem permissão | controle de acesso, criptografia |
| **Integridade** | dados e sistema só **alterados** por quem tem permissão | assinatura digital, verificação de integridade, log de alterações |
| **Autenticidade** | reconhecer que a **identidade reivindicada é verdadeira** | autenticação multifator, certificados |
| **Não repúdio** | **provar ações/eventos para que não possam ser negados** | registros de auditoria **assinados**, autenticação forte em transações |
| **Responsabilidade (accountability)** | ações **atribuídas a uma única entidade** | logs detalhados, trilhas de auditoria, identificação de usuários |
| **Disponibilidade** | acesso **oportuno e confiável** para uso autorizado | redundância, proteção contra DoS |

**Vulnerabilidade:** falha, fraqueza ou erro de design, implementação ou configuração que um atacante pode explorar. Exemplo de requisito de segurança ruim (ambíguo): *"A confidencialidade entre dados pessoais... devem ser protegidos com práticas de criptografia"*. Que práticas? Que algoritmos?

**Revisões de software:** leitura e compreensão de um artefato para detectar defeitos. Tipos: revisão de gerenciamento, **inspeção**, walkthrough e auditoria. Aplicadas **nas fases iniciais**, capturam muitos defeitos e reduzem o retrabalho.

**Inspeção (Fagan, 1976):** técnica **estática** de verificação, formal e rígida, cujo objetivo é detectar defeitos **cedo** (Basili: quanto mais cedo se detecta, mais fácil corrigir).

**Processo de inspeção (decore a ordem!): Planejamento → Detecção → Coleção → Discriminação → Retrabalho → Continuação**
1. **Planejamento:** seleciona a equipe, define papéis e o artefato.
2. **Detecção:** cada inspetor procura defeitos e gera uma **lista de discrepâncias**.
3. **Coleção:** **agrupa** as listas e **elimina as repetidas**.
4. **Discriminação:** reunião em que o **moderador**, com o grupo, decide **o que é defeito e o que não é**.
5. **Retrabalho:** o **autor** corrige o artefato a partir da lista de defeitos.
6. **Continuação:** o **moderador** verifica o artefato corrigido.

**Discrepância** = *possível* defeito. Só vira **defeito** depois da reunião de **discriminação**.

**Técnicas de leitura**
- **Ad hoc:** **não sistemática**, sem padronização; depende do **conhecimento tácito** do inspetor (experiência). Serviu de base para as outras técnicas.
- **Checklist (Fagan):** **conjunto de perguntas** que guia o inspetor; **exige conhecimento prévio** do artefato; **adaptável** ao tipo de artefato (requisitos, UML, casos de teste).

**Taxonomia de defeitos (para classificar discrepâncias):**
- **Omissão:** informação importante que deveria estar no artefato e não está.
- **Fato incorreto:** contradiz o **documento de origem** (necessidades) ou o domínio.
- **Inconsistência:** uma parte do artefato contradiz **outra parte do mesmo artefato**.
- **Ambiguidade:** admite **mais de uma interpretação**.
- **Informação estranha:** fornecida, mas **não necessária** nem usada.

Dica: *fato incorreto* compara com a **fonte externa**; *inconsistência* compara o artefato **com ele mesmo**.

## Lista

### Q1
Atributo de qualidade é uma característica que define o quão bem o software realiza suas funções, e não o que ele faz. Qual dos requisitos abaixo é não funcional?

(a) O sistema emite o boleto da mensalidade.
(b) O aluno consulta o histórico escolar pelo aplicativo.
(c) O professor lança as notas da turma.
(d) O sistema calcula o coeficiente de rendimento do aluno.
(e) O sistema responde à consulta do histórico em até 2 segundos com 500 usuários simultâneos.
>>>
**(e).** É um requisito de desempenho: diz *quão bem* o sistema responde. As outras alternativas descrevem *o que* ele faz.

### Q2
Qual dos requisitos abaixo segue as características de um bom requisito vistas em aula?

(a) A tela de busca deve carregar rapidamente.
(b) O sistema deve ser fácil de usar.
(c) Os relatórios devem ser agradavelmente apresentados.
(d) O sistema bloqueia a conta após cinco tentativas de login malsucedidas em dez minutos.
(e) O sistema deve ter boa segurança.
>>>
**(d).** Está na voz ativa e é mensurável e testável. As demais usam termos vagos ("rapidamente", "fácil", "agradavelmente", "boa").

### Q3
O requisito "o sistema deve reconhecer que a identidade reivindicada por quem acessa é verdadeira, por meio de autenticação multifator" trata de qual subcaracterística de segurança?

(a) Integridade. (b) Autenticidade. (c) Disponibilidade. (d) Confidencialidade. (e) Não repúdio.
>>>
**(b) Autenticidade.**

### Q4
Uma corretora guarda um registro de auditoria assinado de cada ordem de compra, de modo que o cliente não consiga negar depois que deu a ordem. Esse mecanismo atende a qual subcaracterística de segurança?

(a) Confidencialidade. (b) Disponibilidade. (c) Integridade. (d) Não repúdio. (e) Portabilidade.
>>>
**(d) Não repúdio.** A ação é comprovada e o autor não consegue negá-la.

### Q5
Qual é a ordem das etapas do processo de inspeção visto em aula?

(a) Planejamento, detecção, retrabalho, coleção, discriminação e continuação.
(b) Planejamento, detecção, coleção, discriminação, retrabalho e continuação.
(c) Detecção, coleção, planejamento, discriminação, continuação e retrabalho.
(d) Detecção, planejamento, discriminação, coleção, continuação e retrabalho.
(e) Planejamento, coleção, detecção, retrabalho, discriminação e continuação.
>>>
**(b).**

### Q6
Na inspeção, uma discrepância é:

(a) uma falha observada durante a execução do sistema.
(b) um possível defeito encontrado pelo inspetor, que só se torna defeito depois da reunião de discriminação.
(c) um requisito que o cliente pediu para remover.
(d) um defeito confirmado, já registrado para retrabalho.
(e) uma diferença de opinião entre o autor e o moderador sobre o cronograma.
>>>
**(b).**

### Q7
Em qual etapa da inspeção as discrepâncias dos inspetores são agrupadas e as repetidas, eliminadas?

(a) Detecção. (b) Discriminação. (c) Planejamento. (d) Coleção. (e) Continuação.
>>>
**(d) Coleção.**

### Q8
Sobre as técnicas de inspeção ad hoc e checklist, qual afirmação está correta?

(a) O checklist é um conjunto de perguntas fornecidas ao inspetor, adaptável ao tipo de artefato, e exige conhecimento prévio sobre o artefato inspecionado.
(b) A técnica ad hoc dispensa o conhecimento do inspetor, porque depende apenas do artefato.
(c) A técnica ad hoc é sistemática e segue um roteiro padronizado de perguntas.
(d) O checklist foi proposto para substituir o teste de sistema.
(e) Um mesmo checklist serve sem adaptação para requisitos, diagramas UML e casos de teste.
>>>
**(a).** A técnica ad hoc é **não sistemática** e depende **só** do conhecimento tácito do inspetor.

### Q9
Na especificação de um sistema de agendamento de consultas, o requisito RF-03 diz que somente a recepção pode cancelar uma consulta, e o RF-07 diz que o paciente pode cancelar a própria consulta pelo aplicativo. Essa discrepância é da categoria:

(a) Fato incorreto. (b) Inconsistência. (c) Informação estranha. (d) Omissão. (e) Ambiguidade.
>>>
**(b) Inconsistência.** Duas partes do **mesmo** artefato se contradizem.

### Q10
Considere o requisito de segurança visto em aula: "A confidencialidade entre dados pessoais, que são enviados dos dispositivos para o sistema, devem ser protegidos com práticas de criptografia." Explique por que ele é ambíguo e reescreva-o de modo que possa ser verificado.
>>>
É ambíguo porque "práticas de criptografia" não diz **quais** práticas, algoritmos, tamanhos de chave nem em que momento (em trânsito? em repouso?). Também não diz **quais** dados pessoais. Cada desenvolvedor pode interpretar de um jeito, e não há como escrever um teste objetivo para ele. A frase ainda tem problemas de redação: "a confidencialidade entre dados... devem ser protegidos" (concordância e sujeito confusos).

**Reescrita verificável:** "Os dados pessoais do usuário (nome, CPF, e-mail e localização) enviados pelos dispositivos ao servidor devem trafegar exclusivamente por TLS 1.3 ou superior. O servidor recusa conexões com versões anteriores de TLS ou sem criptografia." (Se quiser cobrir o armazenamento: "e devem ser armazenados cifrados com AES-256-GCM.") Agora dá para testar, por exemplo tentando conectar com TLS 1.1 e verificando a recusa.

### Q11
Um sistema de biblioteca tem as necessidades do cliente abaixo, que devem ser consideradas corretas.

| ID | Necessidade |
|---|---|
| N1 | O leitor renova o empréstimo pelo aplicativo. |
| N2 | Só funcionários da biblioteca acessam os dados pessoais dos leitores. |
| N3 | O prazo de empréstimo é de 14 dias. |

A equipe escreveu a especificação a seguir.

| ID | Requisito |
|---|---|
| R1 | O leitor pode renovar o empréstimo pelo aplicativo até duas vezes. |
| R2 | O prazo de empréstimo é de 7 dias. |
| R3 | O catálogo deve ser exibido de forma agradável. |
| R4 | Somente o bibliotecário pode renovar empréstimos. |
| R5 | O servidor do sistema fica na sala 204 do prédio da reitoria. |

Inspecione a especificação com a taxonomia de defeitos (omissão, fato incorreto, inconsistência, ambiguidade, informação estranha). Para cada discrepância encontrada, diga o requisito ou a necessidade envolvida, a categoria e a justificativa.
>>>
| Onde | Categoria | Justificativa |
|---|---|---|
| **R2** × N3 | **Fato incorreto** | Diz 7 dias, mas a necessidade (fonte considerada correta) diz 14. |
| **R1 × R4** | **Inconsistência** | R1 permite que o leitor renove pelo app, e R4 diz que *somente* o bibliotecário renova. O artefato contradiz a si mesmo. |
| **R3** | **Ambiguidade** | "De forma agradável" é subjetivo, admite várias interpretações e não é testável. |
| **R5** | **Informação estranha** | A localização física do servidor não é requisito do sistema e não é usada no desenvolvimento. |
| **N2** (nenhum R) | **Omissão** | Nenhum requisito trata do controle de acesso aos dados pessoais dos leitores (requisito de confidencialidade). |

Ponto discutível: o "até duas vezes" de R1 não aparece em N1. Dá para registrar como discrepância (fato incorreto, ou informação que não vem da fonte) para o moderador decidir na **discriminação**. É exatamente para isso que a reunião existe.

### Q12
Por que a aula recomenda aplicar a inspeção nas fases iniciais do projeto? Por que o processo de inspeção separa a detecção de discrepâncias da decisão sobre o que é defeito?
>>>
**Fases iniciais:** quanto mais cedo um defeito é detectado, mais fácil e barato é corrigi-lo (Basili et al., 1996). Um defeito no documento de requisitos se corrige mudando uma frase. Se ele passa adiante, contamina projeto, código e testes, e o retrabalho se multiplica. Como a inspeção é estática, ela pode ser aplicada antes de existir código.

**Separar detecção de discriminação:** na detecção, cada inspetor trabalha **individualmente** e registra tudo o que *pode* ser defeito, sem filtro, o que maximiza a quantidade encontrada e evita que a discussão em grupo iniba ou enviese quem está lendo. A decisão sobre o que é defeito de fato exige **discussão coletiva**, com o moderador e o autor, para eliminar falsos positivos e esclarecer mal-entendidos. Por isso a discrepância só vira defeito na reunião de discriminação, e só os defeitos confirmados vão para o retrabalho, o que evita "corrigir" o que não estava errado.
