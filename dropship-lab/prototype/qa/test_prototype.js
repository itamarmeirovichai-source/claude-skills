// QA for the private generic prototype. Fictional data only.
// Run: node prototype/qa/test_prototype.js   (uses the pre-installed Playwright + Chromium)
const { chromium } = require("playwright");
const path = require("path");
const fs = require("fs");

const FILE = "file://" + path.resolve(__dirname, "..", "index.html");
const OUT = __dirname;
const results = [];
const rec = (id, check, expected, observed, ok) => results.push({ id, check, expected, observed: String(observed), ok });

(async () => {
  const browser = await chromium.launch();
  const requests = [];

  async function newPage(viewport, dsf = 1) {
    const ctx = await browser.newContext({ viewport, deviceScaleFactor: dsf });
    const page = await ctx.newPage();
    page.on("request", r => { if (!r.url().startsWith("file://") && !r.url().startsWith("data:")) requests.push(r.url()); });
    const errors = [];
    page.on("pageerror", e => errors.push(e.message));
    page.on("console", m => { if (m.type() === "error") errors.push(m.text()); });
    await page.goto(FILE);
    return { page, ctx, errors };
  }

  // ---------------- mobile flow
  const { page, errors } = await newPage({ width: 390, height: 844 });
  const text = sel => page.locator(sel).innerText();

  // Q01 navigation: every footer/nav link renders a page with an h1, no "not found"
  const hrefs = await page.$$eval("a[href^='#/']", as => [...new Set(as.map(a => a.getAttribute("href")))]);
  const bad = [];
  for (const h of hrefs) {
    await page.goto(FILE + h);
    const h1 = await page.locator("h1").first().innerText();
    if (!h1 || /not found/i.test(h1)) bad.push(h);
  }
  rec("Q01", "Navigation & links", "All internal links render a page with an h1", `${hrefs.length} links, broken: ${bad.join(",") || "none"}`, bad.length === 0);

  // Q02 search hit + miss + empty
  await page.goto(FILE + "#/");
  await page.fill("#q", "refund"); await page.press("#q", "Enter");
  await page.waitForSelector("#results li, #noresults");
  const hits = await page.locator("#results li").count();
  await page.fill("#q", "zzzz"); await page.press("#q", "Enter");
  await page.waitForSelector("#noresults");
  const none = await page.locator("#noresults").count();
  await page.fill("#q", "   "); await page.press("#q", "Enter");
  await page.waitForSelector("main h1:has-text('Search') + p.error");
  const emptyMsg = await page.locator("main .error").count();
  rec("Q02", "Search", "'refund' finds pages; 'zzzz' shows no-results; blank shows error", `hits=${hits}, noresults=${none}, blankError=${emptyMsg}`, hits > 0 && none === 1 && emptyMsg === 1);

  // Q03 out-of-stock variant disabled
  await page.goto(FILE + "#/product");
  const oosDisabled = await page.locator("input[value='v3']").isDisabled();
  const oosLabel = await page.locator("label.oos").innerText();
  rec("Q03", "Out-of-stock state", "Variant C disabled and labelled out of stock", `disabled=${oosDisabled}, label='${oosLabel.trim()}'`, oosDisabled && /out of stock/.test(oosLabel));

  // Q04 quantity validation errors
  await page.fill("#qty", "0"); await page.click("#addbtn");
  const e0 = await text("#qtyerr");
  await page.fill("#qty", "11"); await page.click("#addbtn");
  const e11 = await text("#qtyerr");
  await page.fill("#qty", "1.5"); await page.click("#addbtn");
  const ef = await text("#qtyerr");
  const countAfterErrors = await text("#cartcount");
  rec("Q04", "Quantity error states", "0, 11 and 1.5 rejected with a message; cart stays 0", `'${e0}' / '${e11}' / '${ef}' / cart=${countAfterErrors}`, !!e0 && !!e11 && !!ef && countAfterErrors === "0");

  // Q05 cart math: 1 × A -> 24.00 + 4.95 = 28.95 ; then +1 B -> 48.00, free shipping -> 48.00
  await page.fill("#qty", "1"); await page.check("input[value='v1']"); await page.click("#addbtn");
  await page.goto(FILE + "#/cart");
  const t1 = [await text("#subtotal"), await text("#shipping"), await text("#total")].join(" ");
  await page.goto(FILE + "#/product");
  await page.check("input[value='v2']"); await page.fill("#qty", "1"); await page.click("#addbtn");
  await page.goto(FILE + "#/cart");
  const t2 = [await text("#subtotal"), await text("#shipping"), await text("#total")].join(" ");
  // increase A to 2 -> subtotal 72.00
  await page.click("button[data-act='inc'][data-v='v1']");
  const t3 = [await text("#subtotal"), await text("#shipping"), await text("#total")].join(" ");
  // remove B, decrement A to 1 -> back to 28.95
  await page.click("button[data-act='rm'][data-v='v2']");
  await page.click("button[data-act='dec'][data-v='v1']");
  const t4 = [await text("#subtotal"), await text("#shipping"), await text("#total")].join(" ");
  const okMath = t1 === "$24.00 $4.95 $28.95" && t2 === "$48.00 $0.00 $48.00" && t3 === "$72.00 $0.00 $72.00" && t4 === "$24.00 $4.95 $28.95";
  rec("Q05", "Cart math (illustrative $24 item, $4.95 ship, free ≥ $40)", "28.95 → 48.00 → 72.00 → 28.95", `${t1} | ${t2} | ${t3} | ${t4}`, okMath);

  // Q06 checkout error states
  await page.goto(FILE + "#/checkout");
  await page.click("#checkoutform button[type=submit]");
  const formErr = await text("#formerr");
  const focused = await page.evaluate(() => document.activeElement.id);
  await page.fill("#email", "not-an-email"); await page.fill("#fullname", "A"); await page.fill("#zip", "1234");
  await page.click("#checkoutform button[type=submit]");
  const formErr2 = await text("#formerr");
  rec("Q06", "Checkout validation", "Empty submit → 4 errors, focus on first invalid; bad values still rejected", `'${formErr}', focus=${focused}; then '${formErr2}'`, /4 fields/.test(formErr) && focused === "email" && /fields?/.test(formErr2));

  // Q07 simulated order with fictional data
  await page.fill("#email", "test.buyer@example.invalid"); await page.fill("#fullname", "Test Buyer"); await page.fill("#zip", "10001");
  await page.check("#terms");
  await page.click("#checkoutform button[type=submit]");
  await page.waitForSelector("#orderref");
  const ref = await text("#orderref"), conf = await text("#conftotal"), cartAfter = await text("#cartcount");
  const fictional = await page.locator("text=simulated confirmation with fictional data").count();
  rec("Q07", "Simulated order confirmation", "Mock ref, total $28.95, cart emptied, labelled simulated", `ref=${ref}, total=${conf}, cart=${cartAfter}, label=${fictional}`, /^MOCK-\d{6}$/.test(ref) && conf === "$28.95" && cartAfter === "0" && fictional === 1);

  // Q08 empty cart & empty checkout states
  await page.goto(FILE + "#/cart");
  const emptyCart = await page.locator("#empty").count();
  await page.goto(FILE + "#/checkout");
  const emptyCo = await page.locator("text=Your cart is empty").count();
  rec("Q08", "Empty states", "Empty cart and empty checkout messages", `cart=${emptyCart}, checkout=${emptyCo}`, emptyCart === 1 && emptyCo === 1);

  // Q09 small screens: no horizontal overflow at 320 and 390
  const overflow = {};
  for (const w of [320, 390]) {
    await page.setViewportSize({ width: w, height: 700 });
    for (const h of ["#/", "#/product", "#/faq", "#/shipping"]) {
      await page.goto(FILE + h);
      const o = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
      if (o > 0) overflow[`${w}${h}`] = o;
    }
  }
  rec("Q09", "Small screens", "No horizontal scroll at 320/390 px", Object.keys(overflow).length ? JSON.stringify(overflow) : "none", Object.keys(overflow).length === 0);

  // Q10 accessibility basics: labels, single h1, lang, touch targets, skip link via keyboard
  await page.setViewportSize({ width: 390, height: 844 });
  await page.goto(FILE + "#/checkout");
  await page.goto(FILE + "#/product");
  const unlabeled = await page.$$eval("input, select", els => els.filter(e => {
    if (e.type === "radio") return !e.closest("label");
    return !(e.id && document.querySelector(`label[for='${e.id}']`)) && !e.getAttribute("aria-label");
  }).map(e => e.id || e.name));
  const h1s = await page.locator("h1").count();
  const lang = await page.getAttribute("html", "lang");
  const small = await page.$$eval("button, .btn, input:not([type=radio]):not([type=checkbox])", els =>
    els.filter(e => e.offsetParent && e.getBoundingClientRect().height < 44).map(e => e.id || e.textContent.trim()));
  await page.goto(FILE + "#/");
  await page.reload();                                  // fresh load, as a keyboard user arrives
  await page.keyboard.press("Tab");
  const firstTab = await page.evaluate(() => document.activeElement.textContent.trim());
  await page.keyboard.press("Enter");
  const afterSkip = await page.evaluate(() => document.activeElement.id);
  rec("Q10", "Accessibility basics", "All inputs labelled; one h1; lang=en; targets ≥44px; first Tab = skip link → main",
      `unlabeled=[${unlabeled}], h1=${h1s}, lang=${lang}, small=[${small}], firstTab='${firstTab}', afterSkip=${afterSkip}`,
      unlabeled.length === 0 && h1s === 1 && lang === "en" && small.length === 0 && firstTab === "Skip to content" && afterSkip === "main");

  // Q11 keyboard-only purchase path: choose variant B with arrow keys, add with Enter
  await page.goto(FILE + "#/product");
  await page.focus("input[value='v1']");
  await page.keyboard.press("ArrowRight");          // moves to v2; v3 disabled is skipped
  const chosen = await page.evaluate(() => document.querySelector("input[name=variant]:checked").value);
  await page.focus("#addbtn"); await page.keyboard.press("Enter");
  const kbCount = await text("#cartcount");
  rec("Q11", "Keyboard use", "Arrow key selects variant B; Enter adds to cart", `chosen=${chosen}, cart=${kbCount}`, chosen === "v2" && kbCount === "1");

  // Q12 colour contrast of key pairs (WCAG AA ≥ 4.5)
  const contrast = await page.evaluate(() => {
    const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255).map(c => c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4);
    const L = h => { const [r, g, b] = hex(h); return 0.2126 * r + 0.7152 * g + 0.0722 * b; };
    const cr = (a, b) => { const [x, y] = [L(a), L(b)].sort((p, q) => q - p); return +((x + 0.05) / (y + 0.05)).toFixed(2); };
    return { inkOnWhite: cr("#1f2933", "#ffffff"), mutedOnWhite: cr("#52606d", "#ffffff"), whiteOnBrand: cr("#ffffff", "#0f766e"),
             warnInkOnWarn: cr("#7c2d12", "#fef3c7"), errOnWhite: cr("#b91c1c", "#ffffff"), mutedOnSoft: cr("#52606d", "#f5f7fa") };
  });
  rec("Q12", "Colour contrast", "Every pair ≥ 4.5:1", JSON.stringify(contrast), Object.values(contrast).every(v => v >= 4.5));

  // Q13 no external requests, no storage, no JS errors
  const storage = await page.evaluate(() => localStorage.length + sessionStorage.length + document.cookie.length);
  rec("Q13", "Privacy / network", "0 external requests, 0 storage, 0 JS errors", `requests=${requests.length}, storage=${storage}, errors=${errors.length}`, requests.length === 0 && storage === 0 && errors.length === 0);

  // ---------------- screenshots for the owner (dsf 2)
  for (const [name, vp] of [["mobile", { width: 390, height: 844 }], ["desktop", { width: 1280, height: 900 }]]) {
    const s = await newPage(vp, 2);
    for (const h of ["#/", "#/product"]) {
      await s.page.goto(FILE + h);
      await s.page.screenshot({ path: path.join(OUT, `shot_${name}_${h.replace(/[#/]/g, "") || "home"}.png`), fullPage: true });
    }
    await s.ctx.close();
  }

  await browser.close();
  const lines = ["# Prototype QA results (fictional data)", "", `Run: ${new Date().toISOString()} · Chromium via Playwright · file ${path.basename(FILE)}`, "",
    "| ID | Check | Expected | Observed | Result |", "|---|---|---|---|---|",
    ...results.map(r => `| ${r.id} | ${r.check} | ${r.expected} | ${r.observed.replace(/\|/g, "/")} | ${r.ok ? "PASS" : "FAIL"} |`),
    "", "Not covered (owner checklist): real Shopify checkout, tax, shipping rates, inventory sync, payments, emails, screen-reader walkthrough with NVDA/VoiceOver."];
  fs.writeFileSync(path.join(OUT, "RESULTS.md"), lines.join("\n") + "\n");
  const failed = results.filter(r => !r.ok);
  console.log(results.map(r => `${r.ok ? "PASS" : "FAIL"} ${r.id} ${r.check} :: ${r.observed}`).join("\n"));
  process.exit(failed.length ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
