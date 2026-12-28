#!/bin/sh
"exec" "$HOME/.ale/venvs/gdrive/bin/python" "$0" "$@"
"""Google Drive CLI locale (no MCP, no GCP project tuo). Ricreato dopo dismissione Filip.
Usa il refresh_token + client OAuth pubblico gia' presenti in ~/.config/mcp-gdrive/.
Venv: ~/.ale/venvs/gdrive/bin/python
"""
import sys
import os
import json
import argparse
import mimetypes

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload, MediaIoBaseDownload

TOKEN_PATH = os.path.expanduser("~/.config/mcp-gdrive/token.json")
KEYS_PATH = os.path.expanduser("~/.config/mcp-gdrive/gcp-oauth.keys.json")

SCOPES = ["https://www.googleapis.com/auth/drive"]

CONVERT_MIME = {
    "sheet": "application/vnd.google-apps.spreadsheet",
    "doc": "application/vnd.google-apps.document",
    "slides": "application/vnd.google-apps.presentation",
}


def get_creds():
    with open(TOKEN_PATH) as f:
        tok = json.load(f)
    with open(KEYS_PATH) as f:
        keys = json.load(f)["installed"]
    creds = Credentials(
        token=None,
        refresh_token=tok["refresh_token"],
        token_uri="https://oauth2.googleapis.com/token",
        client_id=tok.get("client_id", keys["client_id"]),
        client_secret=tok.get("client_secret", keys["client_secret"]),
        scopes=SCOPES,
    )
    creds.refresh(Request())
    return creds


def drive_service():
    return build("drive", "v3", credentials=get_creds(), cache_discovery=False)


def cmd_upload(args):
    svc = drive_service()
    name = args.name or os.path.basename(args.file)
    body = {"name": name}
    if args.folder:
        body["parents"] = [args.folder]
    mime, _ = mimetypes.guess_type(args.file)
    mime = mime or "application/octet-stream"
    media = MediaFileUpload(args.file, mimetype=mime, resumable=True)
    if args.convert:
        body["mimeType"] = CONVERT_MIME[args.convert]
    f = svc.files().create(
        body=body, media_body=media, fields="id, webViewLink",
        supportsAllDrives=True,
    ).execute()
    print(f["webViewLink"])


def cmd_download(args):
    svc = drive_service()
    meta = svc.files().get(fileId=args.file_id, fields="name, mimeType").execute()
    out = args.out or meta["name"]
    if meta["mimeType"].startswith("application/vnd.google-apps"):
        export_mime = args.export_mime or "application/pdf"
        req = svc.files().export_media(fileId=args.file_id, mimeType=export_mime)
    else:
        req = svc.files().get_media(fileId=args.file_id)
    with open(out, "wb") as fh:
        downloader = MediaIoBaseDownload(fh, req)
        done = False
        while not done:
            _, done = downloader.next_chunk()
    print(out)


def cmd_list(args):
    svc = drive_service()
    q = []
    if args.folder:
        q.append(f"'{args.folder}' in parents")
    if args.query:
        q.append("name contains '%s'" % args.query.replace("'", "\\'"))
    q.append("trashed = false")
    query = " and ".join(q) if q else None
    res = svc.files().list(
        q=query, pageSize=args.limit,
        fields="files(id, name, mimeType, webViewLink, modifiedTime)",
        supportsAllDrives=True, includeItemsFromAllDrives=True,
    ).execute()
    for f in res.get("files", []):
        print(f"{f['id']}\t{f['name']}\t{f['mimeType']}\t{f.get('modifiedTime','')}")


def cmd_mkdir(args):
    svc = drive_service()
    body = {"name": args.name, "mimeType": "application/vnd.google-apps.folder"}
    if args.parent:
        body["parents"] = [args.parent]
    f = svc.files().create(body=body, fields="id, webViewLink").execute()
    print(f["id"], f["webViewLink"])


def cmd_rm(args):
    """Nel cestino di Drive: ci resta 30 giorni e si recupera. Per sempre si cancella solo a mano, da Drive."""
    svc = drive_service()
    f = svc.files().update(fileId=args.file_id, body={"trashed": True}, supportsAllDrives=True, fields="id, name, trashed").execute()
    print("nel cestino di Drive" if f.get("trashed") else "NON cestinato", f["name"], f["id"])


def cmd_info(args):
    """Stato di un file: tipo, md5 (solo file non Google), ultima modifica, link."""
    svc = drive_service()
    m = svc.files().get(
        fileId=args.file_id, supportsAllDrives=True,
        fields="id, name, mimeType, md5Checksum, modifiedTime, "
               "lastModifyingUser(displayName), owners(emailAddress), parents, webViewLink",
    ).execute()
    m["nativo_google"] = m["mimeType"].startswith("application/vnd.google-apps")
    print(json.dumps(m, ensure_ascii=False, indent=1))


def cmd_revisions(args):
    svc = drive_service()
    r = svc.revisions().list(
        fileId=args.file_id,
        fields="revisions(id, modifiedTime, md5Checksum, keepForever, lastModifyingUser(displayName))",
    ).execute()
    for v in r.get("revisions", [])[-args.limit:]:
        print(f"{v['id']}\t{v['modifiedTime']}\t{v.get('md5Checksum','')}\t"
              f"keep={v.get('keepForever','')}\t{v.get('lastModifyingUser',{}).get('displayName','')}")


