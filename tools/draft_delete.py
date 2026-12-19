#!/usr/bin/env python3
"""Cancella una bozza da INBOX.Drafts (Aruba, IMAP). Gira su Filip.

himalaya `message delete` e' rotto su Aruba ("nonexistent namespace"): qui imaplib diretto,
UID STORE +FLAGS \\Deleted + UID EXPUNGE. Tocca solo la cartella Drafts.

Uso: draft_delete.py <UID> [<UID> ...] [--account personale|info|pec]
L'UID e' l'ID di `himalaya envelope list --folder INBOX.Drafts`.
"""
import argparse
import subprocess
import email
import email.header
import imaplib
import os
import re
import sys

CONFIG = os.path.expanduser("~/.config/himalaya/config.toml")
FOLDER = "INBOX.Drafts"
DRAFTS = {"pec": "INBOX.Bozze"}  # cartella bozze per casella


def account_cfg(name):
    text = open(CONFIG).read()
    m = re.search(r"\[accounts\.%s\](.*?)(?=\n\[|\Z)" % re.escape(name), text, re.S)
    if not m:
        sys.exit(f"account {name} non trovato in {CONFIG}")
    block = m.group(1)
    get = lambda k: re.search(r'^%s\s*=\s*"?([^"\n]*)"?' % re.escape(k), block, re.M).group(1)
    if re.search(r'^backend\.auth\.raw\s*=', block, re.M):
        pw = get("backend.auth.raw")
    else:  # pec: password letta da .env con backend.auth.cmd (13/11/2026)
        cmd = re.search(r'^backend\.auth\.cmd\s*=\s*"(.*)"\s*$', block, re.M).group(1)
        pw = subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout.strip()
    return get("backend.host"), int(get("backend.port")), get("backend.login"), pw


def decode(h):
    return str(email.header.make_header(email.header.decode_header(h or "")))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("uids", nargs="+")
    ap.add_argument("--account", default="personale")
    a = ap.parse_args()

    host, port, login, pw = account_cfg(a.account)
    M = imaplib.IMAP4_SSL(host, port)
    M.login(login, pw)
    FOLDER = DRAFTS.get(a.account, "INBOX.Drafts")
    M.select(FOLDER)
    for uid in a.uids:
        typ, data = M.uid("FETCH", uid, "(BODY.PEEK[HEADER.FIELDS (SUBJECT TO DATE)])")
        if typ != "OK" or not data or data[0] is None:
            print(f"SKIP {uid}: non trovata in {FOLDER}")
            continue
        msg = email.message_from_bytes(data[0][1])
        M.uid("STORE", uid, "+FLAGS", r"(\Deleted)")
        print(f"DELETED {uid}: {decode(msg['Subject'])} | To: {decode(msg['To'])} | {msg['Date']}")
    if b"UIDPLUS" in M.capabilities or "UIDPLUS" in M.capabilities:
        M.uid("EXPUNGE", ",".join(a.uids))
    else:
        M.expunge()
    M.logout()


if __name__ == "__main__":
    main()
