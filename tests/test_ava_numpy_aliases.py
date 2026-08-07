import ast
import pathlib
import unittest


REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
AVA_FILE = REPO_ROOT / "data" / "ava.py"


class TestAVANumpyAliases(unittest.TestCase):
    def test_no_deprecated_numpy_type_aliases(self):
        tree = ast.parse(AVA_FILE.read_text())
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Attribute)
                and isinstance(node.value, ast.Name)
                and node.value.id == "np"
                and node.attr in ("int", "float")
            ):
                self.fail(
                    f"np.{node.attr} is a removed NumPy type alias; "
                    f"use built-in int/float at line {node.lineno}"
                )


if __name__ == "__main__":
    unittest.main()
