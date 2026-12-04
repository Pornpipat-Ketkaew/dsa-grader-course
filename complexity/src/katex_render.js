// Reads a JSON array of {tex, display} on stdin, writes a JSON array of HTML strings.
// Any KaTeX error stops the build, so a typo in a formula can never reach the site.
const katex = require("katex");
const macros = {};
let input = "";
process.stdin.on("data", d => (input += d));
process.stdin.on("end", () => {
  const items = JSON.parse(input);
  const out = [];
  let bad = 0;
  for (const it of items) {
    try {
      out.push(katex.renderToString(it.tex, { displayMode: it.display, throwOnError: true, macros, strict: "ignore", output: "html" }));
    } catch (e) {
      bad++;
      console.error("KaTeX error in [" + it.where + "]: " + it.tex + "\n  " + e.message);
      out.push("<span style='color:red'>" + it.tex + "</span>");
    }
  }
  process.exitCode = bad ? 1 : 0;
  process.stdout.write(JSON.stringify(out));
});
