# Memória do projeto musical — Marcelo Hacker

## Objetivo e modo de trabalho

- O site deste repositório divulga as músicas de Marcelo Hacker. O objetivo principal é conseguir mais ouvintes reais e melhorar os resultados das músicas, não apenas aumentar visitas ou produzir ideias genéricas.
- Marcelo espera execução prática e continuidade do trabalho anterior. Examine o projeto e os dados disponíveis antes de pedir que ele repita informações. Não atribua a ele tarefas que possam ser feitas diretamente.
- Links diretos para a faixa correta e reprodução confiável são prioridades em todo o catálogo e nas plataformas disponíveis. Não apresente uma busca como se fosse um link direto; não invente URLs nem confunda versões, remixes ou apresentações ao vivo.
- Cliques em links de streaming não comprovam reproduções, ouvintes ou conversões dentro das plataformas. Verifique os resultados onde os dados estiverem disponíveis e seja transparente sobre limitações.
- Marcelo quer aproveitar ideias de plataformas como Palco Ads para suas próprias músicas, sem necessariamente construir uma plataforma para outros artistas. Ele também pediu ações com custo adicional zero; isso não significa que a campanha paga existente tenha sido pausada ou que seu orçamento tenha mudado.

## Site e implementação

- Site: https://marcelohk10.github.io/music/ . Arquivos principais: `index.html`, `catalogo.html`, `faixa.html` e `album.html`.
- O projeto já possui catálogo, páginas de faixas e álbuns, incorporação de YouTube, links de streaming, compartilhamento e eventos de Analytics. Há buscas como alternativa em alguns links; a cobertura de links diretos e a reprodução precisam ser verificadas para todas as faixas.
- O ID Google Analytics presente no código é `G-2VQ0ZJ5JEY`. O nome exibido na propriedade contém “carra rac racing racha brasil”, mas os dados mostrados por Marcelo são do site musical; não confundir o nome da propriedade com o assunto do site.
- Em 26/11/2026 havia alterações locais em `faixa.html` para links conhecidos de Apple Music e Deezer e medição de cliques. Verificar estado e publicação antes de presumir que estejam no ar.

## Dados fornecidos por Marcelo em 26/11/2026

- Google Analytics, evento `click_streaming`: https://analytics.google.com/analytics/web/?authuser=0#/a165992214p232865868/reports/dashboard?params=_r..dimension-value%3D%7B%22dimension%22:%22eventName%22,%22value%22:%22click_streaming%22%7D&restoreUserState=true&r=events-overview
- Captura do Analytics para 29/10–25/11/2026: 346 eventos de clique e 282 usuários. Entre as músicas visíveis: Amor Eterno (Remix) 78, Noite Sem Lua (Ao Vivo) 69, Calorê 64, Enganar a Dor (Remix) 60 e Bandido Acústico 50. Por destino: Apple Music 131, YouTube Music 89, Spotify 55, TikTok Music 36, Amazon Music 25 e SoundCloud 7. Estes números são uma fotografia histórica e não são contagens confirmadas de plays.
- Google Ads, campanha “Catálogo musical | Geração de Demanda | até 5 dez.”: https://ads.google.com/aw/overview?campaignId=24368750094&ocid=135003448&workspaceId=0&ascid=135003448&euid=136886848&__u=9281573952&uscid=135003448&__c=7445567352&authuser=0
- Captura da campanha para 22–26/11/2026: campanha ativada, orçamento exibido de R$ 39/dia, 1,11 mil cliques, 27,4 mil impressões, CPC médio de R$ 0,11 e custo de R$ 126. São dados históricos; verificar estado e período atuais antes de tomar decisões. Os períodos do Analytics e Ads são diferentes e não devem ser comparados diretamente.
- Os links acima identificam as telas fornecidas pelo usuário; acesso efetivo depende da sessão e das permissões disponíveis. Não alterar orçamento, publicar anúncios ou presumir autorização para novos gastos sem instrução apropriada.

## Estado de publicação e acessos verificado em 27/11/2026

