# Operação de crescimento — Marcelo Hacker

Objetivo: aumentar ouvintes reais e recorrentes. Métrica de clique é sinal intermediário; só plataformas de áudio/vídeo confirmam plays e ouvintes.

## Equipes e tarefas

| Equipe | Escopo | Estado | Entrega |
|---|---|---|---|
| Liderança / Operações | Manter prioridades, registrar decisões e consolidar entregas | Ativa (agente principal) | Este backlog + `MEMORIA_PROJETO.md` |
| Produto / Smartlink | Páginas, navegação e destino de streaming | Seis landing pages e player publicados; HTTP 200 confirmado; QA de reprodução e eventos ainda pendente | Player incorporado, links diretos e eventos por faixa |
| Catálogo / SEO | Metadados, rotas canônicas, sitemap e descoberta orgânica | Correções principais publicadas; expandir páginas e conferir indexação seguem pendentes | `catalogo.html`, `album.html`, `sitemap.xml` |
| Growth / Conteúdo | Vídeos de música, ganchos e peças curtas | Vídeos 16:9 e dois cortes verticais locais; revisão de legenda e upload pendentes | `exportados-youtube/`, `MARKETING_CONTEUDO.md` |
| Ads / Analytics | Diagnosticar aquisição e conversões com dados alinhados | Auditoria concluída; requer conexão para execução ao vivo | `PLANO_MARKETING.md` atualizado com recomendações |
| Distribuição social | Publicar e responder nas contas | Bloqueada por ausência de conta conectada | Posts programados/publicados com URLs e resultados |
| Operações automáticas | Auditoria técnica semanal do site via GitHub Actions | Configurada e verificada: execução manual concluída com sucesso em 27/11/2026 | Relatório no resumo da execução semanal |

## Backlog priorizado

### P0 — caminho até a música

- [x] Registrar contexto, métricas e limites em `MEMORIA_PROJETO.md`.
- [x] Corrigir busca do Apple Music para conferir artista e título antes de escolher uma faixa.
- [x] Diferenciar abertura do player de reprodução confirmada e evitar contagem genérica de saída para cliques interceptados no catálogo.
- [x] Normalizar acentos ao gerar slugs das páginas e links de faixa no catálogo.
- [x] Criar smartlink com as cinco faixas mais clicadas no recorte histórico e acrescentar Bonita Bonita como lançamento público com destino confirmado; incluir links oficiais, buscas identificadas e evento GA4 por faixa/plataforma (`ouvir.html`).
- [x] Adicionar smartlink ao catálogo e ao sitemap.
- [x] Configurar auditoria automática semanal e manual de páginas/recursos internos em `.github/workflows/site-audit.yml` e `scripts/audit_site.mjs`; validar execução concluída com sucesso em 27/11/2026 (run `45931089711`).
- [x] Ampliar o script da auditoria para descobrir e consultar todas as rotas listadas no sitemap e os recursos internos dessas páginas; a rotina continua verificando HTTP, não reprodução.
- [x] Padronizar o evento de saída da página individual com música, artista, tipo de link e destino.
- [ ] Revisar todos os destinos nas cinco faixas mais clicadas e confirmar versão: Amor Eterno (Remix), Noite Sem Lua (Ao Vivo), Calorê, Enganar a Dor (Remix) e Bandido Acústico. Apple Music confirmado no storefront BRA pela API oficial para as cinco (IDs 1829435033, 1829435034, 6793701992, 1829435014, 6768765445; artista/títulos correspondentes e `isStreamable=true`); ainda falta confirmar os demais destinos/plataformas.
- [x] Criar páginas estáticas de compartilhamento com metadados sociais, link oficial de YouTube e evento GA4 para as seis faixas prioritárias (`faixas/*.html`).
- [x] Incorporar player oficial nessas páginas e registrar início, marcos de 25/50/75% de cobertura assistida estimada e conclusão após cobertura estimada de 90%, separados do clique/abertura.
- [x] Padronizar `link_tipo`/`plataforma`, preservar rótulo do CTA, distinguir busca de link direto e propagar UTM/GCLID em `ouvir.html` e nas landing pages estáticas.
- [x] Criar páginas compartilháveis para Bandido Acústico e Bonita Bonita com links diretos confirmados de Apple Music e Deezer e incluir no sitemap e no smartlink.
- [x] Remover metatags duplicadas em `album.html` e preencher descrição, canonical e cards conforme o álbum carregado em JavaScript, incluindo a imagem de Twitter e URL OG.
- [x] Trocar no sitemap rotas antigas de busca e URLs com parâmetros redundantes pelas URLs canônicas de faixa (`?faixa=slug`).
- [ ] Expandir páginas com metadados estáticos às demais faixas do catálogo.
- [x] Publicar a sexta landing page de Bonita Bonita no smartlink e sitemap; commit `af9bca9`, Pages run `46325054167` concluído e URL respondeu HTTP 200.
- [ ] Conferir visualmente o site no mobile e confirmar os eventos no GA4 após publicação.
- [ ] Confirmar no GA4 DebugView, depois de publicar, que os eventos de reprodução chegam à propriedade.

