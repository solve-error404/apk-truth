"""Safe, offline APK archive inventory. Does not execute the APK."""
import re, zipfile
from pathlib import PurePosixPath

PERMISSION_RE = re.compile(r"android\.permission\.[A-Z0-9_]+")
URL_RE = re.compile(r"https?://[A-Za-z0-9._~:/?#\[\]@!$&'()*+,;=%-]+")

def analyze_apk(path):
    if not zipfile.is_zipfile(path):
        raise ValueError("Input is not a readable ZIP/APK archive")
    with zipfile.ZipFile(path) as apk:
        names = apk.namelist()
        if "AndroidManifest.xml" not in names:
            raise ValueError("AndroidManifest.xml is missing")
        total = sum(info.file_size for info in apk.infolist())
        if total > 512 * 1024 * 1024:
            raise ValueError("Archive expands beyond the 512 MiB safety limit")
        strings = []
        for name in names:
            if name.endswith((".dex", ".xml", ".json", ".txt", ".properties")) and not name.endswith("AndroidManifest.xml"):
                data = apk.read(name)
                strings.extend(URL_RE.findall(data.decode("utf-8", errors="ignore")))
        manifest_bytes = apk.read("AndroidManifest.xml")
        readable_manifest = manifest_bytes.decode("utf-8", errors="ignore")
        permissions = sorted(set(PERMISSION_RE.findall(readable_manifest)))
        return {"file": PurePosixPath(str(path)).name, "entries": len(names),
                "expanded_size_bytes": total, "dex_files": [n for n in names if n.endswith(".dex")],
                "native_libraries": [n for n in names if n.endswith(".so")],
                "permissions_extracted_from_plaintext_manifest": permissions,
                "embedded_urls": sorted(set(strings)),
                "manifest_note": "Binary Android XML is not decoded by this MVP; plaintext permission extraction may be incomplete.",
                "limitations": ["Static inventory only; APK is never executed.", "Obfuscation and binary XML limit string extraction.", "No malware verdict is produced."]}
