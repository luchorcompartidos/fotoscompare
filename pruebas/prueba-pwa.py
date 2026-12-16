# Prueba de la web instalable: servir el repo con `python3 -m http.server 8765` y correr este script (Playwright).
import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx = await b.new_context()
        pg = await ctx.new_page(); errs=[]
        pg.on("console", lambda m: m.type=="error" and errs.append(m.text))
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto("http://localhost:8765/")
        await pg.wait_for_function("navigator.serviceWorker.controller || navigator.serviceWorker.ready", timeout=10000)
        await pg.evaluate("navigator.serviceWorker.ready")
        print("sw:", await pg.evaluate("navigator.serviceWorker.ready.then(r=>r.active.scriptURL)"))
        cdp = await ctx.new_cdp_session(pg)
        m = await cdp.send("Page.getAppManifest"); print("manifest errors:", m.get("errors"))
        try:
            ii = await cdp.send("Page.getInstallabilityErrors"); print("installability:", ii)
        except Exception as e: print("inst?", e)
        print("cachés:", await pg.evaluate("caches.keys()"))
        await pg.click("#menuBtn"); await pg.click("#instBtn")
        print("dlg:", (await pg.inner_text("#dlg"))[:60].replace("\n"," "))
        await pg.reload(); await pg.wait_for_timeout(500)
        await ctx.set_offline(True)
        await pg.reload(); print("offline title:", await pg.title())
        print("errores:", [e for e in errs if "api.github" not in e and "Failed to load" not in e][:5])
        await b.close()
asyncio.run(main())