### P1 — catálogo e conteúdo

- [ ] Consolidar lista única de lançamentos, versões, IDs de vídeo e URLs diretas confirmadas.
- [x] Criar pacote de roteiros curtos com ganchos, legendas, CTAs, métricas e UTM para as quatro faixas mais clicadas (`MARKETING_CONTEUDO.md`).
- [x] Montar MP4s 16:9 para 12 Horas por Dia Rap (duas versões), Desconfigurou, Coração no Modo Avião, Bela Tchau e Você Vai Ouvir; quatro vídeos recentes têm letra queimada e SRT separado com temporização aproximada.
- [x] Criar três cortes verticais de 30 segundos para cada faixa nova, com ganchos distintos, arte, letra queimada e CTA; arquivos locais em `exportados-youtube/`.
- [ ] Revisar temporização das legendas e adaptar os vídeos para Shorts, Reels e TikTok.
- [ ] Fazer upload dos vídeos e legendas, aplicar as descrições preparadas e registrar os links públicos; acompanhar visualizações, retenção e novos espectadores no YouTube Studio.
- [ ] Ajustar títulos, descrições, playlists e links dos vídeos prioritários após revisar o conteúdo existente.
- [ ] Fazer páginas de destino por faixa encaminharem para outras músicas relacionadas.
- [x] Rever sitemap para listar somente rotas canônicas de faixa, removendo variantes antigas com query de busca.

### P1 — campanha e análise

- [ ] Comparar Google Ads e GA4 no mesmo intervalo, com fuso, UTM e definição de clique documentados.
- [ ] Analisar campanha por anúncio, criativo, dispositivo, país/região e página final; otimizar dentro do orçamento existente.
- [ ] Conferir conversões configuradas e atribuição a sessões e cliques de saída; não chamar clique de play.
- [ ] Comparar com Spotify for Artists e YouTube Studio quando conectados; acompanhar ouvintes, retenção e recorrência.

### P2 — rotina de crescimento

- [ ] Rodar ciclo editorial semanal: revisar dados, escolher 2–3 músicas/conceitos, criar peças, publicar, registrar resultados e reaproveitar vencedores.
- [ ] Fazer retrospectiva semanal por música, formato, abertura, plataforma, retenção, compartilhamentos e visitas ao perfil/site.
- [ ] Atualizar este backlog e a memória após cada rodada, arquivando decisões antigas com data.

## Cadência da equipe

- **Rodada semanal:** leitura de métricas, revisão de links, seleção de prioridade, produção e publicação se as contas estiverem conectadas.
- **Rodada mensal:** comparar ouvintes reais, salvamentos/seguidores, fontes de descoberta e desempenho por faixa; mudar uma variável de campanha por vez.
- **Gatilho de revisão imediata:** link quebrado, versão incorreta, aumento anormal de cliques sem crescimento de consumo, ou anúncio reprovado.

## Acessos e limites

- O histórico fornecido mostra Google Ads Demand Gen com R$ 39/dia, R$ 126 de custo, 1,11 mil cliques e 27,4 mil impressões entre 22–26/11/2026. GA4 mostrou 346 cliques de streaming e 282 usuários entre 29/10–25/11/2026. Períodos diferentes: não comparar como taxa de conversão.
- Nenhum agente deve mudar orçamento, publicar ou responder em contas sem integração conectada e autorização; registrar URL/prova da publicação quando ocorrer.
- Em 04/12/2026 foi localizada e sugerida a conexão do vidIQ, que oferece publicação/agenda e métricas de YouTube. A sugestão ainda não confirma instalação nem conexão; não usar até a conta estar conectada. O envio dos vídeos e o acesso ao YouTube Studio continuam pendentes.
- O único worker persistente atualmente é a auditoria semanal no GitHub Actions; ela verifica respostas HTTP de páginas e recursos internos, não mede plays nem publica conteúdo. Agentes de Codex nesta conversa executam tarefas discretas e encerram.
- Relatório recorrente de Ads/Analytics depende de acesso/API do Google Ads e GA4; publicação social depende de integração autorizada da plataforma. O login de `gh auth login` habilita GitHub, não essas contas.
- Atualização em 29/11: há MP3s em Downloads e vídeos recém-gerados em `exportados-youtube/`; a afirmação acima descrevia a rodada histórica de 27/11 e não o estado atual. Arquivo de vídeo local não significa upload nem reprodução pública.

