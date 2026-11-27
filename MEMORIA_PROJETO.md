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
- O `gh auth login` conecta GitHub. Não há integração confirmada aqui para Google Ads, GA4, YouTube Studio ou publicação social; workers para analisar essas métricas, ajustar campanhas ou publicar ainda dependem desses acessos. Agentes conversacionais executam tarefas discretas e encerram; apenas rotinas configuradas em serviços externos, como Actions, continuam agendadas.
- Foram publicadas páginas estáticas compartilháveis com metadados OG/Twitter, vídeo oficial e evento `click_streaming` para as quatro músicas com mais cliques no recorte informado: Amor Eterno (Remix), Noite Sem Lua (Ao Vivo), Calorê e Enganar a Dor (Remix). Buscas permanecem identificadas como buscas; Calorê usa link direto confirmado do Apple Music.
