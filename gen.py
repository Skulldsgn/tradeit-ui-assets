import asyncio, json
from playwright.async_api import async_playwright
# поля 9-slice (CSS px, 1x): l, t, r, b
SL = {"btn":(20,22,20,16),"big":(26,28,26,24),"panel":(36,36,36,36),"card":(26,26,26,26),
      "pill":(27,24,27,25),"chip":(12,12,12,12),"field":(24,21,24,22),"seg":(7,6,7,6)}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width":1640,"height":1400}, device_scale_factor=2)
        await pg.goto("file:///home/claude/uikit/assets.html")
        await pg.wait_for_timeout(300)
        info = {}
        for el in await pg.query_selector_all(".a"):
            id_ = await el.get_attribute("id"); cls = (await el.get_attribute("class")).split()[1]
            await el.screenshot(path=f"out/{id_}.png", omit_background=True)
            box = await el.bounding_box()
            w, h = round(box["width"]*2), round(box["height"]*2)
            e = {"w": w, "h": h}
            if cls in SL:
                l,t,r,bm = SL[cls]; e["slice"] = [l*2, t*2, w-r*2, h-bm*2]
            info[id_] = e
        json.dump(info, open("out/info.json","w"), indent=0)
        await b.close()
asyncio.run(main())