- As alterações locais do site e os arquivos de operação foram reunidos no commit `0bce43b` (`Improve music discovery pages and marketing workflow`).
- Marcelo concluiu `gh auth login` como `marcelohk10`; as mudanças foram enviadas ao repositório `marcelohk10/music` e o GitHub Pages publicou `https://marcelohk10.github.io/music/ouvir.html` com HTTP 200. Commits incluem `0bce43b`, `b4356ff`, `167fcc9` e `524e47f`.
- A auditoria técnica semanal em `.github/workflows/site-audit.yml` foi executada manualmente com sucesso em 27/11/2026 (run `45931089711`). A agenda é segunda-feira às 12:00 UTC (09:00 em São Paulo); verifica páginas e recursos internos por HTTP e registra o relatório no resumo da execução. Não confirma reprodução, plays ou ouvintes.
- O `gh auth login` conecta GitHub, não Google Ads nem GA4. Em 04/12/2026 foi localizada e sugerida a conexão do vidIQ para YouTube (publicação, agenda e métricas), mas a conta ainda não está conectada. Não enviar vídeos nem alegar acesso ao Studio até confirmar a conexão. Agentes conversacionais executam tarefas discretas e encerram; apenas rotinas configuradas em serviços externos, como Actions, continuam agendadas.
- Foram publicadas páginas estáticas compartilháveis com metadados OG/Twitter, vídeo oficial e evento `click_streaming` para as quatro músicas com mais cliques no recorte informado: Amor Eterno (Remix), Noite Sem Lua (Ao Vivo), Calorê e Enganar a Dor (Remix). Buscas permanecem identificadas como buscas; Calorê usa link direto confirmado do Apple Music.

## Direitos autorais para anúncios do Google

- Resposta da distribuidora OFFstep compartilhada pelo Marcelo: titularidade/licenciamento é do artista ou detentor dos direitos; a OFFstep distribui o material e não emite certificado de direitos autorais nem carta de autorização. A OFFstep sugeriu usar documentação de ISRC e dados de registro do conteúdo/lançamento como apoio; a aceitação e aprovação da campanha cabem ao Google Ads.
- Busca local no repositório em 27/11/2026 não encontrou ISRC nem UPC/EAN. Não inventar códigos nem declarar titularidade de obras sem documentação.
- A política oficial do Google Ads diz que proprietário ou pessoa legalmente autorizada precisa solicitar certificação para usar conteúdo protegido nos anúncios. O formulário pede identificar o domínio, página de destino ou canal do YouTube sinalizado. Cada domínio exige certificação separada. Referência: https://support.google.com/adspolicy/answer/6018015?hl=pt-br (formulário oficial: https://support.google.com/google-ads/contact/copyright).
- Próximo passo: localizar no painel OFFstep os ISRCs e registros dos lançamentos anunciados, identificar qual vídeo/domínio/destino foi sinalizado e anexar os comprovantes ao formulário do Google. Não enviar contranotificação DMCA, que é uma declaração formal, sem base válida e instrução específica do titular.
- O screenshot do painel OFFstep enviado pelo Marcelo mostra o álbum/single **Calorê** como aprovado, data de lançamento 25/07/2026, UPC `736084999830` e ISRC `QZNJV2606956`. Isso confirma os códigos exibidos no registro do lançamento; não equivale a certificado de direitos autorais do Google. Ainda faltam os códigos/documentos dos outros lançamentos que estiverem no anúncio.

## Materiais audiovisuais preparados localmente (28–29/11/2026)

- A pasta `exportados-youtube/` agora contém vídeos MP4 para **12 Horas por Dia Rap** (duas versões), **Desconfigurou**, **Coração no Modo Avião**, **Bela Tchau** e **Você Vai Ouvir**. As quatro faixas mais recentes foram renderizadas em 1920×1080 com áudio AAC, capa embutida no MP3 e logo Marcelo Hacker.
- Também foram preparados três cortes verticais de 30 segundos em 720×1280 para cada faixa (**Bela Tchau** e **Você Vai Ouvir?**), com ganchos de refrão, resistência/liberdade e pergunta/narrativa/coro, além de título/artista, letra queimada e CTA. Quadros de prévia de dois formatos foram conferidos visualmente e correspondem às faixas. Esses arquivos locais ainda não foram publicados.
- As quatro faixas recentes também têm legenda queimada no vídeo e arquivo `.srt` separado: `desconfigurou.srt`, `coracao-modo-aviao.srt`, `bela-tchau.srt` e `voce-vai-ouvir.srt`. As marcações de tempo foram estimadas a partir das letras nos metadados, não alinhadas por reconhecimento de voz; revisar antes de apresentar como sincronização precisa.
- As descrições para YouTube de **Bela Tchau** e **Você Vai Ouvir** foram redigidas nesta conversa. São textos prontos para colar, ainda não publicados nem salvos em metadados dos vídeos.
- Os arquivos estão preparados no workspace e não foram enviados ao YouTube. Não há URL de publicação, alcance, reprodução nem ouvinte confirmado para essas novas faixas. Antes de adicioná-las a catálogo público, smartlink ou sitemap, confirmar upload/URL oficial e o lançamento/distribuição.

## Melhoria publicada do funil e da medição (29/11/2026)

