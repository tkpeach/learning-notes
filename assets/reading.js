(() => {
  const pageNav = document.querySelector('body > nav');
  if (pageNav) {
    const sectionLinks = pageNav.querySelectorAll('a[href^="#"]');
    const markSection = () => {
      for (const link of sectionLinks) {
        if (link.hash && link.hash === location.hash) {
          link.setAttribute('aria-current', 'location');
        } else {
          link.removeAttribute('aria-current');
        }
      }
    };
    window.addEventListener('hashchange', markSection);
    markSection();
  }

  if (document.body.hasAttribute('data-reading-progress')) {
    const progress = document.createElement('div');
    progress.className = 'reading-progress';
    progress.setAttribute('aria-hidden', 'true');
    document.body.prepend(progress);

    const updateProgress = () => {
      const page = document.scrollingElement;
      const remaining = page.scrollHeight - page.clientHeight;
      progress.hidden = remaining <= 0;
      const portion = remaining > 0 ? page.scrollTop / remaining : 0;
      progress.style.setProperty('--reading-progress', Math.max(0, Math.min(1, portion)));
    };
    window.addEventListener('scroll', updateProgress, { passive: true });
    window.addEventListener('resize', updateProgress);
    new ResizeObserver(updateProgress).observe(document.body);
    updateProgress();
  }

  const languages = new Map([
    ['language-bash', 'Shell'],
    ['language-c', 'C'],
    ['language-cpp', 'C++'],
    ['language-llvm', 'LLVM IR'],
    ['language-mir', 'MIR'],
    ['language-mlir', 'MLIR'],
    ['language-python', 'Python'],
    ['language-rust', 'Rust'],
    ['language-tablegen', 'TableGen'],
  ]);

  for (const code of document.querySelectorAll('main pre > code[class]')) {
    const language = [...code.classList].map(token => languages.get(token)).find(Boolean);
    if (!language) continue;

    const pre = code.parentElement;
    const sample = document.createElement('div');
    sample.className = 'code-sample';
    pre.before(sample);
    const toolbar = document.createElement('div');
    toolbar.className = 'code-toolbar';
    const label = document.createElement('span');
    label.textContent = language;
    toolbar.append(label);
    sample.append(toolbar, pre);

    if (!navigator.clipboard?.writeText) continue;
    const feedback = document.createElement('span');
    feedback.setAttribute('role', 'status');
    const copy = document.createElement('button');
    copy.type = 'button';
    copy.textContent = '复制代码';
    copy.setAttribute('aria-label', `复制代码（${language}）`);
    copy.addEventListener('click', async () => {
      feedback.textContent = '';
      try {
        await navigator.clipboard.writeText(code.textContent);
        feedback.textContent = '已复制';
      } catch {
        feedback.textContent = '复制失败，请手动选中代码复制';
      }
    });
    toolbar.append(feedback, copy);
  }
})();
