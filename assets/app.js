(() => {
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  $$('[data-year]').forEach(el => (el.textContent = new Date().getFullYear()));

  const burger = $('.burger'), menu = $('#menu');
  burger.addEventListener('click', () => burger.setAttribute('aria-expanded', menu.classList.toggle('open')));

  const fechar = () => { menu.classList.remove('open'); burger.setAttribute('aria-expanded', false); };
  addEventListener('keydown', e => { if (e.key === 'Escape') fechar(); });
  $$('a', menu).forEach(a => a.addEventListener('click', fechar));

  // corte do piso: no celular o desenho ocupa a largura toda e a legenda vai para baixo
  const estreito = matchMedia('(max-width: 800px)');
  $$('.slab').forEach(svg => {
    svg.insertAdjacentHTML('afterend', '<ul class="legend">' + [['#c8102e', 'Cura'], ['#bcb8ae', 'Concreto + armadura'], ['#8d887c', 'Base'], ['#fff', 'Subleito']]
      .map(([cor, nome]) => `<li><i style="background:${cor}"></i>${nome}</li>`).join('') + '</ul>');
    const ajustar = () => svg.setAttribute('viewBox', estreito.matches ? '0 40 420 275' : '0 0 560 320');
    estreito.addEventListener('change', ajustar);
    ajustar();
  });

  const io = new IntersectionObserver(es => es.forEach(x => {
    if (x.isIntersecting) { x.target.classList.add('in'); io.unobserve(x.target); }
  }), { threshold: 0.12 });
  $$('.rv').forEach(el => io.observe(el));

  // seletor por tipo de obra
  const PICK = {
    casa: ['Concreto convencional', 'Para fundação, pilares, vigas e lajes de casas. A classe de resistência é a do projeto.', 'convencional'],
    alto: ['Concreto bombeável', 'Sobe pela tubulação até o pavimento. Informe a altura e o acesso da bomba.', 'bombeavel'],
    galpao: ['Concreto com fibras', 'Ajuda a controlar fissuras em pisos de grande área, junto com um bom plano de juntas.', 'com-fibras'],
    externa: ['Concreto permeável', 'Para calçadas e estacionamentos leves que precisam deixar a água infiltrar.', 'permeavel'],
    alvenaria: ['Argamassa estabilizada', 'Chega pronta para assentar e revestir, sem mistura no canteiro.', 'argamassa-estabilizada']
  };
  $$('[data-picker]').forEach(p => {
    const show = k => {
      const [t, d, slug] = PICK[k];
      $('h3', p).textContent = t; $('.answer p:not(.tag)', p).textContent = d; $('.answer a', p).href = '/produtos/' + slug;
      $$('button', p).forEach(b => b.setAttribute('aria-pressed', b.dataset.k === k));
    };
    $$('button', p).forEach(b => b.addEventListener('click', () => show(b.dataset.k)));
    show('casa');
  });

  // filtro do catálogo
  $$('[data-filter] button').forEach(b => b.addEventListener('click', () => {
    $$('[data-filter] button').forEach(x => x.setAttribute('aria-pressed', x === b));
    $$('.pcard[data-fam]').forEach(c => (c.hidden = !!b.dataset.v && c.dataset.fam !== b.dataset.v));
  }));

  // calculadora
  $$('[data-calc]').forEach(f => {
    const fmt = n => n.toLocaleString('pt-BR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
    const run = () => {
      const forma = f.forma.value;
      $$('[data-f]', f).forEach(l => (l.hidden = !l.dataset.f.split(' ').includes(forma)));
      const n = k => Math.max(0, parseFloat(f.elements[k].value) || 0);
      let v = forma === 'placa' ? n('c') * n('l') * n('esp') / 100
        : forma === 'viga' ? n('c') * n('l') * n('alt') / 100
          : Math.PI * (n('d') / 200) ** 2 * n('h');
      v *= n('q');
      const total = v * (1 + n('perda') / 100);
      $('[data-vol]', f).textContent = fmt(total);
      $('[data-det]', f).textContent = `${fmt(v)} m³ da peça + ${n('perda')}% de folga`;
      $('[data-pedir]', f).href = '/orcamento?volume=' + total.toFixed(2);
    };
    f.addEventListener('input', run);
    f.addEventListener('submit', ev => ev.preventDefault());
    run();
  });

  // checklist salvo no navegador
  $$('[data-check] input').forEach((c, i) => {
    const key = 'max-check-' + i;
    try { c.checked = localStorage.getItem(key) === '1'; } catch {}
    c.addEventListener('change', () => { try { localStorage.setItem(key, c.checked ? '1' : '0'); } catch {} });
  });

  // orçamento: monta a mensagem e envia por WhatsApp ou e-mail, conforme CONFIG
  const form = $('[data-form]');
  if (form) {
    const q = new URLSearchParams(location.search);
    if (q.get('produto')) form.elements.Produto.value = q.get('produto');
    if (q.get('volume')) { form.elements.Volume.step = 'any'; form.elements.Volume.value = q.get('volume'); }
    form.addEventListener('submit', ev => {
      ev.preventDefault();
      const prod = form.elements.Produto;
      const linhas = [...new FormData(form)].map(([k, v]) => {
        if (k === 'Produto') v = prod.options[prod.selectedIndex].text;
        if (k === 'Data' && v) v = v.split('-').reverse().join('/');
        return v ? `${k}: ${v}` : null;
      }).filter(Boolean);
      const msg = 'Pedido de orçamento - Max Concretos\n' + linhas.join('\n');
      const box = $('.sent', form), { whatsapp, email } = window.MAX;
      box.hidden = false;
      $('textarea', box).value = msg;
      if (whatsapp) {
        $('p', box).textContent = 'Abrindo o WhatsApp. Se não abrir, copie o texto abaixo.';
        window.open(`https://wa.me/${whatsapp}?text=${encodeURIComponent(msg)}`, '_blank', 'noopener');
      } else if (email) {
        $('p', box).textContent = 'Abrindo o seu e-mail. Se não abrir, copie o texto abaixo.';
        location.href = `mailto:${email}?subject=${encodeURIComponent('Orçamento')}&body=${encodeURIComponent(msg)}`;
      } else {
        $('p', box).textContent = 'Pedido montado, mas ainda não enviado: falta cadastrar o WhatsApp ou o e-mail da empresa. Copie o texto abaixo.';
      }
    });
    $('[data-copy]', form).addEventListener('click', ev => {
      navigator.clipboard.writeText($('.sent textarea', form).value).then(() => (ev.target.textContent = 'Copiado'));
    });
  }
})();
