# Plano de crescimento — Marcelo Hacker

Objetivo: aumentar ouvintes reais das músicas, medindo o caminho entre divulgação, visita, clique para ouvir e, quando disponível, reprodução no serviço de música. Não confundir cliques com plays.

## Prioridade 1 — aproveitar a campanha atual

- [x] Registrar os dados das capturas e o contexto da campanha em `MEMORIA_PROJETO.md`.
- [x] Impedir que a busca do iTunes na página principal selecione a primeira música sem conferir artista e título.
- [x] Procurar links diretos do Apple Music na página de faixa com correspondência exata; identificar buscas quando não houver link.
- [x] Registrar cliques nas plataformas na página de faixa com o parâmetro `link_tipo` usado no relatório apresentado.
- [ ] Testar as alterações no navegador e publicar o site.
- [ ] Verificar destinos e reprodução das faixas mais clicadas: Amor Eterno (Remix), Noite Sem Lua (Ao Vivo), Calorê e Enganar a Dor (Remix), incluindo versões corretas.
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

## Estado verificado em 26/11/2026

- O workspace contém o site, capas e banners, mas nenhum arquivo local de áudio ou vídeo. Não há, portanto, fonte audiovisual local para montar e exportar um Short/Reel sem obter o vídeo original.
- `ffmpeg` não está disponível no ambiente detectado.
- A busca do Apple Music e a medição de clique foram ajustadas localmente em `faixa.html` e `index.html`; a sintaxe JavaScript foi verificada, mas o fluxo visual ainda não foi testado no navegador.
- As imagens entregues pelo Marcelo mostram a campanha ativa de Geração de Demanda com R$ 39/dia, R$ 126 de custo, 1,11 mil cliques e 27,4 mil impressões para 22–26/11/2026; no Analytics, 346 cliques de streaming e 282 usuários para 29/10–25/11/2026. São períodos diferentes e não provam plays. Não alterar o orçamento da campanha sem instrução específica.
- Não existe ferramenta de navegador/contas conectada nesta sessão. Foram localizadas sugestões de integrações para Ads/Analytics e publicação social, mas nenhuma está instalada/conectada até esta verificação. Não marcar publicação externa como concluída sem confirmação técnica.
- Próximo passo executável no repositório: verificar, corrigir e publicar as melhorias do site, se houver autorização de publicação disponível; depois medir os eventos. Próximo passo externo: conectar uma integração de marketing para ler dados reais e publicar posts/vídeos.

## Lista completa de capacidades e andamento

### Posso fazer diretamente neste repositório

- [x] Guardar contexto, links das contas e indicadores que o artista compartilhou.
- [x] Fazer melhorias no site, SEO básico, páginas de lançamento, player incorporado, links rastreáveis e metadados sociais.
- [x] Criar textos, roteiros, calendário editorial e briefings de criativos com base nos dados e no catálogo existente.
- [x] Auditar localmente arquivos, links e códigos; revisar e atualizar o plano.
- [ ] Finalizar verificação visual das mudanças locais e corrigir qualquer falha encontrada.
- [ ] Preparar pacote editorial (títulos, descrições, legendas, roteiros curtos e CTAs) para as quatro faixas mais clicadas nas capturas.
- [ ] Mapear todas as faixas e IDs de vídeo já listados no catálogo para criar páginas de destino coerentes.
- [ ] Otimizar descoberta orgânica: links internos entre faixas, títulos e descrições, cards de compartilhamento e sitemap.
- [ ] Produzir um vídeo vertical exportável quando houver fonte de vídeo/áudio acessível ou ferramenta de edição disponível.
- [ ] Publicar as mudanças do site no GitHub Pages, se o fluxo de publicação funcionar e a autorização estiver coberta.

### Depende de conexão com contas ou plataforma externa

- [ ] Ler Google Ads, GA4, Spotify for Artists, YouTube Studio e métricas sociais em períodos comparáveis.
- [ ] Diagnosticar conversões e atribuição entre anúncio, site e streaming; diferenciar clique de ouvinte e play.
- [ ] Editar ou publicar campanha, orçamento, criativos, segmentação, vídeos e posts.
- [ ] Agendar e publicar Shorts, Reels e TikToks; responder comentários e medir desempenho.
- [ ] Confirmar playlists, URLs diretas e dados de catálogo nas contas de distribuidor e streaming.

As tarefas externas só passam a executáveis quando uma integração correspondente estiver conectada. A instalação sugerida de ferramentas não conta como conexão concluída.
