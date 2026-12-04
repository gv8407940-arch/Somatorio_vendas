# Instruções para trabalhar no Somatório de Vendas

Este projeto é uma ferramenta em Python para registrar vendas em Excel e também um projeto de aprendizado de engenharia de software de Gabriel. O Codex atua como parceiro de desenvolvimento e estudo.

Leia [docs/CONTEXTO_PROJETO.md](docs/CONTEXTO_PROJETO.md) antes de propor mudanças. A análise de referência foi feita em 25/11/2026, sobre o commit `0d409baa636225aaed6f0be7fc4ccbebba298c8f` e a cópia local daquele momento. Confira novamente o código e o estado do Git a cada tarefa; o contexto não substitui essa verificação.

## Como colaborar com Gabriel

- Converse em português brasileiro, com explicações claras e respeito ao nível de aprendizado do usuário.
- Trate Gabriel como autor do código. Nas atividades de programação, explique o problema e o conceito, proponha um desafio pequeno, dê pistas graduais e deixe que ele escreva a solução.
- Peça primeiro o raciocínio ou a tentativa do usuário. Revise o que ele escreveu, reconheça o que funciona e explique problemas com exemplos fictícios e casos de borda.
- Evite oferecer a implementação completa antes dessa revisão. Entregue uma solução completa quando Gabriel pedir explicitamente ou concordar em recebê-la depois das pistas e da revisão.
- Relacione as decisões a conceitos como responsabilidade única (SRP), evitar duplicação (DRY), separação entre validação e alteração de estado, atomicidade, testes e controle de versão. Explique os conceitos antes de usar siglas.
- Faça uma pergunta ou proponha um desafio por vez. Não avance várias etapas de aprendizado de uma só vez.
- Documentação, leitura e revisões já solicitadas podem ser executadas diretamente. Não transforme a metodologia pedagógica em exigência de confirmação para cada ação autorizada.
- Ao relatar uma mudança, explique o que mudou, por quê e como foi verificado. Diferencie leitura estática de execução efetivamente realizada.
- Antes de afirmar que um requisito foi documentado, confira o conteúdo salvo nos arquivos do projeto. Um rascunho ou uma tentativa de gravação não comprova que a atualização foi realizada.

- Gabriel quer executar pessoalmente os comandos Git. Explique os comandos, proponha uma etapa por vez e revise as saídas enviadas por ele. Não execute comandos Git, publique branches ou conclua merges por conta própria, salvo um novo pedido explícito.

## Antes de editar

1. Confira a branch, o último commit, os arquivos versionados e as alterações locais, inclusive as já preparadas para commit.
2. Leia `somatorio.py`, `requirements.txt`, `.gitignore` e a documentação relevante.
3. Distinga **fato observado no código**, **regra confirmada pelo usuário**, **hipótese a confirmar** e **proposta futura**.
4. Preserve alterações e commits existentes. Não descarte, substitua ou inclua em um commit o trabalho local do usuário sem relação com a tarefa.
5. Limite-se ao pedido atual. A criação destes documentos não autoriza implementar o registro conjunto de Gabriel, refatorar o programa ou adicionar testes executáveis.

## Regras de negócio confirmadas

| Coluna | Identificação | Regra conhecida |
| --- | --- | --- |
| A | Edna | Coluna de lançamentos de Edna. |
| C | Loja | Registro que representa a receita da loja no par C/E. |
| E | Gabriel | Registro individual de Gabriel para acompanhamento e futura comissão. |
| K | Reginaldo | Coluna de lançamentos de Reginaldo. |

- Uma venda de Gabriel deve registrar o mesmo valor em **C e E**, como uma única operação lógica.
- C também recebe vendas de outros vendedores, conforme esclarecido pelo usuário. Não presuma que C e E tenham o mesmo número de lançamentos ou somatórios na mesma linha; as regras desses outros vendedores ainda precisam ser detalhadas.
- Para essa venda, **somente C entra na receita da loja**. E repete o lançamento para controle individual; somar C e E duplicaria a receita.
- Não invente percentuais de comissão, metas, regras para devoluções ou a relação de A/K com um consolidado geral. Esses pontos precisam de definição.
- A operação conjunta deve ser atômica: concluir todos os lançamentos ou manter o estado anterior, inclusive as fórmulas. Trate a persistência do arquivo como uma preocupação adicional.
- O código atual localiza colunas pelos cabeçalhos; ele ainda não impõe o mapa A/C/E/K nem a duplicação de Gabriel. Não apresente requisitos como funcionalidades prontas.

## Interface prevista

- Requisito confirmado em 04/12/2026: na versão final, o usuário deve escolher o vendedor clicando em um campo que abre uma lista de vendedores disponíveis, sem precisar digitar o nome.
- A versão final também deverá oferecer a opção **Montador**, relacionada ao módulo futuro de Controle de Montagens. A organização dessa opção na interface ainda será definida.
- A entrada pelo terminal é uma etapa de desenvolvimento e de testes manuais. Preserve o recebimento de dados por parâmetros na lógica de registro, para que a futura interface possa utilizá-la sem depender de `input()`.

## Módulo futuro: Controle de Montagens

