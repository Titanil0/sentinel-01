#!/usr/bin/env python3
"""Dependency-free structural and syntax checks for SENTINEL-01."""
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
SW = ROOT / "sw.js"
MANIFEST = ROOT / "manifest.webmanifest"

class ScriptCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_script = False
        self.current = []
        self.scripts = []
    def handle_starttag(self, tag, attrs):
        if tag.lower() == "script":
            self.in_script = True
            self.current = []
    def handle_data(self, data):
        if self.in_script:
            self.current.append(data)
    def handle_endtag(self, tag):
        if tag.lower() == "script" and self.in_script:
            self.scripts.append("".join(self.current))
            self.in_script = False

def fail(message):
    raise SystemExit("FAIL: " + message)

for required in ("index.html", "sw.js", "manifest.webmanifest", "privacy.html", "terms.html"):
    if not (ROOT / required).is_file():
        fail(f"missing required file: {required}")

html = INDEX.read_text(encoding="utf-8")
parser = ScriptCollector()
parser.feed(html)
if not parser.scripts:
    fail("no script block found")

# Check every inline script using Node's parser without executing browser code.
for number, script in enumerate(parser.scripts, start=1):
    if not script.strip():
        continue
    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as temp:
        temp.write(script)
        temp.flush()
        result = subprocess.run(["node", "--check", temp.name], capture_output=True, text=True)
        if result.returncode:
            fail(f"inline JavaScript block {number} has syntax errors:\n{result.stderr}")

try:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
except Exception as exc:
    fail(f"manifest is not valid JSON: {exc}")
if manifest.get("lang") != "fr-FR":
    fail("manifest language should remain fr-FR")

sw = SW.read_text(encoding="utf-8")
cache_match = re.search(r"const CACHE='([^']+)'", sw)
if not cache_match:
    fail("service worker cache name missing")
if "sentinel-01-v3-11-static" not in cache_match.group(1):
    fail("unexpected cache version; update the check when intentionally releasing a new cache")

# Ensure local self-tests remain visible in source; CI syntax checks do not execute browser tests.
test_section = html.split("function runSelfTests()", 1)
if len(test_section) != 2:
    fail("runSelfTests function missing")
test_section = test_section[1].split("function assistantAnswer", 1)[0]
test_count = len(re.findall(r"\{name:'", test_section))
if test_count < 16:
    fail(f"expected at least 16 local self-test cases, found {test_count}")

if "const UI_MESSAGES=" not in html or "function applyLanguage(language)" not in html:
    fail("multilingual navigation layer is missing")
for language in ("fr:{", "en:{", "es:{"):
    if language not in html:
        fail(f"missing language dictionary: {language}")
if 'id="languageSelect"' not in html or "localStorage.setItem(LANGUAGE_KEY,selected)" not in html:
    fail("language preference selector or persistence missing")

print(f"PASS: {len(parser.scripts)} inline script block(s) parse successfully")
print(f"PASS: manifest JSON valid; {test_count} local self-test cases present")
print("PASS: required static files and service worker cache marker present")
for required_id in ("workspace", "assetName", "assetList", "baselineList", "exportWorkspaceBtn", "caseTitle", "caseList", "addCaseBtn"):
    if f'id="{required_id}"' not in html:
        fail(f"workspace interface element missing: {required_id}")
for required_function in ("function readAssets()", "function renderBaseline()", "function exportWorkspace()", "function readCases()", "function renderCases()"):
    if required_function not in html:
        fail(f"workspace function missing: {required_function}")
print("PASS: v2.5 workspace, asset inventory, baseline checklist and export hooks present")
if "renderCases();" not in html[html.rfind("setProfile();"):]:
    fail("incident register is not initialized on application startup")
for required_id in ("novaActions", "novaStatus"):
    if f'id="{required_id}"' not in html:
        fail(f"NOVA interface element missing: {required_id}")