## Verificação de destino — 04/12/2026

- As seis páginas prioritárias responderam HTTP 200 em 04/12/2026.
- Os seis IDs de YouTube ligados a essas páginas responderam ao endpoint público oEmbed com os títulos esperados e autor “Marcelo Hacker - Topic”. Isso confirma que os vídeos estão disponíveis como recursos públicos do YouTube; não confirma que o player dentro das páginas funcione em todos os navegadores nem conta reproduções.
- A sessão CUA desta rodada retornou “The browser access host is unavailable”; por isso nenhum upload ao canal pôde ser feito. Não há publicação dos novos MP4s nesta rodada.
- Próximo passo de maior impacto ainda é publicar os dois vídeos longos e os seis Shorts, e depois medir retenção/ouvintes no YouTube Studio; o acesso ao canal precisa estar disponível para concluir isso.

## Link direto YouTube Music publicado — 04/12/2026

- Adicionado link YouTube Music com o mesmo ID do vídeo oficial nas seis páginas de faixa e no smartlink. Os seis endereços music.youtube.com/watch?v=… responderam HTTP 200; o link de Noite Sem Lua foi validado também pelo oEmbed com o título correspondente.
- O evento GA4 agora classifica music.youtube.com como YouTube Music, separado de YouTube. Commit f635dde; GitHub Pages run 47330944688 concluído com sucesso; smartlink, seis páginas e script público responderam HTTP 200.
- Isso reduz um passo para quem prefere YouTube Music. Ainda não há confirmação de aumento de streams ou ouvintes.
- Noite Sem Lua (Ao Vivo), uma das faixas mais clicadas no recorte histórico, agora abre diretamente no Apple Music brasileiro pelo ID 1829435034. A API pública da Apple confirmou título, artista, país BRA e disponibilidade de streaming; a URL direta retornou HTTP 200. Atualização publicada no commit 685cbf5; Pages run 47332094773 concluiu com sucesso. O smartlink e a página de faixa pública exibem o link direto.
- Enganar a Dor (Remix), outra das cinco faixas mais clicadas no recorte histórico, também foi confirmada pela API pública da Apple no storefront BRA (track ID 1829435014; artista e título exatos; streamable). O botão de Apple Music agora abre a gravação direta no smartlink e na página da faixa. Commit 849de49; Pages run 47332750598 concluído; a URL direta retornou HTTP 200 e foi encontrada na página pública.

## Página de streaming reorganizada — 04/12/2026

- index.html agora apresenta CTA principal por dispositivo, cinco destinos compactos na ordem Spotify / Apple Music / YouTube Music / Deezer / TikTok Music, prévia outline abaixo da lista, CTA “Gostou? Ouça completa” ao atingir 20s ou ao terminar, e evento previa_fim. Eventos click_streaming e click_preview mantêm os nomes e parâmetros musica/link_tipo; chamadas usam transport_type beacon antes da navegação.
- A primeira tela agora aparece antes de aguardar Apple/Deezer; links genéricos são substituídos por faixas diretas somente após correspondência confirmada. Amazon Music, SoundCloud e Tidal continuam no grupo Mais plataformas.
- Publicado no commit e0f70fc; GitHub Pages run 47355744742 concluiu com sucesso. A página servida contém o botão principal, transport_type beacon e previa_fim. A automação do Chromium segue indisponível; o encaixe visual em 360×640 ainda não foi verificado em navegador. Sem novos dados de plays/ouvinte para avaliar aumento.
- A busca pública do Spotify para Noite Sem Lua (Ao Vivo) não expôs um Spotify track ID; não inventar link direto. O fallback existente de busca permanece.
- [x] Corrigir a etiqueta TikTok Music no smartlink para “TikTok · sons”; preservar URL e `link_tipo: TikTok Music` para manter a série histórica do GA4. O serviço standalone encerrou em 28/11/2024; a URL atual abre a busca de músicas do TikTok. Fonte: TechCrunch, 24/09/2024, https://techcrunch.com/2024/09/24/bytedance-is-shutting-down-tiktok-music-globally/.
- A API oficial da Apple confirmou Amor Eterno (Remix) por Marcelo Hacker no storefront brasileiro (track ID 1829435033, streamable). A landing page usava `/us/song/`; corrigida para o link `/br/album/` da faixa. Revisão das demais plataformas e versões nas cinco faixas continua aberta.

## GA4 — leitura das capturas de 03–04/12/2026

