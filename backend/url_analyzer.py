"""Conservative URL inspection: never fetches or opens the submitted URL."""
from __future__ import annotations

import ipaddress
import re
from urllib.parse import urlsplit


SUSPICIOUS_TLDS = {".zip", ".mov", ".click", ".top", ".work", ".country", ".gq", ".tk"}
SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "is.gd", "buff.ly"}
BRAND_WORDS = {"paypal", "microsoft", "apple", "google", "amazon", "facebook", "instagram", "netflix", "bank"}


def inspect_url(raw: str) -> dict:
    """Return heuristic indicators only; this is not a malware verdict."""
    value = raw.strip()
    if len(value) > 2048:
        raise ValueError("URL trop longue (maximum 2048 caractères).")
    candidate = value if "://" in value else "https://" + value
    try:
        parts = urlsplit(candidate)
        host = (parts.hostname or "").rstrip(".").lower()
        port = parts.port
    except ValueError as exc:
        raise ValueError("Adresse URL invalide.") from exc
    if parts.scheme not in {"http", "https"} or not host or any(ch.isspace() for ch in value):
        raise ValueError("Saisis une URL HTTP ou HTTPS valide.")
    if parts.username or parts.password:
        raise ValueError("URL refusée : les identifiants intégrés dans l'adresse sont dangereux.")
    if len(host) > 253:
        raise ValueError("Nom d'hôte invalide.")

    indicators: list[dict] = []
    score = 0

    def add(code: str, severity: str, detail: str, points: int) -> None:
        nonlocal score
        indicators.append({"code": code, "severity": severity, "detail": detail})
        score += points

    try:
        ipaddress.ip_address(host.strip("[]"))
        add("ip-host", "medium", "L'adresse utilise une IP au lieu d'un nom de domaine.", 18)
    except ValueError:
        pass
    if parts.scheme == "http":
        add("plain-http", "medium", "La connexion n'utilise pas HTTPS.", 15)
    if port and port not in {80, 443}:
        add("unusual-port", "low", "Le port réseau est inhabituel.", 8)
    if host.startswith("xn--") or ".xn--" in host:
        add("punycode", "medium", "Le domaine contient une forme IDN encodée (à vérifier visuellement).", 15)
    if host in SHORTENERS:
        add("shortener", "medium", "Un raccourcisseur masque la destination finale.", 12)
    suffix = "." + host.rsplit(".", 1)[-1] if "." in host else ""
    if suffix in SUSPICIOUS_TLDS:
        add("uncommon-tld", "low", "L'extension du domaine est fréquemment détournée; ce n'est pas une preuve.", 8)
    if len(host) > 45 or host.count(".") >= 5:
        add("complex-host", "low", "Le nom de domaine est long ou comporte de nombreux sous-domaines.", 8)
    if re.search(r"(login|verify|secure|account|update|wallet|password)", parts.path + "?" + parts.query, re.I):
        add("credential-language", "low", "Le chemin ou les paramètres contiennent des termes souvent utilisés dans les pages de connexion.", 8)
    labels = set(re.findall(r"[a-z0-9-]+", host))
    if labels & BRAND_WORDS and len(labels) > 2:
        add("brand-in-host", "medium", "Un nom de marque apparaît dans un domaine composé; vérifie le domaine officiel.", 15)
    if len(parts.query) > 180:
        add("long-query", "low", "Les paramètres de l'URL sont particulièrement longs.", 5)

    score = min(score, 100)
    level = "élevé" if score >= 45 else "modéré" if score >= 20 else "faible"
    return {
        "input": value,
        "normalized_url": candidate,
        "hostname": host,
        "risk_score": score,
        "risk_level": level,
        "indicators": indicators,
        "verdict": "signaux suspects détectés" if indicators else "aucun signal heuristique détecté",
        "limitations": [
            "Analyse heuristique uniquement : un résultat faible ne garantit pas que le site est sûr.",
            "La destination n'est jamais ouverte ni téléchargée par ce service.",
            "La réputation en temps réel nécessite un connecteur externe configuré.",
        ],
    }
