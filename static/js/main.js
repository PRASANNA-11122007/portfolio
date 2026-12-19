// Loader
window.addEventListener('load', () => setTimeout(() => document.getElementById('loader').classList.add('hide'), 400));
document.getElementById('yr').textContent = new Date().getFullYear();

// Sticky nav + back-to-top
const nav = document.getElementById('nav'), toTop = document.getElementById('toTop');
window.addEventListener('scroll', () => {
  nav.classList.toggle('solid', scrollY > 30);
  toTop.classList.toggle('show', scrollY > 500);
}, { passive: true });
toTop.addEventListener('click', () => scrollTo({ top: 0, behavior: 'smooth' }));

// Mobile menu
const burger = document.getElementById('burger'), menu = document.getElementById('menu');
function setMenu(open) {
  menu.classList.toggle('open', open);
  burger.classList.toggle('open', open);
  burger.setAttribute('aria-expanded', open);
}
burger.addEventListener('click', () => setMenu(!menu.classList.contains('open')));
menu.querySelectorAll('a').forEach(a => a.addEventListener('click', () => setMenu(false)));

// Typing animation
(function () {
  const el = document.getElementById('typed');
  const words = JSON.parse(el.dataset.words);
  let w = 0, c = 0, del = false;
  (function tick() {
    const word = words[w];
    el.textContent = word.slice(0, c);
    if (!del && c === word.length) { del = true; return setTimeout(tick, 1400); }
    if (del && c === 0) { del = false; w = (w + 1) % words.length; }
    c += del ? -1 : 1;
    setTimeout(tick, del ? 45 : 90);
  })();
})();

// Scroll reveal + skill bars
const io = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (!e.isIntersecting) return;
    e.target.classList.add('in');
    const bar = e.target.querySelector('.bar i');
    if (bar) bar.style.width = bar.dataset.w + '%';
    io.unobserve(e.target);
  });
}, { threshold: 0.15 });
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

// Active nav link
const links = [...menu.querySelectorAll('a')];
const spy = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (e.isIntersecting) links.forEach(a => a.classList.toggle('active', a.getAttribute('href') === '#' + e.target.id));
  });
}, { rootMargin: '-45% 0px -50% 0px' });
document.querySelectorAll('main section[id]').forEach(s => spy.observe(s));

// Project filter
const chips = document.querySelectorAll('.chip'), projects = document.querySelectorAll('.project');
chips.forEach(chip => chip.addEventListener('click', () => {
  chips.forEach(c => c.classList.remove('active'));
  chip.classList.add('active');
  const f = chip.dataset.filter;
  projects.forEach(p => p.classList.toggle('hidden', f !== 'all' && !p.dataset.tech.split(',').includes(f)));
}));

// Contact form
const form = document.getElementById('contactForm'), msg = document.getElementById('formMsg'), btn = document.getElementById('sendBtn');
const emailOk = v => /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v);
function showErrors(errors) {
  form.querySelectorAll('label').forEach(l => {
    const input = l.querySelector('input,textarea'), e = errors[input.name];
    input.classList.toggle('invalid', !!e);
    l.querySelector('.err').textContent = e || '';
  });
}
form.addEventListener('submit', async ev => {
  ev.preventDefault();
  const d = Object.fromEntries(new FormData(form));
  const errors = {};
  if (d.name.trim().length < 2) errors.name = 'Enter your name.';
  if (!emailOk(d.email.trim())) errors.email = 'Enter a valid email address.';
  if (d.subject.trim().length < 3) errors.subject = 'Enter a subject.';
  if (d.message.trim().length < 10) errors.message = 'Message must be at least 10 characters.';
  showErrors(errors);
  if (Object.keys(errors).length) { msg.className = 'bad'; msg.textContent = 'Please fix the highlighted fields.'; return; }

  btn.disabled = true; btn.textContent = 'Sending...'; msg.className = ''; msg.textContent = '';
  try {
    const res = await fetch('/api/contact', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(d) });
    const out = await res.json();
    if (out.errors) showErrors(out.errors);
    msg.className = out.ok ? 'ok' : 'bad';
    msg.textContent = out.message;
    if (out.ok) form.reset();
  } catch {
    msg.className = 'bad'; msg.textContent = 'Network error. Check your connection and try again.';
  }
  btn.disabled = false; btn.textContent = 'Send message';
});
