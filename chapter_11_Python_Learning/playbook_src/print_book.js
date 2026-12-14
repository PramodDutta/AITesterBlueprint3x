// Run against the loaded all-in-one HTML so printed and interactive examples stay paired.
() => {
  const pad = n => String(n).padStart(2, '0');
  const pre = s => `<pre>${esc(s.trimEnd())}</pre>`;
  const label = text => `<div class="label">${esc(text)}</div>`;

  function introduction(l) {
    const cards = l.points.map(([icon, name, detail, code]) =>
      `<div class="card">${doodle(icon)}<h3>${esc(name)}</h3>
       <p>${esc(detail)}</p><code>${esc(code)}</code></div>`).join('');
    const tip = l.id === 'overview' ? 'Trace the drawing from left to right. Cover the output, predict the result, then check your answer. Come back to the report after the dictionaries lesson.' : l.line;
    const [title, description, snippet] = l.build?.[0] ?? [l.focus, l.explain, l.key];
    return `<div>${label(l.tag)}
      <h1>${esc(l.title).replace(esc(l.accent), '<em>' + esc(l.accent) + '</em>')}</h1>
      <p class="lead">${esc(l.lead)}</p></div>
      <div><h2>${esc(l.section)}</h2><div class="cards">${cards}</div>
        <p>${esc(l.story)}</p></div>
      <div><h2>${esc(title)}</h2><p>${esc(description)}</p>${pre(snippet)}</div>
      <p class="pitfall"><b>Remember</b> ${esc(tip)}</p>
      <div class="quiz"><div><h3>Predict</h3><p>${esc(l.q)}</p>
        <p class="answer"><b>Answer</b> · ${esc(l.a)}</p></div>
        <div><h3>Try it</h3><p>${esc(l.try)}</p></div></div>`;
  }

  function example(i, j, f) {
    demo = j;
    const [name, title, , steps] = traces[i][j];
    const diagram = sketch(i);
    const cmd = 'python3 ' + (f.test ? '-m pytest -q ' : '') + f.name;
    const trace = steps.map(([step, value, tint, icon, text], k) =>
      `<div class="step-line"><span>${pad(k + 1)}</span>
      <div><b>${esc(step)}</b> ${esc(text)}</div></div>`).join('');
    return `<div>${label(`Example ${j+1} of ${traces[i].length}  ·  ${name}`)}
      <h1>${esc(title)}</h1></div>
      <figure>${diagram}</figure>
      <div class="trace">${trace}</div>
      <div><div class="bar">Run from classroom<code>${esc(cmd)}</code></div>${pre(f.code)}</div>
      <div class="output"><div class="bar">Expected output</div>${pre(f.output)}</div>
      <p class="source">Adapted from ${esc(f.source)}${Object.keys(f.support || {}).length ? ' · See the companion files in this lesson.' : ''}</p>`;
  }

  function companion(i, support) {
    const text = {
      19: 'Keep mymodule.py beside the example script. Create a folder named package for the three files whose names start with package/. Keep __init__.py empty.',
      20: 'The example text file includes a blank age. The CSV file keeps all ten expected outcomes and uses row IDs in place of login details.',
      21: 'pytest.ini registers these three markers. Use a virtual environment for pytest. After activation, use python on both macOS and Windows.'
    };
    const contents = Object.entries(support).map(([file, code]) =>
      `<div class="${i === 21 ? 'full' : ''}"><div class="bar"><code>${esc(file)}</code></div>
      ${code ? pre(code) : '<p>Leave this file empty.</p>'}</div>`).join('');
    const setup = i === 21 ? `<div><h2>Set up pytest</h2>
      <p>From Python-11-Code, create an environment and activate it using the commands for your system.</p>
      ${pre('# macOS or Linux\npython3 -m venv .venv\nsource .venv/bin/activate\n\n# Windows PowerShell\npy -m venv .venv\n.venv\\Scripts\\Activate.ps1')}</div>
      <div><h2>Run the five classroom cases</h2>
      ${pre('python -m pip install pytest\ncd classroom\npython -m pytest --collect-only -q\npython -m pytest -q\npython -m pytest -q -m smoke')}
      <p>Expect five passes overall. Selecting smoke runs three cases and deselects two.</p></div>` : '';
    return `<div>${label('Setup')}<h1>Companion files</h1>
      <p class="lead">The classroom folder already contains these files. If you’re typing the examples by hand, save them beside your scripts.</p>
      <p>${esc(text[i])}</p></div><div class="file-grid">${contents}</div>${setup}`;
  }

  const sections = lessons.map((l, i) => {
    const support = Object.assign({}, ...files[i].choices.map(c => c.support));
    const pages = [{name: l.title, html: introduction(l)}];
    if (Object.keys(support).length)
      pages.push({name: 'Companion files', html: companion(i, support)});
    files[i].choices.forEach((c,j) =>
      pages.push({name: traces[i][j][0], html: example(i,j,c), file:c.name}));
    return {name: l.title, pages};
  });

  let pageNumber = 1;
  const outline = [];
  const pages = sections.map(({name, pages}, i) => {
    const start = pageNumber;
    outline.push({name, start, pages: pages.map(({name, file}) => ({name, file}))});
    const header = i ? 'Lesson ' + pad(i) : 'Overview';
    return pages.map(({html}, j) => {
      pageNumber++;
      return `<article data-section="${i}">
        <header><b>${logo} Python for testers</b><span>${header} &nbsp; / &nbsp; ${esc(name)}</span></header>
        <main><div class="inner">${html}</div></main>
        <footer><span>AI Tester Blueprint 3x &nbsp; / &nbsp; Chapter 11</span>
        <b data-local="${j+1} / ${pages.length}">${pageNumber}</b></footer></article>`;
    }).join('');
  }).join('');
  const rows = outline.map(({start, name}, i) =>
    `<div class="row"><b>${i ? pad(i) : '◆'}</b><span>${esc(name)}</span>
      <small>${traces[i].length} examples</small><strong>${start + 1}</strong></div>`).join('');
  const cover = `<article data-section="-1">
    <header><b>${logo} AI Tester Blueprint 3x</b><span>Chapter 11 &nbsp; / &nbsp; Student workbook</span></header>
    <main><div class="inner">
      <div class="cover">${plane}${label('Python 3.12')}<h1>Python <em>for testers</em></h1>
      <p class="lead">Follow ${totalExamples} examples from your first print statement to a pytest report. Read the drawing, predict the output, then run the code.</p></div>
      <div class="toc">${rows}</div>
      <div class="start"><h3>Start here</h3>
      <p>Extract <code>Python-11-Code.zip</code>. Open a terminal in <code>Python-11-Code</code>, then run <code>cd classroom</code>. On Windows use <code>py</code> in place of <code>python3</code>.</p>
      <p>Open <code>index.html</code> for interactive diagrams and the original course files.</p></div>
    </div></main>
    <footer><span>AI Tester Blueprint 3x &nbsp; / &nbsp; Chapter 11</span><b>1</b></footer></article>`;
  const fonts = document.querySelector('style').textContent.split(':root{')[0];
  return {fonts, html:cover + pages, outline};
}
