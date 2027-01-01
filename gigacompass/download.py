"""Fetch a single digest-pinned, public HTTPS ZIP. Local imports need no network."""
import hashlib
from pathlib import Path
import re
import shutil
from urllib.parse import urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, Request
from zipfile import BadZipFile, ZipFile


def digest(path):
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def validate_url(url):
    parsed = urlsplit(url)
    if (parsed.scheme != "https" or not parsed.hostname or parsed.username is not None
            or parsed.query or parsed.fragment):
        raise ValueError("Use a public HTTPS ZIP without credentials, query or fragment")


class PublicRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        validate_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def download(url, checksum, root, destination):
    validate_url(url)
    if not re.fullmatch("[a-f0-9]{64}", checksum or ""):
        raise ValueError("Supply a lowercase SHA256 for the ZIP")
    partial = root / (checksum + ".part")
    if partial.is_symlink():
        raise ValueError("Unexpected download symlink")
    if not partial.exists() or digest(partial) != checksum:
        start = partial.stat().st_size if partial.exists() else 0
        headers = {"Range": f"bytes={start}-"} if start else {}
        request = Request(url, headers=headers)
        with build_opener(PublicRedirect()).open(request, timeout=60) as response:
            if response.status == 206:
                if not response.headers.get("Content-Range", "").startswith(f"bytes {start}-"):
                    raise ValueError("Unexpected byte range")
            elif response.status != 200:
                raise ValueError("Unexpected download response")
            with partial.open("ab" if response.status == 206 else "wb") as stream:
                shutil.copyfileobj(response, stream)
            if response.headers.get("Content-Length"):
                expected = int(response.headers["Content-Length"])
                if partial.stat().st_size != expected + (start if response.status == 206 else 0):
                    raise ValueError("Interrupted download. Retry to resume")
    if digest(partial) != checksum:
        partial.unlink()
        raise ValueError("ZIP SHA256 mismatch")
    try:
        with ZipFile(partial) as archive:
            for member in archive.infolist():
                if member.is_dir():
                    continue
                path = Path(member.filename)
                if (path.is_absolute() or ".." in path.parts or "\\" in member.filename
                        or path.suffix.lower() not in {".jsonl", ".wav"}):
                    raise ValueError("Expected relative JSONL or WAV paths in ZIP")
                target = destination / path
                target.parent.mkdir(parents=True, exist_ok=True)
                with archive.open(member) as src, target.open("xb") as dst:
                    shutil.copyfileobj(src, dst)
    except BadZipFile as exc:
        raise ValueError("Invalid dataset ZIP") from exc
    finally:
        partial.unlink()
