import zipfile
from apk_truth.analyzer import analyze_apk

def test_analyzer_lists_dex_and_urls(tmp_path):
    sample = tmp_path / "sample.apk"
    with zipfile.ZipFile(sample, "w") as apk:
        apk.writestr("AndroidManifest.xml", "<manifest/>" )
        apk.writestr("classes.dex", "https://example.test/path")
    result = analyze_apk(sample)
    assert result["dex_files"] == ["classes.dex"]
    assert "https://example.test/path" in result["embedded_urls"]