def cmd_comments(args):
    svc = drive_service()
    r = svc.comments().list(
        fileId=args.file_id, pageSize=100,
        fields="comments(author(displayName), createdTime, content, resolved, quotedFileContent(value), replies(author(displayName), content))",
    ).execute()
    for c in r.get("comments", []):
        if c.get("resolved") and not args.all:
            continue
        print(f"[{c['createdTime'][:10]}] {c['author']['displayName']}"
              f"{' (risolto)' if c.get('resolved') else ''}: {c['content']}")
        for rep in c.get("replies", []):
            print(f"    ↳ {rep['author']['displayName']}: {rep.get('content','')}")


def cmd_convert(args):
    """Copia un .xlsx/.docx/.pptx in formato Google nativo, stessa cartella. L'originale resta."""
    svc = drive_service()
    m = svc.files().get(fileId=args.file_id, fields="name, mimeType, parents",
                        supportsAllDrives=True).execute()
    ext = {"sheet": "xlsx", "doc": "docx", "slides": "pptx"}
    kind = args.to or next((k for k, e in ext.items() if m["name"].lower().endswith(e)), None)
    if not kind:
        sys.exit(f"tipo non riconosciuto da {m['name']}: usa --to sheet|doc|slides")
    name = args.name or os.path.splitext(m["name"])[0]
    body = {"name": name, "mimeType": CONVERT_MIME[kind]}
    if m.get("parents"):
        body["parents"] = m["parents"]
    f = svc.files().copy(fileId=args.file_id, body=body, fields="id, webViewLink",
                         supportsAllDrives=True).execute()
    print(f["id"], f["webViewLink"])


def cmd_replace(args):
    """Carica una nuova versione di un file non Google SOLO se su Drive e' ancora quello letto
    (md5 uguale a --if-md5). Fissa la versione precedente (keepForever)."""
    svc = drive_service()
    m = svc.files().get(fileId=args.file_id, fields="md5Checksum, mimeType, headRevisionId").execute()
    if m.get("md5Checksum") != args.if_md5:
        sys.exit(f"STOP: il file su Drive e' cambiato (md5 {m.get('md5Checksum')} != {args.if_md5}). "
                 "Riscaricare e rifare la modifica sul file nuovo.")
    svc.revisions().update(fileId=args.file_id, revisionId=m["headRevisionId"],
                           body={"keepForever": True}).execute()
    media = MediaFileUpload(args.file, mimetype=m["mimeType"], resumable=True)
    f = svc.files().update(fileId=args.file_id, media_body=media,
                           fields="md5Checksum, modifiedTime").execute()
    print("caricato", f["modifiedTime"], f["md5Checksum"], "| versione precedente fissata:", m["headRevisionId"])


def main():
    p = argparse.ArgumentParser(description="Google Drive CLI locale, senza MCP")
    sub = p.add_subparsers(dest="cmd", required=True)

    inf = sub.add_parser("info", help="tipo, md5, ultima modifica, link")
    inf.add_argument("file_id")
    inf.set_defaults(func=cmd_info)

    rv = sub.add_parser("revisions", help="cronologia versioni")
    rv.add_argument("file_id")
    rv.add_argument("--limit", type=int, default=10)
    rv.set_defaults(func=cmd_revisions)

    cm = sub.add_parser("comments", help="commenti aperti (--all anche risolti)")
    cm.add_argument("file_id")
    cm.add_argument("--all", action="store_true")
    cm.set_defaults(func=cmd_comments)

    cv = sub.add_parser("convert", help="copia xlsx/docx/pptx in formato Google nativo")
    cv.add_argument("file_id")
    cv.add_argument("--to", choices=CONVERT_MIME.keys())
    cv.add_argument("--name")
    cv.set_defaults(func=cmd_convert)

    rp = sub.add_parser("replace", help="nuova versione di un file non Google, solo se md5 invariato")
    rp.add_argument("file_id")
    rp.add_argument("file")
    rp.add_argument("--if-md5", dest="if_md5", required=True)
    rp.set_defaults(func=cmd_replace)

    up = sub.add_parser("upload")
    up.add_argument("file")
    up.add_argument("--folder")
    up.add_argument("--name")
    up.add_argument("--convert", choices=CONVERT_MIME.keys())
    up.set_defaults(func=cmd_upload)

    dl = sub.add_parser("download")
    dl.add_argument("file_id")
    dl.add_argument("--out")
    dl.add_argument("--export-mime", dest="export_mime")
    dl.set_defaults(func=cmd_download)

    ls = sub.add_parser("list")
    ls.add_argument("--folder")
    ls.add_argument("--query")
    ls.add_argument("--limit", type=int, default=20)
    ls.set_defaults(func=cmd_list)

    mk = sub.add_parser("mkdir")
    mk.add_argument("name")
    mk.add_argument("--parent")
    mk.set_defaults(func=cmd_mkdir)

    rm = sub.add_parser("rm")
    rm.add_argument("file_id")
    rm.set_defaults(func=cmd_rm)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
