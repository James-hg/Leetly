"""Temporarily register only this probe. Refuse to replace an existing host."""
import json
import pathlib
import sys

root = pathlib.Path(__file__).resolve().parent
folder = pathlib.Path.home() / "Library/Application Support/Google/Chrome/NativeMessagingHosts"
target = folder / "local.leetly.mzero.json"
config = dict(name="local.leetly.mzero", description="Temporary Leetly panel test",
              path=str(root / "build/host.py"), type="stdio",
              allowed_origins=["chrome-extension://ppbibkjgblfdpnfeidfkmbpaoacaohec/"])
if sys.argv[1:] == ["install"]:
    folder.mkdir(parents=True, exist_ok=True)
    with target.open("x") as file:
        json.dump(config, file)
elif sys.argv[1:] == ["remove"] and json.loads(target.read_text()) == config:
    target.unlink()
else:
    raise SystemExit("Expected install or remove with matching registration")
