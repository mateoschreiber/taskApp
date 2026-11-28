"""Render Mermaid fences in a browser to validate their syntax."""

from pathlib import Path
import os
import re

from playwright.sync_api import sync_playwright


SOURCE = Path("docs/arquitectura.md").read_text(encoding="utf-8")
DIAGRAMS = re.findall(r"^```mermaid\s*\r?\n([\s\S]*?)^```\s*$", SOURCE, re.MULTILINE)
BUNDLE = os.environ["TASKAPP_MERMAID_BUNDLE"]

if not DIAGRAMS:
    raise RuntimeError("No se encontraron bloques Mermaid para validar.")

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(channel=os.getenv("TASKAPP_BROWSER", "chrome"))
    page = browser.new_page()
    page.set_content("<!doctype html><html lang='es'><body></body></html>")
    page.add_script_tag(path=BUNDLE)
    page.evaluate("mermaid.initialize({ startOnLoad: false, securityLevel: 'strict' })")
    for index, diagram in enumerate(DIAGRAMS):
        page.evaluate(
            """async ({ id, source }) => {
              const { svg } = await mermaid.render(id, source);
              document.body.insertAdjacentHTML('beforeend', svg);
            }""",
            {"id": f"taskapp-diagram-{index}", "source": diagram},
        )
    assert page.locator("svg").count() == len(DIAGRAMS)
    print(f"{len(DIAGRAMS)} diagrama(s) Mermaid validado(s) y renderizado(s) en Chromium.")
    browser.close()
