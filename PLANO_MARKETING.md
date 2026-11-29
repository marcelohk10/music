# Plano de crescimento — Marcelo Hacker

Objetivo: aumentar ouvintes reais das músicas, medindo o caminho entre divulgação, visita, clique para ouvir e, quando disponível, reprodução no serviço de música. Não confundir cliques com plays.

## Prioridade 1 — aproveitar a campanha atual

- [x] Registrar os dados das capturas e o contexto da campanha em `MEMORIA_PROJETO.md`.
- [x] Impedir que a busca do iTunes na página principal selecione a primeira música sem conferir artista e título.
- [x] Procurar links diretos do Apple Music na página de faixa com correspondência exata; identificar buscas quando não houver link.
- [x] Registrar cliques nas plataformas na página de faixa com o parâmetro `link_tipo` usado no relatório apresentado.
- [x] Publicar as melhorias no GitHub Pages e confirmar as páginas de compartilhamento prioritárias com HTTP 200.
- [x] Criar páginas estáticas de compartilhamento para as cinco faixas com mais cliques no recorte fornecido, com vídeo oficial, metadados sociais e evento de clique GA4. Calorê, Amor Eterno (Remix) e Bandido Acústico têm destinos diretos confirmados nas plataformas registradas; manter buscas identificadas nas faixas sem correspondência exata confirmada.
- [ ] Depois de publicar, conferir no GA4 DebugView os eventos de reprodução incorporada e comparar com as métricas do YouTube Studio; abertura/clique ainda não equivale a play.
- [ ] Confirmar reprodução e correspondência das versões nas plataformas de áudio; busca de plataforma não é link direto.
- [ ] Conferir Analytics e Google Ads no mesmo período e por campanha; identificar anúncios e páginas que levam a mais cliques de saída por visita.
- [ ] Rever a campanha existente com base nos dados reais, sem aumentar a verba sem autorização específica.

## Catálogo e descoberta

- [ ] Levantar os identificadores de todas as faixas e seus links diretos por plataforma; identificar lacunas e versões não confirmadas.
- [ ] Garantir reprodução ou alternativa funcional em cada página e testar no celular.
- [ ] Revisar prévias de compartilhamento, indexação e links de entrada para cada faixa.
- [ ] Identificar músicas com interesse crescente e direcionar visitantes para outras faixas relacionadas.

## YouTube e redes sociais

- [x] Consultar as orientações oficiais do YouTube para artistas: usar Shorts vinculados ao vídeo relacionado, organizar playlists e acompanhar novos espectadores e desempenho por música. Fontes: https://support.google.com/youtube/answer/18736733 e https://support.google.com/youtube/answer/18736729 .
- [x] Consultar o relatório de Geração de Demanda: analisar conversões configuradas e resultados por anúncio, além de cliques e impressões. Fonte: https://support.google.com/google-ads/answer/13695597 .
- [ ] Verificar acesso aos canais e aos dados reais de vídeos, retenção, origem e ouvintes.
- [ ] Preparar e testar versões de títulos, descrições e links para os vídeos prioritários, preservando o conteúdo existente.
- [ ] Localizar material audiovisual autorizado no projeto ou nas contas e produzir cortes para Shorts, Reels e TikTok quando houver fontes disponíveis.
- [ ] Medir resultados dos conteúdos por origem e adaptar os próximos com base nos dados.
- [ ] Não publicar ou enviar mensagens em contas externas sem autorização apropriada; registrar o que foi efetivamente feito.

## Medição

- [ ] Validar os eventos no Analytics em tempo real depois da publicação; cliques registrados não garantem reprodução.
- [ ] Comparar com Spotify for Artists, YouTube Studio e outros dados de ouvintes disponíveis, respeitando diferenças de período e atribuição.
- [ ] Registrar resultados, decisões, testes e limitações neste arquivo; não marcar como concluído trabalho apenas planejado.

## Certificação de direitos para Google Ads

