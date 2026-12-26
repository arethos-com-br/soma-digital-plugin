# Mapa do plugin

O que o plugin é, as palavras que ele usa e a forma de cada playbook. Leia antes de criar, mudar ou nomear qualquer coisa em `plugin/`. `conferir.py` barra o que sai daqui.

## Escopo

**Um trabalho:** levar um vídeo social do pedido ao draft editável.

- **Entra:** o que produz ou melhora a ficha, o plano ou o draft de um vídeo.
- **Fica fora:** publicar e agendar, prospecção, marca e identidade, cronograma mensal, e o que serve a um cliente ou a uma pessoa só. Isso mora no espaço de trabalho da Soma.
- **Quando age:** só a pedido de quem usa. Nada roda sozinho.
- **Voz:** português simples e curto; diz o que fez, o que ficou de fora e por quê.

Na dúvida, a pergunta é: sem isto, a ficha, o plano ou o draft sai pior? Se não, fica fora.

## Vocabulário

Uma palavra por coisa, em toda skill, ficha e resposta. Palavra nova entra aqui antes de ser usada.

| Termo | O que é | Não use |
|---|---|---|
| **pedido** | O que a pessoa quer, nas palavras dela | demanda |
| **job** | Um vídeo, do pedido ao draft | projeto, trabalho |
| **bruto** | Clipe solto, sem edição | take |
| **referência** | Vídeo já editado que mostra o estilo desejado | inspiração |
| **sugestão** | Tendência com fonte, data e como aplicar ao job | trend |
| **ficha** | Cliente, fontes, duração, formato e pedido, com o "ok" de quem usa | resumo |
| **modo** | O tipo de montagem do job; um por job | template, estilo |
| **receita** | Os ajustes de um modo na rota local; tem o nome do modo | preset |
| **plano** | Quais trechos, em que ordem, com quais camadas | roteiro de edição |
| **draft** | A montagem editável no CapCut | rascunho, projeto |

**Caminho de um job:** pedido, brutos e referências → `iniciar-video` → ficha → `montar-video` → plano → draft. `buscar-tendencias` entrega sugestões à ficha e ao plano.

## Nomes

- **Skill:** verbo no infinitivo e objeto (`montar-video`). Diz o que faz, não a técnica nem a ferramenta.
- **Modo e receita:** o resultado, com o mesmo nome nos dois (`corte-musical`).
- **Agente:** o papel (`plugin-maintainer`).
- Minúsculas, hífen, sem acento, sem versão e sem nome de cliente.

## Playbooks

Cada skill é um playbook: abre com **Recebe**, **Entrega**, **Nunca** e **Pronto quando**. O molde é [`modelo/SKILL.md`](modelo/SKILL.md). A tabela sai das skills; mude lá e rode `python3 -I conferir.py --escrever`.

<!-- playbooks -->
| Playbook | Recebe | Entrega | Nunca | Pronto quando |
|---|---|---|---|---|
| `buscar-tendencias` | o job ou o nicho; sem nenhum dos dois, a busca é geral. | no máximo 3 sugestões por busca, com fonte e data. | coletar em massa; estimar "potencial viral". | cada sugestão diz como aplicar ao job, e o que não pôde ser verificado está dito. |
| `iniciar-video` | o pedido e onde estão os brutos e as referências. | a ficha do job, com as tendências já pesquisadas. | descrever um arquivo pelo nome; montar o vídeo; seguir sem o "ok" de quem usa. | quem usa deu o "ok" na ficha. |
| `montar-video` | a ficha com o "ok", os brutos e as referências. | o draft editável no CapCut, com o link; na rota local, o MP4 com os números do render. | publicar; exportar o vídeo final sem pedido; alterar os originais do Drive; sobrescrever o que quem usa mudou no CapCut (em dúvida, pergunte). | o draft foi conferido contra o plano e o link foi entregue. Exportação e publicação ficam com quem usa. |
<!-- /playbooks -->

## Mudar o plugin

1. **Conserte antes de criar.** Se uma skill já cuida do assunto, a regra entra nela. Skill nova só para trabalho que não tem dona.
2. **Um erro visto por regra.** Regra nova cita o caso que a pediu, sem dado de cliente.
3. **O que um script confere vai para o script**, não para o texto.
4. **Prove no caso que falhou**, com o plugin instalado da `develop`, antes de ir para a `main`.

O formato de playbook segue o método que Lauren Tan usa no dr eggbot; o texto é nosso.
