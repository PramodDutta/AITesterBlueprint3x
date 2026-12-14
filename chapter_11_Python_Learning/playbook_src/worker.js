// One worker per run. All files are written inside Pyodide's in-memory filesystem.
const base = 'https://cdn.jsdelivr.net/pyodide/v0.27.7/full/';
self.onmessage = async ({data}) => {
  try {
    importScripts(base + 'pyodide.js');
    const py = await loadPyodide({indexURL:base, stdout:()=>{}, stderr:()=>{}});
    if (data.test) {
      postMessage({stage:"Loading pytest…"});
      await py.loadPackage("pytest");
    }
    postMessage({stage:data.test?"Running pytest…":"Running Python…"});
    py.FS.mkdirTree("/work");
    py.FS.chdir("/work");
    for (const [name, content] of Object.entries({...data.support, [data.name]:data.code})) {
      const path = "/work/" + name;
      if (name.includes("/")) py.FS.mkdirTree(path.slice(0,path.lastIndexOf("/")));
      py.FS.writeFile(path,content);
    }
    py.globals.set("student_file", data.name);
    py.globals.set("is_test", data.test);
    const result = py.runPython(`
import contextlib, io, sys, traceback, runpy, os, json
sys.path.insert(0, "/work")
os.environ["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
output = io.StringIO()
success = True
with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
    try:
        if is_test:
            import pytest
            success = pytest.main(["-q", "--tb=short", "-p", "no:cacheprovider", student_file]) == 0
        else:
            runpy.run_path(student_file, run_name="__main__")
    except BaseException as error:
        success = False
        trace = [s for s in traceback.extract_tb(error.__traceback__) if s.filename == student_file]
        if trace:
            traceback.print_list(trace, file=output)
        output.writelines(traceback.format_exception_only(type(error), error))
json.dumps({"ok": success, "output": output.getvalue()[:40000]})
`);
    postMessage(JSON.parse(result));
  } catch (err) {
    postMessage({ok:false, output:"The browser could not start Python. Check your connection or download the code ZIP and use Python setup.\n\n"+(err.message || (err.errno ? "File error " + err.errno : String(err)))});
  }
};