if 'class="nova-avatar"' not in html:
    fail("NOVA avatar element missing")
for required_function in ("const TRUSTED_RESOURCES=", "function openTrusted(key)", "function renderNovaActions(topic)"):
    if required_function not in html:
        fail(f"NOVA interaction missing: {required_function}")
if "\\nfunction assistantAnswer" in html or ";\\n if(/ouvrir" in html:
    fail("literal escaped newline found in NOVA JavaScript")
if "function openTrusted(key)" not in html or "window.location.assign(item.url)" not in html:
    fail("trusted destination must navigate in current tab through the approved resource registry")
if "window.location.assign('https://www.google.com/search?q='+encodeURIComponent(query))" not in html:
    fail("NOVA explicit Google search intent is missing")
for required_id in ("resourceSearch", "resourceCategory", "resourceGrid"):
    if f'id="{required_id}"' not in html:
        fail(f"NOVA resource directory element missing: {required_id}")
for required_function in ("function renderResourceDirectory()", "const TRUSTED_RESOURCES=", "function openTrusted(key)"):
    if required_function not in html:
        fail(f"NOVA resource directory function missing: {required_function}")
if "renderResourceDirectory();" not in html[html.rfind("setProfile();"):]:
    fail("NOVA resource directory is not initialized on startup")
if "function openTrusted(key)" not in html or "window.location.assign(item.url)" not in html:
    fail("trusted resource click does not navigate in current tab through the approved registry")
for required_id in ("command", "missionInput", "buildMissionBtn", "missionOutput", "federatedQuery"):
    if f'id="{required_id}"' not in html:
        fail(f"Intelligence Studio element missing: {required_id}")
for required_token in ("const AGENT_PROMPTS=", "function buildMission()", "function launchSearchEngine(engine)", "function launchProvider(provider)", "data-page=" + '"command"'):
    if required_token not in html:
        fail(f"Intelligence Studio capability missing: {required_token}")
if not re.search(r"VERSION 3\\.[89]", html):
    fail("supported interface version label missing")
for required_id in ("gatewayUrl", "gatewayToken", "runRemoteBtn", "gatewayHealthBtn", "gatewayStatus"):
    if f'id="{required_id}"' not in html:
        fail(f"gateway UI element missing: {required_id}")
for required_function in ("function gatewayConfig()", "async function fetchWithTimeout(", "async function runRemoteMission()", "async function gatewayHealth()"):
    if required_function not in html:
        fail(f"gateway integration function missing: {required_function}")
if "gatewayProvider" in html or "searchViaGateway" in html or "gatewaySearchBtn" in html:
    fail("inactive gateway provider/search controls must be removed")
if "credentials:'omit'" not in html or "gatewaySessionToken" not in html:
    fail("gateway requests must omit browser credentials and use session-only token")
if "Fournisseur actuellement pris en charge : Cloudflare Workers AI" not in html:
    fail("AI Studio must accurately identify its active provider")
print("PASS: current gateway UI, session token, request timeouts and provider disclosure")
for marker in ('id="settingsProfile"', 'id="settingsProfileStatus"', 'Historique et conservation', 'Limites fonctionnelles', 'Version et état technique'):
    if marker not in html:
        fail(f"accurate settings panel missing: {marker}")
if "Fonctions de la version 2.4" in html or "Cette édition ne contient aucun outil d’analyse distant" in html:
    fail("obsolete settings copy remains")
print("PASS: v3.8 settings and operational disclosures")
# v3.4 smart search / URL routing
for required in ('id="smartActionBtn"', 'function smartUrlAction()', "https://www.google.com/search?q=", "window.location.assign(target)", "id=\"url\""):
    if required not in html:
        fail(f"smart search flow missing: {required}")
if "sentinel-01-v3-11-static" not in (ROOT / "sw.js").read_text(encoding="utf-8"):
    fail("service worker cache marker does not match the v3.11 static cache")
