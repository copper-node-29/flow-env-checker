from env_checker.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_665770():
    raw = [" beacon ", "delta\n", "  ", "cache"]
    assert process_data(raw) == ["beacon", "delta", "cache"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