- Foi criada a página estática compartilhável `faixas/bandido-acustico.html` para **Bandido Acústico**, a quinta faixa mais clicada no screenshot histórico do GA4 (50 cliques); Apple Music e Deezer usam links diretos identificados no código, Spotify permanece identificado como busca, e a página entrou no `sitemap.xml` e no smartlink `ouvir.html`.
- Seis páginas estáticas prioritárias incorporam o vídeo oficial do YouTube, usam miniatura própria do vídeo no preview social e mantêm o CTA externo como alternativa. O botão de compartilhamento registra o evento apenas após confirmação do navegador. As cinco primeiras e o smartlink foram publicados no commit `f02bb2c`; Bonita Bonita foi incluída no commit `af9bca9`, Pages run `46325054167` passou, e sua URL respondeu HTTP 200.
- O player no catálogo e nas páginas estáticas registra `youtube_playback_started`, `youtube_playback_progress` (25/50/75% de cobertura assistida estimada) e `youtube_playback_completed` (após 90% da duração coberta), separados do evento de abertura/clique. A medição estima trechos únicos assistidos para não somar novamente quando alguém volta ou repete uma parte; não mede streams em serviços externos.
- Em `ouvir.html` e nas páginas estáticas, o evento existente `click_streaming` padroniza `link_tipo`/`plataforma`, preserva o rótulo do CTA, distingue busca de link direto e envia UTM/GCLID da página de entrada. A publicação foi confirmada por HTTP; não houve acesso ao DebugView/GA4 para confirmar chegada dos eventos.
- A home ganhou descrição de busca e deixou de limitar o zoom móvel. `scripts/audit_site.mjs` agora inclui todas as rotas do sitemap e seus recursos internos; continua sendo uma checagem HTTP, sem confirmar players, eventos, plays ou ouvintes.
- O código está publicado no GitHub Pages. Não há crescimento de audiência ou dados de reprodução confirmados; o navegador de YouTube Studio e a propriedade GA4 não estavam conectados nesta sessão.

## Checagem dos destinos públicos (04/12/2026)

- As seis páginas prioritárias responderam HTTP 200. Os seis vídeos oficiais ligados a elas também foram confirmados via oEmbed do YouTube, que retornou os títulos correspondentes e o canal “Marcelo Hacker - Topic”.
- Esses sinais confirmam que páginas e vídeos estão disponíveis, mas não provam reprodução iniciada no player incorporado, streams de áudio ou novos ouvintes.
- A automação do navegador retornou “The browser access host is unavailable”. Os MP4s de Bela Tchau e Você Vai Ouvir? continuam locais e ainda não publicados; enviar ao canal e consultar YouTube Studio permanece pendente.
- Depois dessa checagem, o smartlink e as seis páginas prioritárias passaram a oferecer links diretos para YouTube Music usando os mesmos IDs dos vídeos oficiais. O evento de saída distingue YouTube Music de YouTube. Os seis links YT Music responderam HTTP 200; o link de Noite Sem Lua foi confirmado pelo oEmbed com título e canal corretos. Publicação do site: commit f635dde, run 47330944688 concluído; as oito URLs públicas conferidas responderam HTTP 200. Nenhum crescimento de streams ou ouvintes foi medido.
- A API pública da Apple confirmou no storefront brasileiro que “Noite Sem Lua (Ao Vivo)” por Marcelo Hacker é streamável e forneceu o link direto ID 1829435034. O link foi publicado na landing page e no smartlink (commit 685cbf5; Pages run 47332094773 sucesso); o HTML público dos dois destinos contém esse URL. Isso reduz uma busca intermediária, mas não comprova um play ou ouvinte novo.
- Também foi confirmado “Enganar a Dor (Remix)” de Marcelo Hacker no catálogo brasileiro da Apple (track ID 1829435014, streamable). Substituída a busca pelo link direto no smartlink e na landing page; commit 849de49, GitHub Pages run 47332750598 concluído, página pública e URL direta verificados. A contagem de plays e ouvintes continua sem confirmação.
- Em 04/12/2026, index.html foi reorganizado para tráfego de anúncios mobile: CTA principal por dispositivo, cinco destinos compactos visíveis logo no cartão, preview outline, CTA pós-prévia após 20s ou fim, evento previa_fim, preservando click_streaming/click_preview e musica/link_tipo. Resultados e plataformas aparecem antes da espera das APIs; links diretos só substituem buscas quando confirmados por correspondência exata. Commit e0f70fc, GitHub Pages run 47355744742 sucesso e HTML público contém os marcadores de implementação. Não houve verificação visual 360×640 porque o host do navegador continua indisponível, nem medição de novos ouvintes. Spotify público não forneceu ID direto verificável para Noite Sem Lua; manter busca.
