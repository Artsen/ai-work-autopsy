(() => {
    'use strict';
    const root = document.documentElement;
    const main = document.querySelector('main');
    const bar = document.getElementById('reading-progress');
    const track = bar.querySelector('.reader-track');
    const meta = bar.querySelector('.reader-meta');
    const number = meta.querySelector('.reader-chapter');
    const place = meta.querySelector('.reader-place');
    const section = meta.querySelector('.reader-section');
    const meter = meta.querySelector('.reader-percent');
    const chapters = [];
    const span = (parent, name) => {
        const el = document.createElement('span');
        el.className = name;
        parent.appendChild(el);
        return el;
    };

    // The first heading opens the book. H1 starts a chapter or the references.
    for (const heading of main.querySelectorAll('article > h1, article > h2, article > h3')) {
        if (!chapters.length || heading.tagName === 'H1') {
            const i = chapters.length;
            const full = heading.textContent.trim();
            const n = full.match(/^(\d+)\. /);
            const code = !i ? 'OPEN' : n ? 'CH. ' + n[1].padStart(2, '0') : 'REF';
            const title = !i ? 'Opening' : full.replace(/^\d+\. /, '');
            const link = document.createElement('a');
            link.className = 'reader-part';
            link.href = '#' + heading.id;
            link.setAttribute('aria-label', n ? 'Chapter ' + full : title);
            link.title = n ? 'Chapter ' + full : title;
            track.appendChild(link);
            const rail = span(link, 'reader-rail');
            rail.setAttribute('aria-hidden','true');
            const fill = span(rail, 'reader-fill');
            chapters.push({heading, code, title, link, rail, fill, ticks:[]});
        } else {
            const ch = chapters[chapters.length - 1];
            const mark = span(ch.rail, 'reader-tick');
            ch.ticks.push({heading, mark, name:heading.textContent.trim()});
        }
    }
    if (!chapters.length) return;

    let extent, active, current, pending = false, dirty = true;
    let lastPercent = -1;
    const clamp = x => Math.max(0, Math.min(1, x));
    // Measure only when layout changes. Use the same reading line as native links.
    function measure() {
        extent = Math.max(1, root.scrollHeight - root.clientHeight);
        const line = parseFloat(getComputedStyle(root).scrollPaddingTop) || 0;
        const offset = window.scrollY - line;
        // Native fragment jumps can round a fractional pixel toward the page top.
        const at = el => Math.floor(el.getBoundingClientRect().top + offset);
        chapters.forEach((ch, i) => {
            ch.start = i ? at(ch.heading) : 0;
            for (const t of ch.ticks) t.y = at(t.heading);
        });
        chapters.forEach((ch, i) => {
            ch.length = Math.max(1, (i+1 < chapters.length ? chapters[i+1].start : extent) - ch.start);
            ch.link.style.flexGrow = ch.length;
            for (const t of ch.ticks) {
                t.mark.style.left = (100 * clamp((t.y - ch.start) / ch.length)) + '%';
            }
        });
        dirty = false;
    }
    function draw() {
        pending = false;
        if (dirty) measure();
        const y = Math.max(0, Math.min(extent, Math.round(window.scrollY)));
        const pct = y >= extent ? 100 : Math.min(99, Math.round(100 * y / extent));
        let here = chapters[0], sub = '';
        for (const ch of chapters) {
            const fraction = clamp((y - ch.start) / ch.length);
            if (fraction !== ch.previous) {
                ch.fill.style.transform = 'scaleX(' + fraction + ')';
                ch.previous = fraction;
            }
            if (y >= ch.start) { here = ch; sub = ''; }
            for (const t of ch.ticks) {
                const past = y >= t.y;
                if (t.past !== past) {
                    t.mark.classList.toggle('past', past);
                    t.past = past;
                }
                if (past && here === ch) sub = t.name;
            }
        }
        if (active !== here) {
            if (active) active.link.removeAttribute('aria-current');
            here.link.setAttribute('aria-current', 'location');
            number.textContent = here.code;
            place.textContent = here.title;
            active = here;
        }
        if (current !== sub) {
            meta.classList.toggle('with-section', !!sub);
            section.textContent = sub;
            current = sub;
        }
        if (lastPercent !== pct) {
            lastPercent = pct;
            meter.textContent = pct + '%';
            meter.setAttribute('aria-valuenow', pct);
        }
    }
    function request() {
        if (!pending) {
            pending = true;
            window.requestAnimationFrame(draw);
        }
    }
    function resize() { dirty = true; request(); }
    root.classList.add('tracking');
    bar.hidden = false;
    draw();
    window.addEventListener('scroll', request, {passive:true});
    for (const name of ['resize','load','pageshow']) window.addEventListener(name, resize);
    document.addEventListener('change', resize);
    document.addEventListener('toggle', resize, true);
    if (document.fonts) document.fonts.ready.then(resize);
    if ('ResizeObserver' in window) new ResizeObserver(resize).observe(main);
})();
