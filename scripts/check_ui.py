#!/usr/bin/env python3
"""Dependency-free UI regression checks for SENTINEL-01."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")


class UIParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.nav_targets = []
        self.view_ids = set()
        self.buttons_without_type = []
        self.inputs = []
        self.labels = []
        self.button_stack = []
        self.buttons = []

    def handle_data(self, data):
        for button in self.button_stack:
            button["name"] += " " + data

    def handle_endtag(self, tag):
        if tag == "button" and self.button_stack:
            button = self.button_stack.pop()
            self.buttons.append(button)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        classes = a.get("class", "").split()
        if tag == "section" and "view" in classes and "id" in a:
            self.view_ids.add(a["id"])
        if tag == "button":
            self.button_stack.append({"name": a.get("aria-label", a.get("title", "")), "id": a.get("id", a.get("data-page", "(sans identifiant)"))})
        if tag == "button" and "type" not in a:
            self.buttons_without_type.append(a.get("id", a.get("data-page", "(sans identifiant)")))
        if tag == "button" and "data-page" in a:
            self.nav_targets.append(a["data-page"])
        if tag in ("input", "select", "textarea") and a.get("type") != "hidden" and "hidden" not in a:
            self.inputs.append((tag, a.get("id"), a.get("aria-label"), a.get("aria-labelledby")))
        if tag == "label":
            self.labels.append(a.get("for"))


def fail(message):
    print("FAIL:", message, file=sys.stderr)
    sys.exit(1)


p = UIParser()
p.feed(HTML)
duplicates = [key for key, count in Counter(p.ids).items() if count > 1]
if duplicates:
    fail("identifiants HTML dupliqués: " + ", ".join(duplicates))
if not p.nav_targets:
    fail("aucune entrée de navigation data-page détectée")
missing = sorted(set(p.nav_targets) - p.view_ids)
if missing:
    fail("cibles de navigation sans section .view correspondante: " + ", ".join(missing))
if len(p.nav_targets) != 8:
    fail(f"la navigation principale doit contenir 8 entrées, trouvé {len(p.nav_targets)}")
if len(p.view_ids) != 9:
    fail(f"l'application doit contenir 9 vues, trouvé {len(p.view_ids)}")
for marker in ("VERSION 3.9 — NOVA CONTEXTUELLE", "VERSION 3.9 ·", "Fonctions de la version 3.9"):
    if marker not in HTML:
        fail("libellé de version 3.9 absent ou incohérent: " + marker)
if "version 2.4" in HTML or "VERSION 3.6" in HTML:
    fail("ancien libellé de version encore présent dans l'interface")
if not ('lang="fr"' in HTML or "lang='fr'" in HTML):
    fail("langue principale française absente")
if 'name="viewport"' not in HTML:
    fail("balise viewport mobile absente")
if "prefers-reduced-motion:reduce" not in HTML:
    fail("préférence de réduction des animations non prise en compte")
if ":focus-visible" not in HTML:
    fail("indicateur de focus clavier absent")
if not re.search("<nav" + chr(92) + "b[^>]*aria-label=", HTML, re.I):
    fail("navigation principale sans nom accessible (aria-label)")
unlabelled = [(tag, ident) for tag, ident, aria, labelled in p.inputs
              if not aria and not labelled and ident not in p.labels]
if unlabelled:
    fail("champs sans label ou nom accessible: " + ", ".join(f"{tag}#{ident or '?'}" for tag, ident in unlabelled))
unnamed_buttons = [button["id"] for button in p.buttons if not button["name"].strip()]
if unnamed_buttons:
    fail("boutons sans nom accessible (texte, aria-label ou title): " + ", ".join(unnamed_buttons))
for marker in ("/* v4.0 — SENTINEL visual system */", "--focus-ring", "radial-gradient", "overflow-x:auto", "prefers-reduced-motion:reduce", ".nav button.active"):
    if marker not in HTML:
        fail("socle graphique v4.0 ou responsive absent: " + marker)
print("PASS: identité graphique v4.0, navigation mobile et adaptations responsive")

print(f"PASS: {len(p.ids)} identifiants uniques")
print(f"PASS: {len(p.nav_targets)} destinations de navigation pointent vers des vues existantes")
print("PASS: langue, viewport mobile, focus clavier et réduction des animations")
print(f"PASS: {len(p.inputs)} champs de formulaire disposent d'un nom accessible")
for marker in ('id="exportWorkspaceBtn"', 'id="importWorkspaceBtn"', 'id="workspaceImportFile"', 'id="workspaceImportStatus"', 'function validateWorkspaceImport(data)', 'async function importWorkspaceFile(file)', "data.formatVersion!==1", "file.size>1024*1024", "confirm('Restaurer cette sauvegarde ?"):
    if marker not in HTML:
        fail("sauvegarde/restauration locale absente ou incomplète: " + marker)
print("PASS: export et restauration JSON avec validation du format, limites et confirmation")
print("NOTE: contrôles statiques uniquement; ils ne remplacent pas des essais Safari/Chrome avec interaction réelle.")
