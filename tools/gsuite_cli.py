#!/bin/sh
"exec" "$HOME/.ale/venvs/gdrive/bin/python" "$0" "$@"
"""Google Sheets + Docs CLI locale (no MCP). Complemento a gdrive_cli.py, che resta
il canale per file/cartelle (list/upload/download/mkdir/rm).

Stesse credenziali: ~/.config/mcp-gdrive/token.json (scope drive+spreadsheets+documents).
Venv: ~/.ale/venvs/gdrive/bin/python
"""
import os
import sys
import json
import csv
import io
import argparse

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

TOKEN_PATH = os.path.expanduser("~/.config/mcp-gdrive/token.json")
KEYS_PATH = os.path.expanduser("~/.config/mcp-gdrive/gcp-oauth.keys.json")

SCOPES = [
    "https://www.googleapis.com/auth/drive",
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/documents",
]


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


def sheets_service():
    return build("sheets", "v4", credentials=get_creds(), cache_discovery=False)


def docs_service():
    return build("docs", "v1", credentials=get_creds(), cache_discovery=False)


def read_values_arg(args):
    """Valori in ingresso: --tsv PATH|- oppure --json '[[..],[..]]' oppure --value X."""
    if args.json:
        return json.loads(args.json)
    if args.value is not None:
        return [[args.value]]
    if args.tsv:
        text = sys.stdin.read() if args.tsv == "-" else open(args.tsv).read()
        rows = list(csv.reader(io.StringIO(text), delimiter="\t"))
        return [r for r in rows if r]
    raise SystemExit("serve --tsv, --json o --value")


# ---------- SHEETS ----------

def cmd_sheet_tabs(args):
    meta = sheets_service().spreadsheets().get(
        spreadsheetId=args.sheet_id, fields="properties/title,sheets/properties"
    ).execute()
    print("#", meta["properties"]["title"])
    for s in meta["sheets"]:
        p = s["properties"]
        g = p.get("gridProperties", {})
        print(f"{p['sheetId']}\t{p['title']}\t{g.get('rowCount','?')}x{g.get('columnCount','?')}")


def cmd_sheet_read(args):
    rng = args.range or args.tab
    res = sheets_service().spreadsheets().values().get(
        spreadsheetId=args.sheet_id,
        range=rng,
        valueRenderOption="UNFORMATTED_VALUE" if args.raw else "FORMATTED_VALUE",
    ).execute()
    rows = res.get("values", [])
    if args.format == "json":
        print(json.dumps(rows, ensure_ascii=False, indent=1))
    else:
        w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
        for r in rows:
            w.writerow(r)


def cmd_sheet_formulas(args):
    res = sheets_service().spreadsheets().values().get(
        spreadsheetId=args.sheet_id, range=args.range or args.tab,
        valueRenderOption="FORMULA",
    ).execute()
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    for r in res.get("values", []):
        w.writerow(r)


def cmd_sheet_write(args):
    values = read_values_arg(args)
    res = sheets_service().spreadsheets().values().update(
        spreadsheetId=args.sheet_id, range=args.range,
        valueInputOption="USER_ENTERED" if not args.literal else "RAW",
        body={"values": values},
    ).execute()
    print("updated", res.get("updatedRange"), res.get("updatedCells"), "celle")


def cmd_sheet_append(args):
    values = read_values_arg(args)
    res = sheets_service().spreadsheets().values().append(
        spreadsheetId=args.sheet_id, range=args.range,
        valueInputOption="USER_ENTERED" if not args.literal else "RAW",
        insertDataOption="INSERT_ROWS",
        body={"values": values},
    ).execute()
    print("appended", res.get("updates", {}).get("updatedRange"))


def cmd_sheet_clear(args):
    res = sheets_service().spreadsheets().values().clear(
        spreadsheetId=args.sheet_id, range=args.range, body={}
    ).execute()
    print("cleared", res.get("clearedRange"))


