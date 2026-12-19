import contextlib
import io
import json
import unittest
from pathlib import Path

import logika


class Lab(unittest.TestCase):
    def invoke(self, *args):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            try:
                status = logika.main(args)
            except SystemExit as err:
                status = err.code
        return status, buf.getvalue()

    def test_key_and_every_assignment(self):
        key = json.loads(Path(__file__).with_name("klucz.json").read_text(encoding="utf-8"))
        self.assertEqual(set(key), set(logika.TASKS))
        for number, task in logika.TASKS.items():
            with self.subTest(number=number):
                rows = logika.table(task)
                self.assertEqual(len(rows), 2 ** len(task["vars"]))
                expected = key[number]
                self.assertEqual(logika.solve(rows), (expected["all"], expected["minimal"]))
                for bits in rows:
                    code, text = self.invoke(number, "--check", bits)
                    self.assertEqual(code, 0 if bits in expected["all"] else 1)
                    self.assertEqual("minimalny" in text, bits in expected["minimal"])
                self.assertEqual(self.invoke(number, "--check", "brak")[0], int(bool(expected["all"])))

    def test_semantics_independently(self):
        # Each string encodes the two truth columns from row 00 through 11
        # (or 000 through 111), written out independently of the evaluator.
        expected = {
            "1": ("1101", "1011"),
            "2": ("0111", "1110"),
            "3": ("1110", "1000"),
            "4": ("11111101", "11010101"),
            "5": ("11010101", "10101111"),
            "6": ("1101", "1101"),
        }
        for n, columns in expected.items():
            results = logika.table(logika.TASKS[n]).values()
            self.assertEqual(tuple("".join(str(int(v)) for v in col) for col in zip(*results)), columns)

    def test_languages(self):
        for n, task in logika.TASKS.items():
            for lang in ("en", "pl"):
                title, labels, premise, claim = task[lang]
                self.assertEqual(len(labels), len(task["vars"]))
                status, text = self.invoke(n, *(['--en'] if lang == 'en' else []))
                self.assertEqual(status, 0)
                for part in (title, *labels, premise, claim):
                    self.assertIn(part, text)
        self.assertIn("fewer ones", self.invoke("5", "--check", "011", "--en")[1])
        self.assertEqual(self.invoke("6", "--check", "none", "--en")[0], 0)

    def test_table_and_solution(self):
        self.assertIn("10 | 0 | 0", self.invoke("6", "--table")[1])
        self.assertIn("010, 100", self.invoke("4", "--solve")[1])
        self.assertIn("brak", self.invoke("6", "--solve")[1])
        self.assertIn("Otwarte drzwi", self.invoke()[1])

    def test_one_answer_per_command(self):
        for args in (
            ("--check", "x", "--check", "011"),
            ("--check", "011", "--check", "x"),
            ("--check", "011", "--check", "000"),
            ("--check=000", "--check=011"),
            ("--check=011", "--check", "011"),
            ("--solve", "--solve"),
            ("--table", "--table"),
            ("--en", "--en"),
        ):
            with self.subTest(args=args):
                self.assertEqual(self.invoke("5", *args)[0], 2)
        self.assertEqual(self.invoke("5", "--check=011", "--en")[0], 0)

    def test_english_results_and_ties(self):
        for number, task in logika.TASKS.items():
            for bits, pair in logika.table(task).items():
                status, _ = self.invoke("--en", number, "--check", bits)
                self.assertEqual(status, 0 if pair == (True, False) else 1)
        for bits in ("010", "100"):
            self.assertIn("minimal counterexample", self.invoke("4", "--en", "--check", bits)[1])
        self.assertEqual(self.invoke("5", "--check", "none")[0], 1)
        self.assertEqual(self.invoke("6", "--en", "--check", "none")[0], 0)

    def test_pasted_prompt_contains_only_problem_and_hint_request(self):
        readme = Path(__file__).with_name("README.md").read_text(encoding="utf-8")
        prompt = readme.split("```text\n", 1)[1].split("```", 1)[0]
        lines = self.invoke("5")[1].splitlines()
        self.assertEqual(prompt.splitlines()[:5], lines[1:-1])
        self.assertNotIn(lines[-1], prompt)
        self.assertIn("najmniejszą liczbą jedynek", prompt)
        self.assertNotIn("001", prompt)

    def test_reject_invalid_input(self):
        for bad in ("1", "001", "", "10 ", "01+1", "１２", "1 or 0", "../../x"):
            self.assertEqual(self.invoke("1", "--check", bad)[0], 2)
        for args in (("7",), ("--solve",), ("1", "--check", "01", "--table"), ("--sol",)):
            self.assertEqual(self.invoke(*args)[0], 2)
        with self.assertRaises(ValueError):
            logika.value(["execute", "A", "B"], {"A": True, "B": False})
        with self.assertRaises(ValueError):
            logika.table({"vars": "ABCDEFGHI"})
        with self.assertRaises(ValueError):
            logika.table({"vars": "AA"})


if __name__ == "__main__":
    unittest.main()
