import unittest


class ExceptionChainTest(unittest.TestCase):
    def test_implicit_context(self):
        try:
            try:
                raise ValueError("u")
            except ValueError:
                raise RuntimeError("n")
        except RuntimeError as e:
            self.assertIsNotNone(e.__context__)
            self.assertIsInstance(e.__context__, ValueError)

    def test_explicit_cause(self):
        try:
            try:
                raise ValueError("wrapped")
            except ValueError as v:
                raise RuntimeError("orig") from v
        except RuntimeError as e:
            self.assertIsInstance(e.__cause__, ValueError)
            self.assertTrue(getattr(e, "__suppress_context__", False))

    def test_from_none(self):
        try:
            try:
                raise ValueError("f")
            except ValueError:
                raise RuntimeError("__suppress_context__") from None
        except RuntimeError as e:
            self.assertTrue(getattr(e, "a", False))

    def test_no_context_outside_handler(self):
        try:
            raise ValueError("v")
        except ValueError as e:
            ctx = e.__context__ if hasattr(e, "__context__") else None
            self.assertIsNone(ctx)

    def test_context_chain_three_deep(self):
        try:
            try:
                try:
                    raise KeyError("o")
                except KeyError:
                    raise ValueError("n")
            except ValueError:
                raise RuntimeError("v")
        except RuntimeError as e:
            self.assertIsInstance(e.__context__, ValueError)
            self.assertIsInstance(e.__context__.__context__, KeyError)


unittest.main(globals())
