// Test the original explorer logic without a browser DOM or network calls.
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const assert = require("node:assert/strict");
const root = path.resolve(__dirname, "..");
const html = fs.readFileSync(path.join(root, "index.html"), "utf8");
const script = html.match(/<script>([\s\S]*?)<\/script>/)[1];
const init = "initFilters(); coverage(); bind(); compareInit(); render();";
assert(script.includes(init), "Expected portal initialization");
const assertions = `
assert.equal(R.length, 3029);
assert.equal(R.filter(pass).length, 3029);
F.a = "Russia";
assert.equal(R.filter(pass).length, 1443);
F.a = "China";
assert.equal(R.filter(pass).length, 223);
F.a = "";
F.k = "1";
assert.equal(R.filter(pass).length, 30);
F.k = "";
F.q = R[0].t.toLowerCase();
assert(R.filter(pass).some(r => r.id === R[0].id));
F.q = "";
assert.equal(R.filter(pass).length, 3029);
F.a = "Russia"; F.k = "1";
assert.equal(encodeState(), "a=Russia&k=1");
F.a = ""; F.k = "";
downloadCSV(R.slice(0, 2));
assert.equal(download.name, "DCFIMIEvent_v2_4_3_selection.csv");
assert(download.csv.startsWith("\\uFEFFincident_uid,event_title,"));
assert(download.csv.includes(R[0].id));
assert(download.csv.includes(R[1].id));
`;
const download = {};
const sandbox = {
  assert, download,
  URL: {createObjectURL(blob) { download.csv = blob.text; return "blob:test"; }},
  Blob: class {constructor(parts) {this.text = parts.join("");}},
  document: {createElement() {return {click() {download.name = this.download;}};}}
};
vm.runInNewContext(script.replace(init, assertions), sandbox);
console.log("PASS: incident count, actor/corroboration/search filters, reset, URL state and CSV export");
