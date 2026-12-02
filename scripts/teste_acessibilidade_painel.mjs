// Árvore de acessibilidade do painel via protocolo de depuração do Edge (sem bibliotecas).
import { spawn } from "node:child_process";
const EDGE = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe";
const URL_ = "file:///C:/dados/migracao-votos-2026/painel/index.html#uf=BA&hip=intermediaria";
const p = spawn(EDGE, ["--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--remote-debugging-port=9333",
  "--user-data-dir=" + process.env.TEMP + "/edge-a11y", "--window-size=1200,1600", URL_], { stdio: "ignore" });
const dorme = ms => new Promise(r => setTimeout(r, ms));
let alvo;
for (let k = 0; k < 40 && !alvo; k++) { await dorme(500); try { alvo = (await (await fetch("http://127.0.0.1:9333/json/list")).json()).find(t => t.type === "page"); } catch {} }
const ws = new WebSocket(alvo.webSocketDebuggerUrl);
await new Promise(r => ws.onopen = r);
let id = 0; const pend = {};
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m.result || m); delete pend[m.id]; } };
const cmd = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({ id: i, method, params })); });
const ev = async expr => (await cmd("Runtime.evaluate", { expression: expr, awaitPromise: true, returnByValue: true })).result?.value;
for (let k = 0; k < 40 && !(await ev("document.documentElement.dataset.pronto")); k++) await dorme(250);
await cmd("Accessibility.enable");
const arvore = async () => (await cmd("Accessibility.getFullAXTree")).nodes.filter(n => !n.ignored);
const nome = n => n.name?.value || "";
let nos = await arvore();
const papeis = {}; nos.forEach(n => { const r = n.role?.value; papeis[r] = (papeis[r] || 0) + 1; });
console.log("Papéis principais:", JSON.stringify(Object.fromEntries(Object.entries(papeis).filter(([r]) => ["button", "combobox", "heading", "table", "region", "img", "graphics-symbol", "status", "group", "link"].includes(r)))));
console.log("Botões de hipótese:", nos.filter(n => n.role?.value === "button" && /troca|Estimativa/i.test(nome(n))).map(n => nome(n) + (n.properties?.find(p => p.name === "pressed")?.value?.value === "true" ? " [pressionado]" : "")).join(" | "));
console.log("Filtros:", nos.filter(n => n.role?.value === "combobox").map(n => nome(n)).join(" | "));
console.log("Títulos:", nos.filter(n => n.role?.value === "heading").map(n => nome(n)).slice(0, 12).join(" | "));
const fluxos = nos.filter(n => /para Não votou|para Lula|para Flávio/.test(nome(n)));
console.log(`Fluxos com nome acessível: ${fluxos.length}; exemplo: "${nome(fluxos[0])}"`);
const nosSk = nos.filter(n => n.role?.value === "button" && /escala do modelo/.test(nome(n)));
console.log(`Nós do Sankey como botões: ${nosSk.length}; exemplo: "${nome(nosSk[0])}"`);
// teclado: foco num nó e Enter
await ev(`document.querySelector('.no[data-o="2"]').focus()`);
await cmd("Input.dispatchKeyEvent", { type: "keyDown", key: "Enter", code: "Enter", windowsVirtualKeyCode: 13 });
await cmd("Input.dispatchKeyEvent", { type: "keyUp", key: "Enter", code: "Enter", windowsVirtualKeyCode: 13 });
await dorme(300);
console.log("Depois de Enter no nó Cury: foco em", await ev(`document.activeElement.getAttribute('aria-label')`), "| aria-pressed =", await ev(`document.activeElement.getAttribute('aria-pressed')`),
  "| dica visível:", await ev(`!document.getElementById('dica').hidden`), "| fluxos destacados:", await ev(`document.querySelectorAll('.lk.on').length`));
// hipótese: clique e anúncio
await ev(`document.querySelector('#hip button[data-id="maxima"]').click()`);
await dorme(300);
console.log("Anúncio (aria-live) após trocar hipótese:", await ev(`document.getElementById('anuncio').textContent`));
console.log("Foco depois do clique continua no botão:", await ev(`document.activeElement && document.activeElement.dataset ? document.activeElement.dataset.id : null`));
// Tab percorre: hipóteses, fluxos, nós
const tabs = [];
await ev(`document.body.focus()`);
for (let k = 0; k < 12; k++) { await cmd("Input.dispatchKeyEvent", { type: "keyDown", key: "Tab", code: "Tab", windowsVirtualKeyCode: 9 }); await cmd("Input.dispatchKeyEvent", { type: "keyUp", key: "Tab", code: "Tab", windowsVirtualKeyCode: 9 });
  tabs.push(await ev(`(document.activeElement.getAttribute('aria-label') || document.activeElement.textContent || document.activeElement.tagName).trim().slice(0, 40)`)); }
console.log("Sequência de Tab:", tabs.join(" → "));
// contraste (rápido): cor do texto secundário sobre o fundo
console.log("Cores (texto secundário / fundo):", await ev(`getComputedStyle(document.querySelector('.sub2')).color + ' / ' + getComputedStyle(document.body).backgroundColor`));
ws.close(); p.kill();
process.exit(0);