def cmd_sheet_addtab(args):
    res = sheets_service().spreadsheets().batchUpdate(
        spreadsheetId=args.sheet_id,
        body={"requests": [{"addSheet": {"properties": {"title": args.title}}}]},
    ).execute()
    p = res["replies"][0]["addSheet"]["properties"]
    print(p["sheetId"], p["title"])


def cmd_sheet_create(args):
    body = {"properties": {"title": args.title}}
    res = sheets_service().spreadsheets().create(
        body=body, fields="spreadsheetId,spreadsheetUrl"
    ).execute()
    if args.folder:
        drive = build("drive", "v3", credentials=get_creds(), cache_discovery=False)
        f = drive.files().get(fileId=res["spreadsheetId"], fields="parents").execute()
        drive.files().update(
            fileId=res["spreadsheetId"], addParents=args.folder,
            removeParents=",".join(f.get("parents", [])), fields="id",
        ).execute()
    print(res["spreadsheetId"], res["spreadsheetUrl"])


# ---------- DOCS ----------

def _doc_text(doc):
    out = []
    for el in doc.get("body", {}).get("content", []):
        para = el.get("paragraph")
        if para:
            style = para.get("paragraphStyle", {}).get("namedStyleType", "")
            text = "".join(
                r.get("textRun", {}).get("content", "") for r in para.get("elements", [])
            )
            if style.startswith("HEADING_"):
                lvl = int(style.split("_")[1])
                text = "#" * lvl + " " + text.lstrip()
            out.append(text)
        table = el.get("table")
        if table:
            for row in table.get("tableRows", []):
                cells = []
                for cell in row.get("tableCells", []):
                    cells.append(_doc_text(cell).strip().replace("\n", " "))
                out.append("| " + " | ".join(cells) + " |\n")
    return "".join(out)


def cmd_doc_read(args):
    doc = docs_service().documents().get(documentId=args.doc_id).execute()
    if args.format == "json":
        print(json.dumps(doc, ensure_ascii=False, indent=1))
    else:
        print(f"# {doc.get('title','')}\n" if args.title else "", end="")
        print(_doc_text(doc), end="")


def _end_index(doc):
    content = doc["body"]["content"]
    return content[-1].get("endIndex", 1) - 1


def cmd_doc_append(args):
    svc = docs_service()
    doc = svc.documents().get(documentId=args.doc_id).execute()
    text = sys.stdin.read() if args.text == "-" else args.text
    svc.documents().batchUpdate(
        documentId=args.doc_id,
        body={"requests": [{"insertText": {
            "location": {"index": _end_index(doc)}, "text": text}}]},
    ).execute()
    print("appended", len(text), "char")


def cmd_doc_insert(args):
    text = sys.stdin.read() if args.text == "-" else args.text
    docs_service().documents().batchUpdate(
        documentId=args.doc_id,
        body={"requests": [{"insertText": {"location": {"index": args.index}, "text": text}}]},
    ).execute()
    print("inserted at", args.index)


def cmd_doc_replace(args):
    res = docs_service().documents().batchUpdate(
        documentId=args.doc_id,
        body={"requests": [{"replaceAllText": {
            "containsText": {"text": args.find, "matchCase": not args.ignore_case},
            "replaceText": args.replace}}]},
    ).execute()
    n = res["replies"][0]["replaceAllText"].get("occurrencesChanged", 0)
    print("replaced", n)


def cmd_doc_clear(args):
    svc = docs_service()
    doc = svc.documents().get(documentId=args.doc_id).execute()
    end = _end_index(doc)
    if end <= 1:
        print("gia' vuoto")
        return
    svc.documents().batchUpdate(
        documentId=args.doc_id,
        body={"requests": [{"deleteContentRange": {
            "range": {"startIndex": 1, "endIndex": end}}}]},
    ).execute()
    print("cleared 1..", end)