- [x] Registrar que a OFFstep não emite carta de autorização/certificado; sugeriu ISRC e dados de registro do lançamento como documentação de apoio.
- [x] Registrar o lançamento aprovado de Calorê conforme screenshot da OFFstep: UPC `736084999830`, ISRC `QZNJV2606956`, lançamento em 25/07/2026.
- [ ] Obter do painel OFFstep o ISRC e os dados de registro dos lançamentos usados nos anúncios.
- [ ] Identificar o domínio, a página final ou o canal/vídeo do YouTube exatamente sinalizado no Google Ads.
- [ ] Com os comprovantes, preencher o [formulário oficial de certificação de direitos autorais do Google Ads](https://support.google.com/google-ads/contact/copyright). O Google decide se os documentos bastam; cada domínio requer certificação separada.
- Não enviar contranotificação DMCA sem uma reivindicação incorreta e documentação jurídica adequada.

## Estado verificado em 27/11/2026

- Atualização em 29/11: o workspace contém MP3s recentes em `~/Downloads` e vídeos locais em `exportados-youtube/`; `ffmpeg` está disponível. Os fatos abaixo da seção mantêm a data histórica de 27/11.
- Atualização em 29/11: também foram alteradas localmente as cinco páginas de faixa de maior prioridade, o smartlink, o player de catálogo, o sitemap e a auditoria automática. A página de Bandido Acústico usa links diretos Apple Music/Deezer já registrados para a faixa e link de busca no Spotify. Player incorporado registra início e progresso pela YouTube IFrame API; a publicação destas alterações locais ainda está pendente.
- Em 28–29/11 foram preparados vídeos MP4 para 12 Horas por Dia Rap (duas versões), Desconfigurou, Coração no Modo Avião, Bela Tchau e Você Vai Ouvir. Os quatro últimos têm versões 1080p com áudio AAC, capa incluída, logo e letras queimadas na imagem; existem também `.srt` separados. O tempo das legendas é aproximado e precisa de revisão se for exigida sincronização precisa.
- Nenhum desses vídeos foi publicado ao YouTube nesta rodada; uploads, URLs públicas e resultados continuam pendentes. As descrições de Bela Tchau e Você Vai Ouvir foram preparadas na conversa, ainda não publicadas.
- As melhorias de descoberta foram publicadas. Quatro páginas estáticas em `faixas/` têm metadados de compartilhamento, links de YouTube confirmados no catálogo e medição de clique; Calorê também tem link direto confirmado do Apple Music.
- As imagens entregues pelo Marcelo mostram a campanha ativa de Geração de Demanda com R$ 39/dia, R$ 126 de custo, 1,11 mil cliques e 27,4 mil impressões para 22–26/11/2026; no Analytics, 346 cliques de streaming e 282 usuários para 29/10–25/11/2026. São períodos diferentes e não provam plays. Não alterar o orçamento da campanha sem instrução específica.
- GitHub está conectado e publica o site. Não há integração confirmada para Google Ads, GA4, Spotify for Artists, YouTube Studio ou redes sociais. O login de GitHub não autoriza nem conecta essas contas.
- A auditoria automática do site passou em 27/11/2026 (run `45933908404`), incluindo as rotas internas novas. Ela verifica respostas HTTP, não reproduções nem ouvintes.
- Próxima dependência para otimização de mídia: ler Google Ads e GA4 na mesma janela e obter ouvintes/streams da plataforma. Não alterar campanha ou orçamento sem instrução específica.

## Lista completa de capacidades e andamento

### Posso fazer diretamente neste repositório

- [x] Guardar contexto, links das contas e indicadores que o artista compartilhou.
- [x] Fazer melhorias no site, SEO básico, páginas de lançamento, player incorporado, links rastreáveis e metadados sociais.
- [x] Criar textos, roteiros, calendário editorial e briefings de criativos com base nos dados e no catálogo existente.
- [x] Auditar localmente arquivos, links e códigos; revisar e atualizar o plano.
- [ ] Revisar visualmente as páginas novas em celular.
- [x] Preparar pacote editorial (títulos, descrições, legendas, roteiros curtos e CTAs) para as quatro faixas mais clicadas nas capturas (`MARKETING_CONTEUDO.md`).
- [ ] Mapear todas as faixas e IDs de vídeo já listados no catálogo para criar páginas de destino coerentes.
- [x] Adicionar páginas de compartilhamento para cinco faixas prioritárias, metadados OG/Twitter, links internos e rotas no sitemap; expandir para o restante do catálogo segue pendente.
- [x] Produzir vídeos 16:9 exportáveis para cinco faixas usando os MP3s e capas disponíveis localmente; arquivos em `exportados-youtube/`.
- [ ] Revisar sincronização das legendas aproximadas e gerar cortes verticais para Shorts/Reels/TikTok.
- [ ] Fazer upload dos vídeos, adicionar legendas SRT no YouTube e registrar URLs/descrições; medir visualizações e retenção no Studio.
- [x] Publicar mudanças do site no GitHub Pages após autenticação `gh` do usuário.

### Depende de conexão com contas ou plataforma externa

- [ ] Ler Google Ads, GA4, Spotify for Artists, YouTube Studio e métricas sociais em períodos comparáveis.
- [ ] Diagnosticar conversões e atribuição entre anúncio, site e streaming; diferenciar clique de ouvinte e play.
- [ ] Editar ou publicar campanha, orçamento, criativos, segmentação, vídeos e posts.
- [ ] Agendar e publicar Shorts, Reels e TikToks; responder comentários e medir desempenho.
- [ ] Confirmar playlists, URLs diretas e dados de catálogo nas contas de distribuidor e streaming.

As tarefas externas só passam a executáveis quando uma integração correspondente estiver conectada. A instalação sugerida de ferramentas não conta como conexão concluída.

## Benchmark de produto: Palco Ads e ferramentas semelhantes (27/11/2026)

- O Palco Ads apresenta um fluxo integrado: campanhas em Meta/Instagram, Spotify Ads e YouTube via Google Ads; criativos e públicos voltados à música; smartlinks; e relatórios que colocam mídia paga ao lado da evolução no Spotify. A mídia é paga diretamente nas contas do artista e não vem incluída na assinatura. Referências oficiais: [página do Palco Ads](https://palcoads.com.br/) e [guia de métricas](https://palcoads.com.br/blog/metricas-campanha-musical/).
- A Apple Music lista [Amor Eterno (Remix), de Marcelo Hacker](https://music.apple.com/us/song/1829435033); o link direto foi aplicado na página e no smartlink. Correspondência validada pelo catálogo oficial da Apple.
- A parte que vale replicar na operação de Marcelo é a rotina de decisão: definir um canal e objetivo por campanha, comparar anúncio e consumo da mesma faixa na mesma janela, esperar sete dias completos para avaliar tendências e mudar uma variável por vez. O próprio guia alerta que clique não é play.
- O site já cobre a primeira camada: páginas de compartilhamento por faixa, destino oficial de YouTube, buscas de streaming identificadas, link direto de Apple Music quando confirmado, medição GA4 e auditoria semanal. Campanhas, acompanhamento de ouvintes reais e publicação social continuam sem automação porque exigem conexões aos gerenciadores e perfis.
- TalkBack destaca smartlink rastreável e página de artista ([site oficial](https://talkback.com.br/)); Music24 reúne smartlinks, pre-saves, agendamento e dados de plataformas ([site oficial](https://www.music24.com/pt/about)). Esses recursos reforçam que a próxima lacuna do projeto é integração de dados e publicação, não mais uma página genérica.
