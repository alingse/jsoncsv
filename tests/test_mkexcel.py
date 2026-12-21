# author@alingse
# 2020.03.10

import unittest

from click.testing import CliRunner

from jsoncsv.main import mkexcel


class Testmkexcel(unittest.TestCase):
    def test_mkexcel_csv(self):
        runner = CliRunner()
        args = ["fixture/files/expand.0.json", "fixture/files/tmp.expand.0.csv"]
        result = runner.invoke(mkexcel, args=args)
        assert result.exit_code == 0

    def test_header_order(self):
        data = (
            '{"english": "Hello", "chinese": "你好"}\n'
            '{"chinese": "再见", "english": "Bye", "audio": "bye.wav"}\n'
        )
        runner = CliRunner()
        result = runner.invoke(mkexcel, input=data)
        self.assertEqual(result.exit_code, 0)
        self.assertEqual(
            result.output.splitlines(),
            ["english,chinese,audio", "Hello,你好,", "Bye,再见,bye.wav"],
        )

        sorted_result = runner.invoke(mkexcel, ["--sort"], input=data)
        self.assertEqual(sorted_result.exit_code, 0)
        self.assertEqual(
            sorted_result.output.splitlines(),
            ["audio,chinese,english", ",你好,Hello", "bye.wav,再见,Bye"],
        )

    def test_mkexcel_xls(self):
        runner = CliRunner()
        args = ["-t", "xls", "fixture/files/expand.0.json", "fixture/files/tmp.expand.0.xls"]
        result = runner.invoke(mkexcel, args=args)
        assert result.exit_code == 0

    def test_mkexcel_with_error(self):
        runner = CliRunner()
        args = ["-t", "xlsx", "fixture/files/expand.0.json", "fixture/files/tmp.expand.0.xls"]
        result = runner.invoke(mkexcel, args=args)
        assert result.exit_code == 2
