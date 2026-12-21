#!/usr/bin/env python3
"""Primijeni v2 ocjenu pitanja na bazu (Neon ili lokalno), u jednoj transakciji.

Sigurnosne mjere:
- kartice iz PROVJERI ČINJENICU registra (odjeljak 7 v2 dokumenta) se NE mijenjaju;
- spajanje čiji je cilj pod PROVJERI se ne briše dok se cilj ne ažurira;
- svaki UPDATE/DELETE ima preduslov (stari tekst pitanja) — neusklađenost ruši cijelu transakciju;
- prije DELETE provjerava se da za karticu nema review_logs zapisa (FK je CASCADE);
- FSRS polja se ne diraju; content_hash se preračunava istim algoritmom kao aplikacija;
- --dry-run radi sve u transakciji i na kraju ROLLBACK.

Upotreba:
  backend/.venv/bin/python scripts/apply_v2.py --target local --dry-run
  backend/.venv/bin/python scripts/apply_v2.py --target neon           # stvarna primjena
"""
import argparse
import hashlib
import json
import pathlib
import re
import sys

import psycopg

ROOT = pathlib.Path(__file__).resolve().parent.parent
V2_DOC = ROOT / "ocjena-pitanja-lokalna-baza-v2.md"
ENV_FILE = ROOT / "backend" / ".env"


def load_env() -> dict:
    env = {}
    for line in ENV_FILE.read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip()
    return env


def dsn_for(target: str) -> str:
    env = load_env()
    if target == "neon":
        url = env["DATABASE_URL"]
        return ("postgresql://" + url[len("postgres://"):]) if url.startswith("postgres://") else url
    return (f"host=127.0.0.1 port={env.get('POSTGRES_PORT', '5432')} "
            f"dbname={env['POSTGRES_DB']} user={env['POSTGRES_USER']} password={env['POSTGRES_PASSWORD']}")


def content_hash_of(subject: str, question: str) -> str:
    s = " ".join((subject or "").strip().lower().split())
    q = " ".join((question or "").strip().lower().split())
    return hashlib.sha256(f"{s}|{q}".encode()).hexdigest()


def clean_text(t: str) -> str:
    t = t.replace("**", "")
    return " ".join(t.split()).strip()


def parse_numbered(part: str) -> list[str]:
    items = re.split(r"(?m)^\d+\.\s+", part)
    return [clean_text(x) for x in items if x.strip()]


def parse_alt(body: str) -> tuple[str, str]:
    rest = body.split("**Kartica (v1 alternativa):**", 1)[1]
    if "**Odgovor v2 (polirano):**" in rest:
        qpart, apart = rest.split("**Odgovor v2 (polirano):**", 1)
        m = re.match(r"^(.*\?)\s*\(.*\)\s*$", " ".join(qpart.split()), re.S)
        if not m:
            raise ValueError("alt polished: question not parsed")
        return clean_text(m.group(1)), clean_text(apart)
    rest = re.split(r"\n# |# Evaluacija|\n---", rest, maxsplit=1)[0]
    t = " ".join(rest.split())
    m = re.match(r"^(.*\?)\s*\((.*)\)\s*$", t, re.S)
    if not m:
        raise ValueError(f"alt: not parsed: {t[-120:]!r}")
    return clean_text(m.group(1)), clean_text(m.group(2))


def parse_block(body: str) -> tuple[tuple[str, str], list[tuple[str, str]]]:
    """Vraća ((glavno Q,A), [(pod-kartica Q,A), ...])."""
    if "**Kartica (v1 alternativa):**" in body:
        return parse_alt(body), []
    q_blocks = re.findall(r"\*\*Pitanje v2[^*]*:\*\*\s*(.*?)(?=\*\*Odgovor v2[^*]*:\*\*)", body, re.S)
    a_blocks = re.findall(r"\*\*Odgovor v2[^*]*:\*\*\s*(.*?)(?=\*\*Pitanje v2|\*\*Kartica #|\*\*Zašto|\Z)", body, re.S)
    if not q_blocks or len(q_blocks) != len(a_blocks):
        raise ValueError(f"Pitanje/Odgovor v2 pairs: {len(q_blocks)} vs {len(a_blocks)}")
    if len(q_blocks) > 1:  # varijante A/B/C ili a/b = zasebne kartice
        pairs = [(clean_text(q), clean_text(a)) for q, a in zip(q_blocks, a_blocks)]
        qs, ans = [p[0] for p in pairs], [p[1] for p in pairs]
    else:
        qs, ans = parse_numbered(q_blocks[0]), parse_numbered(a_blocks[0])
        if len(qs) != len(ans) or not qs:
            raise ValueError(f"numbered Q/A mismatch: {len(qs)} vs {len(ans)}")
    extras = []
    for km in re.finditer(r"\*\*Kartica #\d+[a-z]?:\*\*\s*(.*)", body):
        t = " ".join(km.group(1).split())
        mm = re.match(r"^(.*\?)\s+—\s+(.*)$", t, re.S)
        if not mm:
            raise ValueError(f"Kartica #xb not parsed: {t[:120]!r}")
        extras.append((clean_text(mm.group(1)), clean_text(mm.group(2))))
    return (qs[0], ans[0]), list(zip(qs[1:], ans[1:])) + extras