def cmd_doc_create(args):
    svc = docs_service()
    doc = svc.documents().create(body={"title": args.title}).execute()
    doc_id = doc["documentId"]
    if args.text:
        text = sys.stdin.read() if args.text == "-" else args.text
        svc.documents().batchUpdate(
            documentId=doc_id,
            body={"requests": [{"insertText": {"location": {"index": 1}, "text": text}}]},
        ).execute()
    if args.folder:
        drive = build("drive", "v3", credentials=get_creds(), cache_discovery=False)
        f = drive.files().get(fileId=doc_id, fields="parents").execute()
        drive.files().update(
            fileId=doc_id, addParents=args.folder,
            removeParents=",".join(f.get("parents", [])), fields="id",
        ).execute()
    print(doc_id, f"https://docs.google.com/document/d/{doc_id}/edit")


def main():
    p = argparse.ArgumentParser(description="Google Sheets/Docs CLI locale, senza MCP")
    sub = p.add_subparsers(dest="cmd", required=True)

    sh = sub.add_parser("sheet").add_subparsers(dest="sub", required=True)

    t = sh.add_parser("tabs"); t.add_argument("sheet_id"); t.set_defaults(func=cmd_sheet_tabs)

    r = sh.add_parser("read")
    r.add_argument("sheet_id")
    r.add_argument("--range")
    r.add_argument("--tab", default="A1:ZZ2000")
    r.add_argument("--format", choices=["tsv", "json"], default="tsv")
    r.add_argument("--raw", action="store_true", help="valori non formattati (numeri grezzi)")
    r.set_defaults(func=cmd_sheet_read)

    fm = sh.add_parser("formulas")
    fm.add_argument("sheet_id"); fm.add_argument("--range"); fm.add_argument("--tab", default="A1:ZZ2000")
    fm.set_defaults(func=cmd_sheet_formulas)

    for name, fn in (("write", cmd_sheet_write), ("append", cmd_sheet_append)):
        w = sh.add_parser(name)
        w.add_argument("sheet_id")
        w.add_argument("--range", required=True)
        w.add_argument("--tsv"); w.add_argument("--json"); w.add_argument("--value")
        w.add_argument("--literal", action="store_true", help="RAW: non interpreta formule/date")
        w.set_defaults(func=fn)

    c = sh.add_parser("clear"); c.add_argument("sheet_id"); c.add_argument("--range", required=True)
    c.set_defaults(func=cmd_sheet_clear)

    a = sh.add_parser("addtab"); a.add_argument("sheet_id"); a.add_argument("title")
    a.set_defaults(func=cmd_sheet_addtab)

    sc = sh.add_parser("create"); sc.add_argument("title"); sc.add_argument("--folder")
    sc.set_defaults(func=cmd_sheet_create)

    dc = sub.add_parser("doc").add_subparsers(dest="sub", required=True)

    dr = dc.add_parser("read")
    dr.add_argument("doc_id")
    dr.add_argument("--format", choices=["text", "json"], default="text")
    dr.add_argument("--title", action="store_true")
    dr.set_defaults(func=cmd_doc_read)

    da = dc.add_parser("append"); da.add_argument("doc_id"); da.add_argument("text")
    da.set_defaults(func=cmd_doc_append)

    di = dc.add_parser("insert"); di.add_argument("doc_id"); di.add_argument("index", type=int)
    di.add_argument("text"); di.set_defaults(func=cmd_doc_insert)

    dp = dc.add_parser("replace"); dp.add_argument("doc_id"); dp.add_argument("find")
    dp.add_argument("replace"); dp.add_argument("--ignore-case", action="store_true")
    dp.set_defaults(func=cmd_doc_replace)

    dl = dc.add_parser("clear"); dl.add_argument("doc_id"); dl.set_defaults(func=cmd_doc_clear)

    dn = dc.add_parser("create"); dn.add_argument("title"); dn.add_argument("--text")
    dn.add_argument("--folder"); dn.set_defaults(func=cmd_doc_create)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
