/* Slopless UI behaviors: tiny dependency-free shim for data-attribute patterns (dropdown, tooltip, popover,
   collapse, dismiss, drawer, modal, tabs, accordion). Original code, MIT. Include only if a component says so. */
(function () {
  'use strict';
  var d = document;
  function $(s, r) { return (r || d).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }
  function tgt(v) { if (!v) return null; return d.getElementById(v.replace(/^#/, '')); }
  function on(a, e, f) { a.addEventListener(e, f); }
  function place(el, trig, pl, gap) {
    pl = pl || 'bottom'; gap = gap == null ? 8 : gap;
    el.style.position = 'fixed'; el.style.inset = 'auto'; el.style.margin = '0'; el.style.transform = 'none';
    var t = trig.getBoundingClientRect(), w = el.offsetWidth, h = el.offsetHeight, x, y, p = pl.split('-')[0], al = pl.split('-')[1];
    if (p === 'top') y = t.top - h - gap; else if (p === 'bottom') y = t.bottom + gap; else y = t.top + (t.height - h) / 2;
    if (p === 'left') x = t.left - w - gap; else if (p === 'right') x = t.right + gap;
    else x = al === 'start' ? t.left : al === 'end' ? t.right - w : t.left + (t.width - w) / 2;
    x = Math.max(4, Math.min(x, innerWidth - w - 4)); if (y + h > innerHeight - 4 && p === 'bottom') y = t.top - h - gap;
    el.style.left = x + 'px'; el.style.top = Math.max(4, y) + 'px';
  }
  function show(el) { el.classList.remove('hidden'); el.style.visibility = 'visible'; el.style.opacity = '1'; el.removeAttribute('aria-hidden'); }
  function hide(el) { el.style.visibility = 'hidden'; el.style.opacity = '0'; el.classList.add('hidden'); el.setAttribute('aria-hidden', 'true'); }
  function isHidden(el) { return el.classList.contains('hidden') || el.style.visibility === 'hidden'; }
  // dropdown
  $$('[data-dropdown-toggle]').forEach(function (b) {
    var m = tgt(b.getAttribute('data-dropdown-toggle')); if (!m) return;
    b.setAttribute('aria-haspopup', 'true'); b.setAttribute('aria-expanded', 'false');
    var hov = b.getAttribute('data-dropdown-trigger') === 'hover';
    function open() { show(m); place(m, b, b.getAttribute('data-dropdown-placement'), +b.getAttribute('data-dropdown-offset') || 8); b.setAttribute('aria-expanded', 'true'); }
    function close() { hide(m); b.setAttribute('aria-expanded', 'false'); }
    on(b, 'click', function (e) { e.stopPropagation(); isHidden(m) ? open() : close(); });
    if (hov) { on(b, 'mouseenter', open); on(b.parentNode, 'mouseleave', close); }
    on(d, 'click', function (e) { if (!m.contains(e.target) && e.target !== b && !b.contains(e.target) && !isHidden(m)) close(); });
    on(d, 'keydown', function (e) { if (e.key === 'Escape' && !isHidden(m)) { close(); b.focus(); } });
  });
  // tooltip + popover
  ['tooltip', 'popover'].forEach(function (k) {
    $$('[data-' + k + '-target]').forEach(function (b) {
      var m = tgt(b.getAttribute('data-' + k + '-target')); if (!m) return;
      var pl = b.getAttribute('data-' + k + '-placement') || 'top', click = b.getAttribute('data-' + k + '-trigger') === 'click';
      m.setAttribute('role', k); b.setAttribute('aria-describedby', m.id);
      function open() { show(m); place(m, b, pl, +b.getAttribute('data-' + k + '-offset') || 8); }
      function close() { hide(m); }
      hide(m);
      if (click) { on(b, 'click', function (e) { e.stopPropagation(); isHidden(m) ? open() : close(); }); on(d, 'click', function (e) { if (!m.contains(e.target)) close(); }); }
      else { on(b, 'mouseenter', open); on(b, 'mouseleave', close); on(b, 'focus', open); on(b, 'blur', close); if (k === 'popover') { on(m, 'mouseenter', open); on(m, 'mouseleave', close); } }
      on(d, 'keydown', function (e) { if (e.key === 'Escape') close(); });
    });
  });
  // dismiss
  $$('[data-dismiss-target]').forEach(function (b) { on(b, 'click', function () { var t = $(b.getAttribute('data-dismiss-target')); if (t) t.style.display = 'none'; }); });
  // collapse
  $$('[data-collapse-toggle]').forEach(function (b) {
    var m = tgt(b.getAttribute('data-collapse-toggle')); if (!m) return;
    b.setAttribute('aria-expanded', String(!m.classList.contains('hidden')));
    on(b, 'click', function () { m.classList.toggle('hidden'); b.setAttribute('aria-expanded', String(!m.classList.contains('hidden'))); });
  });
  // drawer
  var TR = ['-translate-x-full', 'translate-x-full', '-translate-y-full', 'translate-y-full', 'translate-x-full'];
  $$('[data-drawer-target],[data-drawer-show],[data-drawer-toggle],[data-drawer-hide]').forEach(function (b) {
    var id = b.getAttribute('data-drawer-target') || b.getAttribute('data-drawer-show') || b.getAttribute('data-drawer-toggle') || b.getAttribute('data-drawer-hide');
    var m = tgt(id); if (!m) return;
    if (!m._tr) { m._tr = TR.filter(function (c) { return m.classList.contains(c); }); }
    function open() { m._tr.forEach(function (c) { m.classList.remove(c); }); m.style.transform = 'none'; m.removeAttribute('aria-hidden'); m.setAttribute('role', 'dialog'); m.setAttribute('aria-modal', 'true'); m._open = true; }
    function close() { m.style.transform = ''; m._tr.forEach(function (c) { m.classList.add(c); }); m.setAttribute('aria-hidden', 'true'); m._open = false; }
    on(b, 'click', function () {
      if (b.hasAttribute('data-drawer-hide')) close(); else if (b.hasAttribute('data-drawer-toggle')) (m._open ? close() : open()); else open();
    });
    on(d, 'keydown', function (e) { if (e.key === 'Escape' && m._open) close(); });
  });
  // modal
  $$('[data-modal-target],[data-modal-toggle],[data-modal-show],[data-modal-hide]').forEach(function (b) {
    var id = b.getAttribute('data-modal-target') || b.getAttribute('data-modal-toggle') || b.getAttribute('data-modal-show') || b.getAttribute('data-modal-hide');
    var m = tgt(id); if (!m) return;
    function open() {
      m.classList.remove('hidden'); m.classList.add('flex'); m.setAttribute('role', 'dialog'); m.setAttribute('aria-modal', 'true'); m.removeAttribute('aria-hidden');
      if (!m._bd) { var x = d.createElement('div'); x.style.cssText = 'position:fixed;inset:0;z-index:40;background:rgba(0,0,0,.5)'; d.body.appendChild(x); m._bd = x; on(x, 'click', close); }
      m._bd.style.display = 'block'; m._last = d.activeElement; var f = $('button,[href],input,select,textarea', m); if (f) f.focus();
    }
    function close() { m.classList.add('hidden'); m.classList.remove('flex'); m.setAttribute('aria-hidden', 'true'); if (m._bd) m._bd.style.display = 'none'; if (m._last) m._last.focus(); }
    on(b, 'click', function () { if (b.hasAttribute('data-modal-hide')) close(); else if (b.hasAttribute('data-modal-toggle') && !m.classList.contains('hidden')) close(); else open(); });
    on(d, 'keydown', function (e) { if (e.key === 'Escape' && !m.classList.contains('hidden')) close(); });
  });
  // tabs
  $$('[data-tabs-toggle]').forEach(function (c) {
    var bs = $$('[data-tabs-target]', c), ac = (c.getAttribute('data-tabs-active-classes') || '').split(/\s+/).filter(Boolean), ic = (c.getAttribute('data-tabs-inactive-classes') || '').split(/\s+/).filter(Boolean);
    c.setAttribute('role', 'tablist');
    function sel(b) {
      bs.forEach(function (x) { var p = $(x.getAttribute('data-tabs-target')), on_ = x === b; if (p) p.classList.toggle('hidden', !on_); x.setAttribute('role', 'tab'); x.setAttribute('aria-selected', String(on_)); ac.forEach(function (k) { x.classList.toggle(k, on_); }); ic.forEach(function (k) { x.classList.toggle(k, !on_); }); });
    }
    bs.forEach(function (b) { on(b, 'click', function () { sel(b); }); });
    sel(bs.filter(function (b) { return b.getAttribute('aria-selected') === 'true'; })[0] || bs[0]);
  });
  // accordion
  $$('[data-accordion]').forEach(function (a) {
    var bs = $$('[data-accordion-target]', a), single = a.getAttribute('data-accordion') !== 'open';
    bs.forEach(function (b) {
      var p = $(b.getAttribute('data-accordion-target')); if (!p) return;
      function set(x, o) { var q = $(x.getAttribute('data-accordion-target')); q.classList.toggle('hidden', !o); x.setAttribute('aria-expanded', String(o)); var i = $('[data-accordion-icon]', x); if (i) i.style.transform = o ? 'rotate(180deg)' : ''; }
      b._set = set; set(b, b.getAttribute('aria-expanded') === 'true');
      on(b, 'click', function () { var o = p.classList.contains('hidden'); if (single && o) bs.forEach(function (x) { x._set && x._set(x, false); }); set(b, o); });
    });
  });
})();