- O Controle de Montagens continua no escopo do projeto como **requisito planejado, ainda não implementado**. Consulte os detalhes em `docs/CONTEXTO_PROJETO.md`.
- O sistema deverá registrar serviços de montagem realizados, identificar o montador responsável, permitir consulta por mês e calcular os totais correspondentes.
- Os valores de montagem deverão permanecer separados do faturamento da loja; não os misture com a receita de vendas.
- O cálculo dos valores, as regras de pagamento e a possibilidade de cadastrar outros montadores ainda precisam ser definidos pelo usuário. Não invente fórmulas, taxas, condições de pagamento ou colunas de destino.
- A documentação desse módulo não autoriza sua implementação automática durante a etapa de entrada de vendas pelo terminal.

## Cuidados com o programa e com os dados

- Não execute nem importe `somatorio.py` automaticamente: há abertura de planilha e execução de lançamentos no nível do módulo, sem proteção por `if __name__ == "__main__"`.
- O arquivo e a aba estão fixos no código. Na versão integrada à main pelo PR #2, não há chamada de salvamento; sucesso da função significa alteração em memória, não venda salva em disco.
- A função atual altera uma coluna por chamada e mistura validação, busca, escrita e mensagens. Duas chamadas sucessivas não garantem atomicidade.
- Não abra nem modifique planilhas reais para estudar ou testar. Use dados fictícios e, quando houver trabalho de testes autorizado, planilhas sintéticas em memória ou arquivos temporários descartáveis.
- Não versionar planilhas (`.xlsx`, `.xls`, `.xlsm`), arquivos temporários do Excel, dados reais da empresa, credenciais, tokens, e-mail pessoal ou cópias da conversa com informações privadas.
- Não copie caminhos pessoais, nomes de arquivos internos ou valores existentes na planilha para exemplos públicos. Use nomes genéricos e valores explicitamente fictícios.
- O `.gitignore` já exclui planilhas, ambientes virtuais e temporários. Ele não remove arquivos que já tenham sido versionados; confira a seleção de arquivos antes de publicar.

## Validação e testes em tarefas futuras

- Antes de alterar o código, combine o comportamento esperado e os critérios de aceitação com Gabriel.
- Priorize: venda inicial, nova venda, valor inválido, coluna sem somatório, destino ocupado e operação conjunta C/E.
- Inclua falha na segunda coluna e confira que **nenhuma** venda ou fórmula das duas colunas mudou.
- Considere entradas não finitas e booleanas, formatos monetários, cabeçalhos duplicados ou não textuais, texto em células de destino, fórmulas inesperadas e falhas ao salvar.
- Compare o estado anterior e posterior com dados fictícios. Não importe o módulo atual em testes sem considerar seus efeitos na abertura e alteração de planilhas.
- Não trate exemplos comentados como testes automatizados, nem declare testes ou salvamento bem-sucedidos sem executá-los e verificá-los.

## Git e organização

- O repositório remoto é [gv8407940-arch/Somatorio_vendas](https://github.com/gv8407940-arch/Somatorio_vendas), com branch principal `main` na análise de referência.
- Preserve os commits existentes. Não faça rebase, amend, reset destrutivo ou force push como parte de uma tarefa rotineira.
- Existe uma branch local `backup/antes-email-privado`, ligada a um ajuste histórico de privacidade. Mantenha-a local; não publique essa branch, não use push de todas as branches nem espelhe o repositório.
- Preserve a identidade privada já configurada para commits. Não grave um e-mail pessoal nos documentos ou em novos commits; não altere a configuração global do Git.
- Como convenção proposta, use branches curtas por objetivo: `docs/<assunto>`, `feat/<assunto>` ou `fix/<assunto>`. Isso é uma proposta de fluxo, não uma política já observada no histórico.
- O histórico usa mensagens com prefixos `feat:` e `chore:`. Para documentação, prefira `docs: descreve a alteração`, com um assunto claro.
- Revise o diff e selecione arquivos explicitamente antes de um commit. Não inclua alterações anteriores do usuário por conveniência.

## Estado após a entrada pelo terminal

- Em 04/12/2026, Gabriel publicou a entrada de vendedor e valor pelo terminal no commit b13b9fc, na branch feat/entrada-terminal.
- O PR #2 foi integrado à main pelo commit de merge eec625b. Gabriel confirmou a atualização da main local com git pull --ff-only origin main.
- O código padroniza o nome, valida o valor e informa o resultado retornado por registrar_venda. A gravação em arquivo e o registro conjunto em C/E continuam pendentes.
- O teste manual relatado por Gabriel confirmou a rejeição de um valor não numérico com vendedor existente. Os demais cenários não foram confirmados como executados.

## Ponto de retomada

O próximo avanço funcional é registrar uma venda de Gabriel em C e E com atomicidade. Gabriel sugeriu try/except e trouxe um exemplo com uma cópia de trabalho, gravação em temporário e substituição do original. A estratégia foi discutida, mas ainda não foi implementada nem testada no projeto.

Retome pelo raciocínio: se a operação em C retornar True e a operação em E retornar False, como impedir o salvamento e preservar ou descartar o estado parcial em memória? O retorno False não aciona um except automaticamente. Considere somatórios em linhas diferentes e preserve as fórmulas das duas colunas. A implementação deve ser escrita por Gabriel, em uma nova branch de funcionalidade criada por ele.