def load_plan():
    v2 = V2_DOC.read_text()
    disp = {}
    for m in re.finditer(r"^\| #(\d+) \| (\w+) \| ([^|]+?) \| ([^|]+?) \|", v2, re.M):
        disp[int(m.group(1))] = (m.group(3).strip(), m.group(4).strip())
    sec5 = v2.split("## 5. Čist v2 set")[1].split("## 6.")[0]
    blocks = {}
    for m in re.finditer(r"^### #(\d+) — (.*?)\n(.*?)(?=^### #|^## |\Z)", sec5, re.M | re.S):
        blocks[int(m.group(1))] = m.group(3)
    sec7 = v2.split("## 7. Registar")[1].split("## 8.")[0]
    provjeri = {int(x) for x in re.findall(r"\*\*#(\d+)\*\*", sec7)}
    merge_target = {40: 9, 90: 88, 91: 89, 94: 59, 113: 104, 168: 204, 194: 154, 220: 212,
                    243: 254, 100: 279, 227: 279, 247: 136, 188: 140, 198: 267, 213: 183, 253: 153}

    changed = [i for i in sorted(disp)
               if disp[i][1] in ("UNAPRIJEDI OKEJ", "ISPRAVI ALTERNATIVU")
               or (disp[i][1] == "ZADRŽI" and disp[i][0] == "NIJE OKEJ")]
    updates, held_updates = [], []
    for i in sorted(changed):
        if i in provjeri:
            held_updates.append(i)
            continue
        main, extras = parse_block(blocks[i])
        updates.append({"id": i, "main": main, "extras": extras})
    deletes = [s for s, t in sorted(merge_target.items()) if t not in provjeri]
    held_deletes = [s for s, t in sorted(merge_target.items()) if t in provjeri]
    return updates, held_updates, deletes, held_deletes


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", choices=["local", "neon"], required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--report", default="")
    args = ap.parse_args()

    updates, held_updates, deletes, held_deletes = load_plan()
    n_inserts = sum(len(u["extras"]) for u in updates)
    lines = [
        f"target={args.target} dry_run={args.dry_run}",
        f"updates={len(updates)} inserts={n_inserts} deletes={len(deletes)}",
        f"held_updates(PROVJERI)={held_updates}",
        f"held_deletes(cilj pod PROVJERI)={held_deletes}",
    ]

    with psycopg.connect(dsn_for(args.target)) as conn:
        cur = conn.cursor()
        cur.execute("SELECT id, subject, question, content_hash FROM flashcards")
        db = {r[0]: {"subject": r[1], "question": r[2], "hash": r[3]} for r in cur.fetchall()}
        lines.append(f"stanje prije: {len(db)} kartica")

        # preduslov: svi ciljevi postoje
        missing = [u["id"] for u in updates if u["id"] not in db] + [d for d in deletes if d not in db]
        if missing:
            print("\n".join(lines + [f"GREŠKA: nedostaju ID-jevi {missing}"]))
            return 1

        # kolizije hash-eva za nove pod-kartice
        existing_hashes = {r["hash"] for r in db.values()}
        collisions = []
        for u in updates:
            for q, _a in u["extras"]:
                h = content_hash_of(db[u["id"]]["subject"], q)
                if h in existing_hashes:
                    collisions.append((u["id"], q[:60]))
        if collisions:
            print("\n".join(lines + [f"GREŠKA: hash kolizije {collisions}"]))
            return 1

        # ---- transakcija: UPDATE, INSERT, DELETE ----
        for u in updates:
            row = db[u["id"]]
            q, a = u["main"]
            cur.execute(
                "UPDATE flashcards SET question=%s, answers=%s::jsonb, content_hash=%s "
                "WHERE id=%s AND question=%s",
                (q, json.dumps([a], ensure_ascii=False), content_hash_of(row["subject"], q),
                 u["id"], row["question"]))
            if cur.rowcount != 1:
                conn.rollback()
                print("\n".join(lines + [f"PREUSLOV PAO kod #{u['id']} — rollback, ništa nije primijenjeno."]))
                return 1
        for u in updates:
            row = db[u["id"]]
            for q, a in u["extras"]:
                cur.execute(
                    "INSERT INTO flashcards (subject, question, answers, content_hash) VALUES (%s,%s,%s::jsonb,%s)",
                    (row["subject"], q, json.dumps([a], ensure_ascii=False),
                     content_hash_of(row["subject"], q)))
        for d in deletes:
            cur.execute("SELECT count(*) FROM review_logs WHERE card_id=%s", (d,))
            if cur.fetchone()[0] != 0:
                conn.rollback()
                print("\n".join(lines + [f"STOP: review_logs postoje za #{d} — rollback."]))
                return 1
            cur.execute("DELETE FROM flashcards WHERE id=%s AND question=%s", (d, db[d]["question"]))
            if cur.rowcount != 1:
                conn.rollback()
                print("\n".join(lines + [f"PREUSLOV PAO kod DELETE #{d} — rollback."]))
                return 1

        cur.execute("SELECT count(*) FROM flashcards")
        lines.append(f"stanje poslije (u transakciji): {cur.fetchone()[0]} kartica "
                     f"(očekivano {len(db) + n_inserts - len(deletes)})")

        if args.dry_run:
            conn.rollback()
            lines.append("DRY-RUN: rollback urađen, baza nepromijenjena.")
        else:
            conn.commit()
            lines.append("COMMIT urađen.")

    report = "\n".join(lines) + "\n"
    print(report)
    if args.report:
        pathlib.Path(args.report).write_text(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
