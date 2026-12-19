"""Offline truth tables. Inputs are bit strings, never executable formulas."""

import argparse
import itertools
import json
from pathlib import Path

TASKS = json.loads(Path(__file__).with_name("zadania.json").read_text(encoding="utf-8"))


def value(expr, env):
    if isinstance(expr, str):
        return env[expr]
    op, *args = expr
    if op == "not" and len(args) == 1:
        return not value(args[0], env)
    if len(args) != 2:
        raise ValueError("arity")
    a, b = (value(x, env) for x in args)
    if op == "and":
        return a and b
    if op == "or":
        return a or b
    if op == "if":
        return not a or b
    raise ValueError("operator")


def table(task):
    names = task["vars"]
    if not 1 <= len(names) <= 8 or len(set(names)) != len(names):
        raise ValueError("variables")
    rows = {}
    for digits in itertools.product("01", repeat=len(names)):
        env = dict(zip(names, (d == "1" for d in digits)))
        rows["".join(digits)] = value(task["premise"], env), value(task["claim"], env)
    return rows


def solve(rows):
    hits = [bits for bits, pair in rows.items() if pair == (True, False)]
    size = min((bits.count("1") for bits in hits), default=None)
    return hits, [bits for bits in hits if bits.count("1") == size]


def main(argv=None):
    p = argparse.ArgumentParser(allow_abbrev=False, description="Logika / Logic")
    p.add_argument("--en", action="count", default=0, help="English")
    p.add_argument("id", choices=list(TASKS), nargs="?")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--check", action="append", metavar="BITS", help="np. 010, brak / e.g. 010, none")
    mode.add_argument("--table", action="count", default=0, help="Tabela / Truth table")
    mode.add_argument("--solve", action="count", default=0, help="Rozwiązanie / Solution")
    args = p.parse_args(argv)
    lang = "en" if args.en else "pl"

    def t(pl, en):
        return en if args.en else pl

    if max(args.en, args.table, args.solve, len(args.check or [])) > 1:
        p.error(t("Każdą opcję podaj tylko raz.", "Use each option at most once."))

    if args.id is None:
        if args.check is not None or args.table or args.solve:
            p.error(t("Podaj numer zadania.", "Provide a task number."))
        for key, task in TASKS.items():
            print(key, task[lang][0])
        return 0

    task = TASKS[args.id]
    title, labels, premise, claim = task[lang]
    names = task["vars"]
    print(title)
    for name, label in zip(names, labels):
        print(name, "=", label)
    print(t("Przesłanka:", "Premise:"), premise)
    print(t("Wniosek:", "Conclusion:"), claim)
    rows = table(task)
    hits, best = solve(rows)
    if args.table:
        print(names, t("| przesłanka | wniosek", "| premise | conclusion"))
        for bits, (a, b) in rows.items():
            print(bits, "|", int(a), "|", int(b))
    elif args.solve:
        print(t("Kontrprzykłady:", "Counterexamples:"), ", ".join(hits) or t("brak", "none"))
        if best:
            print(t("Najmniej jedynek:", "Fewest ones:"), ", ".join(best))
    elif args.check is not None:
        bits = args.check[0]
        if bits in ("brak", "none"):
            if not hits:
                print(t("Tak. Wniosek wynika z przesłanki.", "Correct. The conclusion follows."))
                return 0
            print(t("Istnieje kontrprzykład. Sprawdź wiersze z fałszywym wnioskiem.",
                    "A counterexample exists. Check rows with a false conclusion."))
            return 1
        if bits not in rows:
            p.error(t("Wpisz zera i jedynki w kolejności ", "Use zeros and ones in order ") + names)
        a, b = rows[bits]
        if not a:
            print(t("Przesłanka jest fałszywa. Musi być prawdziwa.", "The premise is false. It must be true."))
            return 1
        if b:
            print(t("Wniosek nadal jest prawdziwy.", "The conclusion is still true."))
            return 1
        if bits in best:
            print(t("Tak. To minimalny kontrprzykład.", "Correct. This is a minimal counterexample."))
        else:
            print(t("Tak. Istnieje też kontrprzykład z mniejszą liczbą jedynek.",
                    "Correct. There is also a counterexample with fewer ones."))
    else:
        print(t("Czy wniosek wynika z przesłanki? Podaj kontrprzykład lub wpisz brak.",
                "Does the conclusion follow? Give a counterexample or enter none."))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
