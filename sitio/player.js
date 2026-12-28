// Las cuatro series compactas comparten navegación. Los capítulos no inician la reproducción.
(() => {
    const videos = window.TRAINING_VIDEOS;
    const filters = document.getElementById('filters');
    const list = document.getElementById('list');
    const stage = document.getElementById('stage');
    let filter = '';
    let current;

    function show(video, start = 0) {
        current = video.number;
        const ready = video.status === 'disponible';
        const source = video.file + (start > 0 && Number.isFinite(start) ? '#t=' + start : '');
        stage.innerHTML = `<div class="media">${ready
            ? `<video controls playsinline preload="metadata"><source src="${source}" type="video/mp4">
               <track kind="subtitles" srclang="es" src="${video.subtitles}" default></video>`
            : '<div class="placeholder">Video en preparación</div>'}</div>
            <div class="body"><h2>${video.title}</h2>
              <div class="meta">Para: ${video.audienceLabel} · ${video.minutes || '—'} min</div>
              <p>${video.summary}</p>
              <div class="topics"><h3>En este video</h3><ul>${video.covers.map(x => `<li>${x}</li>`).join('')}</ul></div>
            </div>`;
        for (const item of list.querySelectorAll('button')) item.setAttribute('aria-current', String(+item.dataset.n === video.number));
    }

    function draw() {
        filters.replaceChildren();
        list.replaceChildren();
        for (const role of window.TRAINING_ROLES) {
            const button = document.createElement('button');
            button.textContent = role.label;
            button.setAttribute('aria-pressed', String(filter === role.key));
            button.onclick = () => {
                filter = filter === role.key ? '' : role.key;
                draw();
            };
            filters.append(button);
        }
        for (const video of videos.filter(v => !filter || v.audience.includes(filter))) {
            const button = document.createElement('button');
            button.className = 'item';
            button.dataset.n = video.number;
            button.innerHTML = `<span class="n">${video.number}</span><span>${video.title}<span class="s">${video.audienceLabel}</span></span>`;
            button.onclick = () => {
                history.replaceState(null, '', location.pathname + '#video-' + video.number);
                show(video);
                window.scrollTo(0, 0);
            };
            const li = document.createElement('li');
            li.append(button);
            list.append(li);
        }
        for (const item of list.querySelectorAll('button')) item.setAttribute('aria-current', String(+item.dataset.n === current));
    }

    function fromHash() {
        const video = videos.find(v => location.hash === '#video-' + v.number);
        show(video || videos[0], video ? Number(new URLSearchParams(location.search).get('start')) : 0);
    }
    draw();
    fromHash();
    addEventListener('hashchange', fromHash);
})();
