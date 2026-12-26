---
name: iniciar-video
description: Começa um vídeo novo da Soma Digital. Identifica o cliente, localiza os brutos e as referências, pesquisa tendências, confirma a ficha com o usuário e passa para montar-video. Use quando pedirem para criar, começar ou fazer um vídeo novo, ou quando faltar a ficha.
---

# Iniciar vídeo

- **Recebe:** o pedido e onde estão os brutos e as referências.
- **Entrega:** a ficha do job, com as tendências já pesquisadas.
- **Nunca:** descrever um arquivo pelo nome; montar o vídeo; seguir sem o "ok" de quem usa.
- **Pronto quando:** quem usa deu o "ok" na ficha.

Deduza antes de perguntar. Use apenas arquivos que o ambiente atual consegue acessar. Cada pergunta que o material responde (pastas, subpastas, quadros, áudio, referências) você mesmo responde; pergunte só o que não dá para saber. Registre só o que observou e marque cada campo como **dito** (pelo usuário) ou **deduzido** (com a pista).

1. **Achar o cliente e o material.** Confirme para qual cliente é o vídeo; se o usuário não informou, pergunte. Use o caminho local informado ou, quando o usuário indicar o Drive, a conexão disponível. Se não houver caminho nem conexão, pergunte onde estão os arquivos. Liste brutos (inclusive em subpastas) e referências e relacione-os a esse cliente. Brutos são clipes soltos e referências são vídeos já editados; confira pelo conteúdo, não pelo nome. Para render local, confirme que os brutos e a música também estão em uma pasta local acessível; um link do Drive, sozinho, não é um caminho local.
2. **Examinar.** Veja quadros e áudio de uma amostra dos brutos e das referências com o que o ambiente oferece (no Claude, ver [ambientes](../montar-video/references/ambientes.md)). Disso saem: produto ou promoção em foco no vídeo, segmento e subnicho, público e tom provável, duração e plataforma das referências, modo mais adequado, e quais clipes têm fala ou som que importe (alimenta a regra de áudio de `montar-video`). Se não puder abrir um arquivo, diga qual e peça uma alternativa acessível; não deduza seu conteúdo pelo nome.
3. **Pesquisar tendências.** Sempre; o foco de cada busca depende do propósito do job. Duas buscas, duas visões: (a) tendências gerais, com templates, áudios e formatos em alta (`buscar-tendencias`, fontes 2 e 3); (b) anúncios do nicho e subnicho, quando o cliente tem um (TikTok Creative Center e Meta Ad Library). Registre a data e, para cada referência, a duração, o formato e a plataforma.
4. **Confirmar de uma vez.** Mostre a ficha em poucas linhas e peça um "ok" ou correção. Toda proposta só vale com o "ok" do usuário:
   - **Cliente:** nome, segmento e subnicho, produto ou promoção em foco no vídeo, público, tom.
   - **Fontes:** origem e quantidade de brutos e de referências.
   - **Duração:** proposta, com a base (quantos exemplos e de qual busca).
   - **Formato:** plataforma e proporção.
   - **Pedido:** música (a indicada ou uma em alta) e modo (`corte-musical` ou `tela-dividida`).
   - **Perguntas:** só as que o material não respondeu, no máximo 3, cada uma com um exemplo de resposta. Não pergunte o que a ficha já propõe (o "ok" cobre); se nada ficou sem resposta, não faça perguntas.

Com o "ok", passe para `montar-video`, que planeja e monta o draft no CapCut.