- O relatório mostra média de engajamento de 5 s e 0,28 sessões engajadas por usuário ativo. No período: 3,1 mil visualizações; cerca de 1,8 mil `page_view_song`/`song_landing_view`; `click_streaming` teve 37 eventos e 26 usuários.
- `Noite Sem Lua (Ao Vivo)` lidera com 29 cliques de streaming e 22 usuários; por destino: Spotify 17, Apple Music 10, YouTube Music 5, Deezer 3, Amazon Music 2. São cliques de saída, não reproduções confirmadas.
- O código disparava `search_submitted` também ao abrir uma página com `?artista=...&musica=...`; o relatório tinha cerca de 1,8 mil desses eventos, próximo ao volume de entradas por URL. Corrigido para contar apenas buscas iniciadas no formulário. O período inclui dados anteriores e posteriores ao deploy mobile; não serve sozinho para medir o efeito da mudança.
- A captura do Google Ads para 02–04/12 mostra `click_streaming` importado do GA4, ativo e marcado como Principal, mas “Incluída nas metas da conta: Não”; aparecem 17,99 em Todas as conversões e valor 2,00. Esse evento é clique de saída, não play. Não sabemos se a campanha usa meta específica; conferir a meta da campanha antes de mudar a otimização. Período diferente do GA4, então não comparar contagens diretamente.

## Acompanhamento de escutas na página — 07/12/2026

- Linha de base no GA4, 03–04/12: 2.690 sessões no total. Na tabela de URLs completas, 2.667 sessões em URLs com artista e música e 8 na home sem faixa (3 no endereço limpo e 5 com parâmetros sem faixa). `google / cpc` trouxe 2.574 sessões. As principais URLs tiveram 1.722 sessões e 1,74% com `click_streaming` em **Noite Sem Lua (Ao Vivo)**, e 837 sessões e 0,48% em **Bandido Acústico**. São taxas de sessões com clique, medidas antes do player na primeira tela.
- No Google Ads, as URLs finais dos dois anúncios já incluíam a música. De 04–07/12, juntos receberam 53.853 de 58.324 impressões (92%) e 2.441 de 2.576 cliques (95%). Essa distribuição explica por que essas faixas lideraram as entradas. Não usar os dois períodos para calcular conversão de anúncio em visita.
- Mudança de 07/12: a home abre com **Noite Sem Lua (Ao Vivo)** em destaque e sugere **Bandido Acústico**. Quem chega por URL de faixa vê o próprio vídeo no topo quando há vídeo cadastrado ou ID válido fornecido no link. O play é acionado pelo controle do YouTube. O botão externo prioriza um link direto conhecido.

| Evento no GA4 | Ação medida |
| --- | --- |
| `home_listen_view` | Entrada na home sem faixa, com a faixa em destaque. |
| `song_landing_view` | Abertura da página com artista e música na URL, mantendo a medição existente. |
| `youtube_playback_started` | O player entrou em reprodução pela primeira vez na página. `player_location` distingue `home` e `song`. |
| `youtube_playback_30s` | Cerca de 30 segundos em reprodução no player do site, sem somar saltos grandes do controle de tempo. |
| `click_streaming` | Clique de saída. `destino_tipo` distingue `direto` de `busca`. |
| `click_next_track` | Clique para conhecer a faixa sugerida, registrada em `next_track`. |

Comparar a primeira semana completa após a publicação com a linha de base pelo mesmo canal e por faixa. Usar sessões com pelo menos um evento, divididas pelas sessões de entrada, para obter as taxas de play, 30 segundos, saída para link direto e próxima faixa. Conferir a chegada dos eventos antes de interpretar as diferenças. Na leitura de `youtube_playback_started`, separar a home e as páginas de faixa com `player_location` para que os eventos de outras páginas não entrem no mesmo funil. O tempo do player não comprova som audível, contagem pública do YouTube nem reprodução em outro serviço. Conferir ouvintes e streams nos painéis dos artistas, por música e período.

## Descoberta e compartilhamento — 07/12/2026

- A home e as páginas de faixa com parâmetros apontam para `ouvir.html`. A página de descoberta reúne seis vídeos oficiais num player e oferece escolhas por clima: saudade, acústico, cantar junto e levantar o astral. Os links de cada faixa continuam acessíveis no HTML e por endereço próprio para quem chega pela busca.
- `open_music_discovery` mede a abertura pela home ou por uma faixa. `discovery_track_selected` inclui `selection_method` e, nas escolhas de clima, `mood`. `discovery_second_track_played` dispara uma vez quando o player inicia uma segunda música distinta na visita. Usar sessões com esse evento divididas pelas sessões que iniciaram uma música com `player_location=discovery`.
- O botão “Mandar pra alguém” compartilha a página da faixa. `share_track` só é registrado quando o navegador confirma o compartilhamento ou a cópia. O link usa `utm_source=marcelo_site`, `utm_medium=share` e `utm_campaign=descobrir_musicas` para medir as sessões de retorno e os cliques dessas visitas.
