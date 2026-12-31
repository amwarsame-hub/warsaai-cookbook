// Small extras: search, saved recipes, print. Every page reads fine without this file.
{
  const root = document.documentElement.dataset.root || '';
  const KEY = 'cookbook-saved';
  const load = () => { try { return new Set(JSON.parse(localStorage.getItem(KEY) || '[]')); } catch { return new Set(); } };
  const store = s => { try { localStorage.setItem(KEY, JSON.stringify([...s])); return true; } catch { return false; } };
  const $ = id => document.getElementById(id);

  const row = r => {
    const li = document.createElement('li'), a = document.createElement('a'), img = document.createElement('img');
    const text = document.createElement('span'), small = document.createElement('small'), no = document.createElement('span');
    a.href = `${root}recipes/${r.s}.html`;
    img.src = `${root}food/${r.p}.webp`; img.alt = ''; img.loading = 'lazy'; img.width = 96; img.height = 64;
    small.textContent = r.c; text.append(r.t, small);
    no.className = 'no'; no.textContent = r.n;
    a.append(img, text, no); li.append(a);
    return li;
  };
  const data = () => fetch(`${root}data/search.json`).then(r => { if (!r.ok) throw new Error(r.status); return r.json(); });

  // Search words go after a #, which browsers never send to the server
  const box = $('q');
  if (box) box.form.onsubmit = e => { e.preventDefault(); location.href = `${root}a-z.html#q=${encodeURIComponent(box.value.trim())}`; };

  // Recipe page
  const save = $('save');
  if (save) {
    const id = save.dataset.id;
    const paint = () => { const on = load().has(id); save.textContent = on ? 'Saved' : 'Save recipe'; save.setAttribute('aria-pressed', on); };
    save.hidden = false; paint();
    save.onclick = () => {
      const s = load(); s.has(id) ? s.delete(id) : s.add(id);
      if (store(s)) paint(); else save.textContent = 'This browser blocks saving';
    };
    $('print').hidden = false;
    $('print').onclick = () => window.print();
  }

  // Index page
  const find = $('find');
  if (find) {
    const list = $('results'), say = $('say'), book = $('book');
    let all;
    const run = async () => {
      const raw = find.value.trim();
      if (raw || location.hash.startsWith('#q=')) history.replaceState(null, '', raw ? `#q=${encodeURIComponent(raw)}` : location.pathname);
      if (!raw) { book.hidden = false; list.hidden = true; say.textContent = ''; return; }
      try { all ||= await data(); } catch { say.textContent = 'Search didn’t load. Please refresh the page.'; return; }
      if (find.value.trim() !== raw) return;
      const plain = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
      const words = plain(raw).split(/\s+/);
      const hits = all.filter(r => words.every(w => plain(r.x).includes(w)));
      const inTitle = r => words.every(w => plain(r.t).includes(w)) ? 0 : 1;
      hits.sort((a, b) => inTitle(a) - inTitle(b) || a.n - b.n);
      book.hidden = true; list.hidden = false;
      say.textContent = hits.length ? `${hits.length} ${hits.length === 1 ? 'recipe' : 'recipes'} found` : 'Nothing found. Try one ingredient, such as lentils.';
      list.replaceChildren(...hits.map(row));
    };
    const typed = () => { try { return location.hash.startsWith('#q=') ? decodeURIComponent(location.hash.slice(3)) : ''; } catch { return ''; } };
    find.value = typed();
    find.oninput = run;
    find.form.onsubmit = e => e.preventDefault();
    if (find.value) run();
  }

  // Saved page
  const mine = $('saved');
  if (mine) {
    const s = load();
    if (s.size) data().then(all => {
      const rows = all.filter(r => s.has(r.i));
      mine.replaceChildren(...rows.map(row));
      $('empty').textContent = `${rows.length} saved in this browser.`;
    }).catch(() => { $('empty').textContent = 'Your saved recipes didn’t load. Please refresh the page.'; });
  }
}
