(() => {
    let apiReady;

    function loadYouTubeAPI() {
        if (window.YT?.Player) return Promise.resolve(window.YT);
        if (!apiReady) {
            apiReady = new Promise((resolve, reject) => {
                const previous = window.onYouTubeIframeAPIReady;
                window.onYouTubeIframeAPIReady = () => {
                    resolve(window.YT);
                    if (typeof previous === 'function') previous();
                };
                const script = document.createElement('script');
                script.src = 'https://www.youtube.com/iframe_api';
                script.async = true;
                script.onerror = () => {
                    script.remove();
                    apiReady = null;
                    reject(new Error('YouTube API unavailable'));
                };
                document.head.append(script);
            });
        }
        return apiReady;
    }

    window.mountInlineYouTube = function (container, { videoId, title, onEvent, onPlay }) {
        const watchUrl = 'https://www.youtube.com/watch?v=' + videoId;
        const fallback = document.createElement('a');
        fallback.href = watchUrl;
        fallback.target = '_blank';
        fallback.rel = 'noopener';
        fallback.className = 'inline-video-fallback';
        fallback.textContent = 'Abrir vídeo no YouTube ↗';
        fallback.addEventListener('click', () => {
            player?.pauseVideo?.();
            onEvent('click_youtube', { destination_url: watchUrl });
        });
        let player;
        if (!/^https?:$/.test(location.protocol)) {
            container.replaceChildren(fallback);
            return null;
        }

        const embedUrl = new URL('https://www.youtube.com/embed/' + videoId);
        embedUrl.search = new URLSearchParams({
            enablejsapi: '1', origin: location.origin, playsinline: '1', rel: '0'
        });
        const iframe = document.createElement('iframe');
        iframe.title = 'Vídeo de ' + title;
        iframe.src = embedUrl.href;
        iframe.allow = 'encrypted-media; picture-in-picture; fullscreen';
        iframe.allowFullscreen = true;
        iframe.referrerPolicy = 'strict-origin-when-cross-origin';
        container.replaceChildren(iframe, fallback);

        let disposed = false;
        let timer;
        let started = false;
        let reached30 = false;
        let lastSample;
        let playedSeconds = 0;

        function sample() {
            const time = player.getCurrentTime();
            const now = performance.now();
            const rate = player.getPlaybackRate() || 1;
            if (lastSample && Number.isFinite(time)) {
                const elapsed = (now - lastSample.now) / 1000;
                const mediaDelta = (time - lastSample.time) / rate;
                // Gaps and jumps in the playhead don't count as listening time.
                if (elapsed <= 3 && mediaDelta > 0 && mediaDelta <= elapsed + 0.35) {
                    playedSeconds += Math.min(elapsed, mediaDelta);
                }
                if (playedSeconds >= 30 && !reached30) {
                    reached30 = true;
                    stopSampling();
                    onEvent('youtube_playback_30s', { watched_seconds_approx: Math.floor(playedSeconds) });
                    return;
                }
            }
            lastSample = { time, now };
        }

        function stopSampling() {
            clearInterval(timer);
            timer = undefined;
            lastSample = undefined;
        }

        loadYouTubeAPI().then(YT => {
            if (disposed) return;
            function handleState(state) {
                if (disposed) return;
                if (state !== YT.PlayerState.PLAYING) {
                    stopSampling();
                    return;
                }
                onPlay?.();
                if (!started) {
                    started = true;
                    onEvent('youtube_playback_started');
                }
                if (!reached30 && timer === undefined) {
                    sample();
                    timer = setInterval(sample, 1000);
                }
            }
            player = new YT.Player(iframe, {
                events: {
                    onReady: ({ target }) => handleState(target.getPlayerState()),
                    onStateChange: ({ data }) => handleState(data),
                    onError() {
                        if (disposed) return;
                        stopSampling();
                        player?.destroy();
                        player = undefined;
                        container.replaceChildren(fallback);
                    }
                }
            });
        }).catch(() => {
            // The native player and the link can still work without JavaScript tracking.
        });

        return {
            pause() {
                player?.pauseVideo?.();
            },
            destroy() {
                disposed = true;
                stopSampling();
                player?.destroy();
                container.replaceChildren();
            }
        };
    };
})();
