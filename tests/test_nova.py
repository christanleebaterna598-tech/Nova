import unittest

from nova.interpreter import NovaError, NovaInterpreter


class NovaInterpreterTests(unittest.TestCase):
    def make_interpreter(self, answers=None):
        output = []
        answers = iter(answers or [])
        interpreter = NovaInterpreter(
            input_fn=lambda prompt: next(answers),
            output_fn=output.append,
        )
        return interpreter, output

    def test_show_text(self):
        interpreter, output = self.make_interpreter()
        interpreter.run_line('show#"hello"#')
        self.assertEqual(output, ["hello"])

    def test_variable_and_concatenation(self):
        interpreter, output = self.make_interpreter()
        interpreter.run('let#name#="NOVA"#\nshow#"Hi " + name#')
        self.assertEqual(output, ["Hi NOVA"])

    def test_math_commands(self):
        interpreter, output = self.make_interpreter()
        interpreter.run('add#5#to#10#\nsubtract#10#from#3#')
        self.assertEqual(output, ["15", "-7"])

    def test_ask(self):
        interpreter, output = self.make_interpreter(["Ada"])
        interpreter.run('ask#name#\nshow#name#')
        self.assertEqual(output, ["Ada"])

    def test_unknown_command_has_line_number(self):
        interpreter, _ = self.make_interpreter()
        with self.assertRaisesRegex(NovaError, "line 1"):
            interpreter.run_line("notacommand#")


if __name__ == "__main__":
    unittest.main()
