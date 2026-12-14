# Interactive course book

The student edition is [AI-Tester-Blueprint-3x.html](../AI-Tester-Blueprint-3x.html). Download the file and open it in a browser. From the overview, **Print course** produces a page for each chapter and the bonus project. Within a lesson, **Print lesson** prints only that lesson. **Save notes** exports your observations and quiz progress as plain text. Local storage availability depends on the browser, especially for downloaded files.

Each lesson includes a three-step diagram, a worked example, a question, an explanation and a practice task. The course uses classroom examples and simplified excerpts from the source projects. The score slider and retry simulator use local data. The linked GitHub sources contain the complete projects and their individual setup instructions. Chapter 11 also embeds the entire Python book. Its optional **Edit & run** feature needs internet access to load Python. The ZIP in that book supports local practice.

## Rebuild and verify

Build [the Python playbook](../chapter_11_Python_Learning/playbook_src/) first so the most recent student HTML is embedded. From the repository root, run the following commands with that build environment active.

```sh
python -B playbook_src/build.py
python -B playbook_src/print_course.py
python -B playbook_src/verify.py
```

The builder uses the Python standard library. It checks chapter paths against the Git index or an extracted repository and shares fonts, licenses and drawings with the Python book. If the Python HTML has yet to be generated, the preview links to its relative path. The release check requires the embedded file and compares its download byte for byte with the original.

Edit `lessons.py` for curriculum and source links. Edit `course.html`, `course.css` and `course.js` for the presentation and interactions. The offline browser checks use Playwright Chromium and pypdf.
