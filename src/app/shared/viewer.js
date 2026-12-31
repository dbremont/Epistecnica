/* Universal content viewer — one script, one shell.
 *
 * The single corpus viewer at /note.html renders every markdown file
 * under notes/, documents/ and courses/:
 *
 *     <script src="../shared/viewer.js" data-kind="corpus"></script>
 *
 * The shell owns the DOM skeleton (shared ids: ambientCanvas, themeToggle,
 * note-header / crumbs / note-title / note-meta chips, loading / error /
 * note-card / note-body, sidebar / toc, qa-* and hist-* modals). This
 * script owns behavior; the path prefix selects the corpus and the
 * per-corpus changelog. */
(function () {
    'use strict';

    var scriptEl = document.currentScript;
    var kindName = (scriptEl && scriptEl.getAttribute('data-kind')) || '';

    var SEG_RE = /^[a-z0-9]+(-[a-z0-9]+)*$/;
    var REPO = 'https://github.com/dbremont/Epistecnica';

    /* Section deep links: the browser's own scroll restoration races ours on
       reload, so take it over — but only when a section is addressed, leaving
       ordinary note navigation (and Back) with the default behavior. */
    var deepLinkRequested = /^#sec-/.test(window.location.hash) ||
        /[?&]toc-item=/.test(window.location.search);
    if (deepLinkRequested) {
        try { history.scrollRestoration = 'manual'; } catch (e) { /* older browser */ }
    }

    /* ---------- ambient constellation ---------- */

    var canvas = document.getElementById('ambientCanvas');
    var ctx = canvas.getContext('2d');
    var pts = [];
    var LINK_DIST = 130;

    function resize() {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
        var count = Math.max(20, Math.floor((canvas.width * canvas.height) / 40000));
        pts = [];
        for (var i = 0; i < count; i++) {
            pts.push({
                x: Math.random() * canvas.width,
                y: Math.random() * canvas.height,
                vx: (Math.random() - 0.5) * 0.22,
                vy: (Math.random() - 0.5) * 0.22,
                r: Math.random() * 1.4 + 0.4
            });
        }
    }

    function tick() {
        var light = document.documentElement.dataset.theme === 'light';
        var dotRGB = light ? '26, 29, 36' : '226, 228, 235';
        var linkRGB = light ? '154, 123, 63' : '197, 164, 103';
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        for (var i = 0; i < pts.length; i++) {
            var p = pts[i];
            p.x += p.vx; p.y += p.vy;
            if (p.x < 0 || p.x > canvas.width) p.vx *= -1;
            if (p.y < 0 || p.y > canvas.height) p.vy *= -1;
            ctx.beginPath();
            ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
            ctx.fillStyle = 'rgba(' + dotRGB + ', 0.5)';
            ctx.fill();
            for (var j = i + 1; j < pts.length; j++) {
                var m = pts[j];
                var dx = p.x - m.x, dy = p.y - m.y;
                var dist = Math.sqrt(dx * dx + dy * dy);
                if (dist < LINK_DIST) {
                    ctx.beginPath();
                    ctx.moveTo(p.x, p.y);
                    ctx.lineTo(m.x, m.y);
                    ctx.strokeStyle = 'rgba(' + linkRGB + ', ' + (0.10 * (1 - dist / LINK_DIST)) + ')';
                    ctx.lineWidth = 1;
                    ctx.stroke();
                }
            }
        }
        requestAnimationFrame(tick);
    }

    window.addEventListener('resize', resize);
    resize();
    requestAnimationFrame(tick);

    /* ---------- theme toggle (shared with the hub) ---------- */

    var themeToggle = document.getElementById('themeToggle');
    var themeLabel = document.getElementById('themeLabel');
    var themeFading = false;

    function applyThemeLabel() {
        themeLabel.textContent = document.documentElement.dataset.theme === 'light' ? 'DARK' : 'LIGHT';
    }

    themeToggle.addEventListener('click', function () {
        if (themeFading) return;
        themeFading = true;
        var root = document.documentElement;
        var reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
        var swap = function () {
            root.dataset.theme = root.dataset.theme === 'light' ? 'dark' : 'light';
            try { localStorage.setItem('epistecnica-theme', root.dataset.theme); } catch (e) { /* private mode */ }
            applyThemeLabel();
            root.classList.remove('theme-fading');
            themeFading = false;
        };
        if (reduced) {
            swap();
            return;
        }
        root.classList.add('theme-fading');
        setTimeout(swap, 190);
    });

    applyThemeLabel();

    /* ---------- shared loading helpers ---------- */

    function fail(msg) {
        document.getElementById('loading').hidden = true;
        document.getElementById('errorMsg').textContent = msg;
        document.getElementById('error').hidden = false;
    }

    function validMdPath(p) {
        if (!p || p.length > 200) return false;
        var parts = p.split('/');
        for (var i = 0; i < parts.length; i++) {
            var part = parts[i];
            if (i === parts.length - 1) {
                if (!/\.md$/.test(part) || !SEG_RE.test(part.slice(0, -3))) return false;
            } else if (!SEG_RE.test(part)) {
                return false;
            }
        }
        return true;
    }

    function validCourse(c) {
        return !!c && c.length <= 200 && SEG_RE.test(c);
    }

    function esc(s) {
        var d = document.createElement('div');
        d.textContent = s == null ? '' : String(s);
        return d.innerHTML;
    }

    function encPath(p) {
        return p.split('/').map(encodeURIComponent).join('/');
    }

    /* Split optional `---` front matter off; read `tags: [...]`, `qa:` and the
       hidden formulation block — either `decomposition: BEGIN ... END` or the
       older `formulation: |` block scalar — shown behind the reader's
       formulation button. */
    function stripFrontMatter(md) {
        var tags = [];
        var qa = [];
        var formulation = null;
        var body = md;
        var fm = md.match(/^---\n([\s\S]*?)\n---\n/);
        if (fm) {
            var lines = fm[1].split('\n');
            var inQa = false;
            var inFormulation = false;
            var inDecomp = false;
            var fmLines = [];
            var decompLines = [];
            for (var i = 0; i < lines.length; i++) {
                var rawLine = lines[i];
                if (inDecomp) {
                    if (rawLine.trim() === 'END') {
                        var indents = decompLines.filter(function (l) { return l.trim() !== ''; })
                            .map(function (l) { return l.match(/^\s*/)[0].length; });
                        var cut = indents.length ? Math.min.apply(null, indents) : 0;
                        formulation = decompLines.map(function (l) {
                            return l.slice(Math.min(cut, l.match(/^\s*/)[0].length));
                        }).join('\n').replace(/\s+$/, '');
                        inDecomp = false;
                        continue;
                    }
                    decompLines.push(rawLine);
                    continue;
                }
                if (inFormulation) {
                    if (rawLine.trim() === '') { fmLines.push(''); continue; }
                    if (/^  /.test(rawLine)) { fmLines.push(rawLine.slice(2)); continue; }
                    formulation = fmLines.join('\n').replace(/\s+$/, '');
                    inFormulation = false;
                }
                var line = rawLine.trim();
                if (inQa) {
                    var qm = line.match(/^-\s+(.+)$/);
                    if (qm) {
                        var q = qm[1].trim().replace(/^['"]|['"]$/g, '');
                        if (q) qa.push(q);
                        continue;
                    }
                    if (!line) continue;
                    inQa = false;
                }
                if (/^decomposition:\s*BEGIN\s*$/.test(line)) {
                    inDecomp = true;
                    decompLines = [];
                    continue;
                }
                if (/^formulation:\s*\|\s*$/.test(line)) {
                    inFormulation = true;
                    fmLines = [];
                    continue;
                }
                if (/^qa:\s*$/.test(line)) { inQa = true; continue; }
                var tm = line.match(/^tags:\s*\[(.*)\]\s*$/);
                if (tm) {
                    tm[1].split(',').forEach(function (raw) {
                        var t = raw.trim().replace(/^['"]|['"]$/g, '').toLowerCase();
                        if (t && tags.indexOf(t) < 0) tags.push(t);
                    });
                }
            }
            if (inFormulation) formulation = fmLines.join('\n').replace(/\s+$/, '');
            body = md.slice(fm[0].length);
        }
        return { body: body, tags: tags, qa: qa, formulation: formulation };
    }

    /* Notes typeset corpus `$…$` math: stash TeX regions before marked so
       Markdown never mangles them, then restore HTML-escaped for MathJax. */
    function renderMd(md) {
        var slots = [];
        function stash(tex) {
            slots.push(tex);
            return 'epimath' + (slots.length - 1) + 'epi';
        }
        var s = md.replace(/\$\$([\s\S]*?)\$\$/g, function (m, t) { return stash('$$' + t + '$$'); });
        s = s.replace(/\\\[([\s\S]*?)\\\]/g, function (m, t) { return stash('\\[' + t + '\\]'); });
        s = s.replace(/\\\(([\s\S]*?)\\\)/g, function (m, t) { return stash('\\(' + t + '\\)'); });
        s = s.replace(/\$([^$\n]+?)\$/g, function (m, t) { return stash('$' + t + '$'); });
        var html = marked.parse(s);
        for (var i = 0; i < slots.length; i++) {
            html = html.split('epimath' + i + 'epi').join(esc(slots[i]));
        }
        return html;
    }

    function renderTags(tags) {
        var meta = document.querySelector('.note-meta');
        tags.forEach(function (t) {
            var a = document.createElement('a');
            a.className = 'chip';
            a.href = 'explorer.html?q=' + encodeURIComponent('@' + t);
            a.textContent = '#' + t;
            meta.appendChild(a);
        });
    }

    /* ---------- metadata modal: QA list and front-matter formulation ---------- */

    function openModal(eyebrow, title, html) {
        var body = document.getElementById('qa-body');
        if (window.MathJax && MathJax.typesetClear) MathJax.typesetClear([body]);
        document.getElementById('qa-eyebrow').textContent = eyebrow || 'Questions';
        document.getElementById('qa-title').textContent = title;
        body.innerHTML = html;
        if (window.renderTeX) renderTeX(body);
        document.getElementById('qa-overlay').classList.add('open');
        document.getElementById('qa-modal').classList.add('open');
    }

    function closeModal() {
        document.getElementById('qa-overlay').classList.remove('open');
        document.getElementById('qa-modal').classList.remove('open');
    }

    function wireQa(title, qa) {
        if (!qa.length) return;
        var btn = document.getElementById('meta-qa');
        btn.hidden = false;
        btn.textContent = 'QA · ' + qa.length;
        btn.onclick = function () {
            openModal('QA', title, '<ul class="qa-list">' + qa.map(function (q) {
                return '<li>' + esc(q) + '</li>';
            }).join('') + '</ul>');
        };
    }

    function wireFormulation(title, formulation) {
        if (!formulation) return;
        var btn = document.getElementById('meta-formulation');
        if (!btn) return;
        btn.hidden = false;
        btn.textContent = 'formulation';
        btn.onclick = function () {
            openModal('Formulation', title, '<div class="markdown-body formulation-body">' + renderMd(formulation) + '</div>');
        };
    }

    document.getElementById('qa-overlay').addEventListener('click', closeModal);
    document.getElementById('qa-close').addEventListener('click', closeModal);
    document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') closeModal();
    });

    /* ---------- per-file changelog history ---------- */

    var histCache = {};

    function corpusOf(p) { return p.split('/')[0]; }

    function changelogUrl(p) {
        return 'data/changelog.' + corpusOf(p) + '.json';
    }

    function historyKey(p) {
        return p.replace(/^(notes|documents|courses)\//, '');
    }

    function getChangelog(p) {
        var url = changelogUrl(p);
        if (!histCache[url]) {
            histCache[url] = fetch(url, { headers: { 'Accept': 'application/json' } })
                .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
                .then(function (d) { return Array.isArray(d) ? d : []; })
                .catch(function () { return []; });
        }
        return histCache[url];
    }

    function historyLinks(kind, name, l) {
        if (!l.commit) return '';
        var path = kind.corpusDir + encPath(name);
        var links =
            '<a href="' + REPO + '/commit/' + encodeURIComponent(l.commit) +
            '" target="_blank" rel="noopener">commit</a>';
        if (l.before) {
            links += '<span class="sep">|</span>' +
                '<a href="' + REPO + '/blob/' + encodeURIComponent(l.before) + '/' + path +
                '" target="_blank" rel="noopener">before</a>';
        }
        links += '<span class="sep">|</span>' +
            '<a href="' + REPO + '/blob/' + encodeURIComponent(l.commit) + '/' + path +
            '" target="_blank" rel="noopener">after</a>';
        return '<div class="hist-links">' + links + '</div>';
    }

    function openHistory(kind, name, logs) {
        var body = document.getElementById('hist-body');
        document.getElementById('hist-title').textContent = name;
        body.innerHTML = logs.slice().reverse().map(function (l) {
            return '<div class="hist-row"><div class="hist-meta">' + esc(l.date || '') +
                (l.kind ? '<span class="k">' + esc(l.kind) + '</span>' : '') + '</div>' +
                '<div class="hist-text">' + esc(l.summary || '') + '</div>' +
                historyLinks(kind, name, l) + '</div>';
        }).join('');
        document.getElementById('hist-overlay').classList.add('open');
        document.getElementById('hist-modal').classList.add('open');
    }

    function closeHistory() {
        document.getElementById('hist-overlay').classList.remove('open');
        document.getElementById('hist-modal').classList.remove('open');
    }

    function wireHistory(kind, name, list) {
        var entry = null;
        for (var i = 0; i < list.length; i++) {
            if (list[i] && list[i].file_path === name) { entry = list[i]; break; }
        }
        var logs = (entry && Array.isArray(entry.logs)) ? entry.logs : [];
        if (!logs.length) return;
        var btn = document.getElementById('meta-history');
        btn.hidden = false;
        btn.textContent = 'history';
        btn.onclick = function () { openHistory(kind, name, logs); };
    }

    document.getElementById('hist-overlay').addEventListener('click', closeHistory);
    document.getElementById('hist-close').addEventListener('click', closeHistory);
    document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') closeHistory();
    });

    /* ---------- crumbs ---------- */

    function crumbsCorpus(path) {
        var parts = path.split('/');
        var html = '<a href="explorer.html">corpus</a>';
        var prefix = [];
        for (var i = 0; i < parts.length; i++) {
            html += '<span class="sep">/</span>';
            if (i === parts.length - 1) {
                html += '<span class="here">' + esc(parts[i].replace(/\.md$/, '')) + '</span>';
            } else {
                prefix.push(parts[i]);
                html += '<a href="explorer.html?dir=' + prefix.map(encodeURIComponent).join('/') + '">' + esc(parts[i]) + '</a>';
            }
        }
        document.getElementById('crumbs').innerHTML = html;
    }

    /* ---------- kind table ---------- */

    function fileTitleFallback(name) {
        return name.split('/').pop().replace(/\.md$/, '').replace(/-/g, ' ');
    }

    var KINDS = {
        corpus: {
            param: 'p',
            noun: 'file',
            usage: 'view.html?p=&lt;notes|documents|courses&gt;/&lt;path&gt;',
            titleSuffix: ' — Corpus',
            corpusDir: 'src/corpus/',
            tex: true,
            valid: function (p) {
                return validMdPath(p) && /^(notes|documents|courses)\//.test(p);
            },
            fetchUrl: function (name) { return 'corpus/' + encPath(name); },
            titleFallback: fileTitleFallback,
            crumbs: crumbsCorpus,
            historyPath: historyKey,
            withLectures: function (p) { return /^courses\/.+\/readme\.md$/.test(p); },
            courseDir: function (p) { return p.split('/')[1]; },
            courseIndex: 'data/courses-index.json'
        }
    };

    function renderLectures(course, lectures) {
        if (!lectures.length) return;
        var body = document.getElementById('note-body');
        var h2 = document.createElement('h2');
        h2.textContent = 'Lectures';
        body.appendChild(h2);
        var ul = document.createElement('ul');
        lectures.forEach(function (l) {
            var li = document.createElement('li');
            var a = document.createElement('a');
            a.href = 'view.html?p=courses/' + encPath(l.path);
            a.textContent = l.title;
            li.appendChild(a);
            if (l.tags && l.tags.length) {
                li.appendChild(document.createTextNode('  ' + l.tags.map(function (t) { return '#' + t; }).join(' ')));
            }
            ul.appendChild(li);
        });
        body.appendChild(ul);
    }

    /* ---------- section scrolling (sticky-nav aware, reflow safe) ---------- */

    function navHeight() {
        var nav = document.querySelector('.nav');
        return nav ? Math.round(nav.getBoundingClientRect().height) : 0;
    }

    function sectionMargin() { return navHeight() + 12; }

    /* Jump without animating: the shells set `html { scroll-behavior: smooth }`,
       which would fly through the whole document on a deep link. */
    function instantScrollTo(y) {
        var root = document.documentElement;
        var prev = root.style.scrollBehavior;
        root.style.scrollBehavior = 'auto';
        window.scrollTo(0, Math.max(0, Math.round(y)));
        window.requestAnimationFrame(function () { root.style.scrollBehavior = prev; });
    }

    /* Land a heading just below the sticky nav; smooth only for user clicks. */
    function scrollToSection(h, smooth) {
        var margin = sectionMargin();
        h.style.scrollMarginTop = margin + 'px';
        if (smooth) { h.scrollIntoView({ behavior: 'smooth', block: 'start' }); return; }
        instantScrollTo(h.getBoundingClientRect().top + window.scrollY - margin);
    }

    /* Wait for everything that can reflow the page (MathJax typesetting,
       webfonts, late images, an explicit promise), then one frame. */
    function layoutSettled(extra) {
        var waits = [];
        if (window.MathJax && MathJax.startup && MathJax.startup.promise) waits.push(MathJax.startup.promise);
        if (document.fonts && document.fonts.ready) waits.push(document.fonts.ready);
        var imgs = document.querySelectorAll('#note-body img');
        for (var i = 0; i < imgs.length; i++) (function (img) {
            if (img.complete) return;
            waits.push(new Promise(function (resolve) {
                img.addEventListener('load', resolve, { once: true });
                img.addEventListener('error', resolve, { once: true });
            }));
        })(imgs[i]);
        if (extra) extra.forEach(function (p) { if (p && p.then) waits.push(p); });
        var settled = Promise.all(waits).catch(function () { /* keep going */ });
        /* Never hold the reader at the top: jump anyway after 1.5s, and let
           the correction pass below absorb a still-running typeset. */
        var cap = new Promise(function (resolve) { window.setTimeout(resolve, 1500); });
        return Promise.race([settled, cap]).then(function () {
            return new Promise(function (resolve) {
                window.requestAnimationFrame(function () { window.requestAnimationFrame(resolve); });
            });
        });
    }

    /* Land on a heading, then correct if late reflow moved it. */
    function jumpToSection(h) {
        scrollToSection(h, false);
        [400, 1400].forEach(function (delay) {
            window.setTimeout(function () {
                var off = h.getBoundingClientRect().top - sectionMargin();
                if (Math.abs(off) > 2) instantScrollTo(window.scrollY + off);
            }, delay);
        });
    }

    /* Heading text → URL-safe section slug; collisions get -2, -3, … */
    function slugify(text, used) {
        var s = String(text == null ? '' : text).toLowerCase();
        if (s.normalize) s = s.normalize('NFD').replace(/[\u0300-\u036f]/g, '');
        s = s.replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '') || 'section';
        var slug = s;
        for (var n = 2; used[slug]; n++) slug = s + '-' + n;
        used[slug] = true;
        return slug;
    }

    /* Keep `toc-item=<slug>` in the URL so a section can be linked and copied.
       Only that pair is rewritten: every other query pair stays byte for byte
       as it was typed (`n=technica/computation/representation.md` must not
       come back as `n=technica%2F...`). */
    function setSectionParam(slug) {
        try {
            var href = window.location.href.split('#')[0];
            var cut = href.indexOf('?');
            var base = cut === -1 ? href : href.slice(0, cut);
            var query = cut === -1 ? '' : href.slice(cut + 1);
            var parts = query ? query.split('&').filter(Boolean) : [];
            var pair = 'toc-item=' + encodeURIComponent(slug);
            var hit = false;
            for (var i = 0; i < parts.length; i++) {
                if (parts[i] === 'toc-item' || parts[i].indexOf('toc-item=') === 0) {
                    parts[i] = pair;
                    hit = true;
                }
            }
            if (!hit) parts.push(pair);
            window.history.replaceState(null, '', base + '?' + parts.join('&'));
        } catch (e) { /* no history API — the link still scrolls */ }
    }

    /* Builds the sidebar TOC. Returns a function that applies the deep link
       (after layout has settled), or null when the URL names no section. */
    function buildToc() {
        var headings = document.querySelectorAll('#note-body h2, #note-body h3');
        var toc = document.getElementById('toc');
        toc.innerHTML = '';
        if (!headings.length) { document.getElementById('sidebar').hidden = true; return null; }
        document.getElementById('sidebar').hidden = false;
        var used = Object.create(null);
        var bySlug = Object.create(null);

        headings.forEach(function (h, i) {
            var slug = slugify(h.textContent, used);
            bySlug[slug] = { heading: h, index: i };
            h.id = 'sec-' + slug;
            var a = document.createElement('a');
            a.href = '#' + h.id;
            a.className = 'toc-item' + (h.tagName === 'H3' ? ' sub' : '');
            a.textContent = h.textContent;
            a.setAttribute('data-slug', slug);
            a.addEventListener('click', function (e) {
                e.preventDefault();
                markActive(i);
                scrollToSection(h, true);
                setSectionParam(slug);
            });
            toc.appendChild(a);
        });

        var items = toc.querySelectorAll('.toc-item');
        function markActive(idx) {
            items.forEach(function (it) { it.classList.remove('active'); });
            if (items[idx]) items[idx].classList.add('active');
        }

        var observer = new IntersectionObserver(function (entries) {
            entries.forEach(function (entry) {
                if (!entry.isIntersecting) return;
                markActive(Array.prototype.indexOf.call(headings, entry.target));
            });
        }, { rootMargin: '-10% 0px -60% 0px' });
        headings.forEach(function (h) { observer.observe(h); });

        /* Deep link: ?toc-item=<slug>, or a plain #sec-<slug> hash. */
        var q = new URLSearchParams(window.location.search);
        var want = q.get('toc-item') || '';
        var hash = window.location.hash.replace(/^#/, '');
        if (!want && hash.indexOf('sec-') === 0) want = hash.slice(4);
        var hit = want && bySlug[want];
        if (!hit) return null;
        markActive(hit.index);
        setSectionParam(want);
        return function (extra) {
            layoutSettled(extra).then(function () {
                markActive(hit.index);
                jumpToSection(hit.heading);
            });
        };
    }

    /* ---------- load flow ---------- */

    var kind = KINDS[kindName];

    if (!kind) {
        fail('Unknown viewer kind: "' + kindName + '".');
        return;
    }

    var params = new URLSearchParams(window.location.search);
    var name = params.get(kind.param) || '';

    if (!kind.valid(name)) {
        fail(name ? 'Invalid ' + kind.noun + ' path: "' + name + '".' : 'No ' + kind.noun + ' specified. Use ' + kind.usage + '.');
    } else {
        fetch(kind.fetchUrl(name))
            .then(function (r) {
                if (!r.ok) throw new Error('HTTP ' + r.status);
                return r.text();
            })
            .then(function (md) {
                var fm = stripFrontMatter(md);
                md = fm.body;
                var title = null;
                var lines = md.split('\n');
                for (var i = 0; i < lines.length; i++) {
                    var m = lines[i].match(/^#\s+(.+?)\s*#*\s*$/);
                    if (m) { title = m[1]; break; }
                }
                if (!title) title = kind.titleFallback(name);

                document.title = title + kind.titleSuffix;
                document.getElementById('note-title').textContent = title;
                kind.crumbs(name);

                var words = md.split(/\s+/).filter(Boolean).length;
                document.getElementById('meta-words').textContent = words + ' words';
                document.getElementById('meta-time').textContent = Math.max(1, Math.ceil(words / 200)) + ' min read';
                document.getElementById('meta-raw').setAttribute('href', kind.fetchUrl(name));
                renderTags(fm.tags);
                wireQa(title, fm.qa);
                wireFormulation(title, fm.formulation);
                getChangelog(name).then(function (list) { wireHistory(kind, kind.historyPath(name), list); });

                document.getElementById('note-body').innerHTML = kind.tex ? renderMd(md) : marked.parse(md);
                if (kind.withLectures && kind.withLectures(name)) {
                    return fetch(kind.courseIndex, { headers: { 'Accept': 'application/json' } })
                        .then(function (r) {
                            if (!r.ok) throw new Error('HTTP ' + r.status);
                            return r.json();
                        })
                        .then(function (idx) {
                            return (idx.entries || []).filter(function (e) {
                                return e.kind === 'lecture' && e.course === kind.courseDir(name);
                            });
                        })
                        .catch(function () { return []; });
                }
            })
            .then(function (lectures) {
                if (kind.withLectures && kind.withLectures(name) && Array.isArray(lectures)) renderLectures(name, lectures);
                document.getElementById('loading').hidden = true;
                document.getElementById('note-header').hidden = false;
                document.getElementById('note-card').hidden = false;
                var restoreSection = buildToc();
                var texPromise = (kind.tex && window.renderTeX) ? window.renderTeX() : null;
                if (restoreSection) restoreSection([texPromise]);
            })
            .catch(function (err) {
                fail(err.message === 'HTTP 404' ? 'The ' + kind.noun + ' "' + name + '" does not exist.' : 'Failed to load the ' + kind.noun + ' (' + err.message + ').');
            });
    }
})();