print("PASS: v3.4 smart search and URL analysis routing present")

# v3.5 interaction regressions: one Enter route, accessible animated navigation.
if html.count("$('url').addEventListener('keydown'") != 1:
    fail("URL field must have exactly one Enter handler")
for marker in ("function smartUrlAction()", "function show(id)", "viewEnter", "prefers-reduced-motion", "heading.focus({preventScroll:true})"):
    if marker not in html:
        fail(f"interaction improvement missing: {marker}")
print("PASS: v3.5 navigation, motion accessibility and single URL Enter handler")

# v3.6 NOVA intent routing: explicit web search and safe URL handoff.
for marker in ("function routeNovaIntent(q)", "function addNovaAction(label,action)", "https://www.google.com/search?q=", "Adresse transférée à l’analyse locale. Rien n’a été ouvert."):
    if marker not in html:
        fail(f"NOVA intent routing missing: {marker}")
if any(name in html for name in ("DuckDuckGo", "Bing", "Brave")):
    fail("retired external search engines must not appear in the application")
print("PASS: v3.8 NOVA Google-only search and safe URL intent routing")

# Operational smoke-check script is present and must remain read-only.
smoke = ROOT / "scripts" / "smoke_check.py"
if not smoke.is_file():
    fail("public operational smoke-check script missing")
smoke_source = smoke.read_text(encoding="utf-8").replace(" ", "")
for marker in ("RETRIES=3", "TIMEOUT=15", "HTTP200", "notuser"):
    if marker not in smoke_source:
        fail(f"operational smoke-check guard missing: {marker}")
print("PASS: public read-only operational smoke-check is present")


# MATRIX standalone app checks
matrix = ROOT / "matrix" / "index.html"
if not matrix.is_file():
    fail("independent MATRIX application missing")
matrix_html = matrix.read_text(encoding="utf-8")
for marker in ('id="agents"', 'id="games"', 'id="audio"', 'id="graphics"', 'id="radio"', 'id="video"', 'id="camera"', 'getUserMedia', 'stopCamera', 'matrix-art.png'):
    if marker not in matrix_html:
        fail(f"MATRIX module or privacy guard missing: {marker}")
matrix_parser = ScriptCollector()
matrix_parser.feed(matrix_html)
for number, script in enumerate(matrix_parser.scripts, start=1):
    if script.strip():
        with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8") as temp:
            temp.write(script); temp.flush()
            result = subprocess.run(["node", "--check", temp.name], capture_output=True, text=True)
            if result.returncode:
                fail(f"MATRIX inline JavaScript block {number} has syntax errors:\\n{result.stderr}")
print("PASS: MATRIX standalone modules, JavaScript syntax and camera privacy guard")
for marker in ('id="chat"', 'id="generator"', 'id="genMode"', 'id="genCreate"', 'id="genPromptOnly"', 'ComfyUI', 'Runway', 'ElevenLabs', "data.content==='string'"):
    if marker not in matrix_html:
        fail(f"MATRIX AI hub or generator alternative missing: {marker}")
print("PASS: MATRIX chatbot hub, multi-modal generator and alternative tool paths")
for marker in ('id="assetImport"', 'id="assetLibrary"', 'indexedDB.open(MEDIA_DB,1)', 'MAX_MEDIA_BYTES=100*1024*1024', "credentials:'omit'"):
    if marker not in matrix_html:
        fail(f"MATRIX local media library guard missing: {marker}")
print("PASS: MATRIX local media library, file-size guard and no-upload architecture markers")
for marker in ('id="projectName"', 'id="projectBrief"', 'id="projectSnapshot"', 'id="projectImport"', "const PROJECTS_KEY='matrix_projects_v1'", 'function readProjects()', 'function refreshProjects('):
    if marker not in matrix_html:
        fail(f"MATRIX project workspace capability missing: {marker}")
print("PASS: MATRIX project workspace, version snapshots and JSON portability markers")


