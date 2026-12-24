"""Tests for the parallel case-study runner."""

from scripts import run_all_case_studies as runner


def test_runner_isolates_worker_exceptions(capsys):
    original_scripts = runner.SCRIPTS
    try:
        runner.SCRIPTS = ["invalid\x00name.py"]
        exit_code = runner.main()
    finally:
        runner.SCRIPTS = original_scripts

    output = capsys.readouterr().out
    assert exit_code == 1
    assert "Execution summary" in output
    assert "0/1 succeeded" in output
    assert "Diagnostic:" in output
    assert "embedded null byte" in output
