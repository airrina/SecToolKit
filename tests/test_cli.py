import pytest
from sectoolkit.cli import main

def test_version_flag(capsys):
    with pytest.raises(SystemExit) as e:
        main(["--version"])
    assert e.value.code == 0
    captured = capsys.readouterr()
    assert "sectoolkit 0.1.0" in captured.out


def test_help_flag(capsys):
    with pytest.raises(SystemExit) as e:
        main(["--help"])
    assert e.value.code == 0
    captured = capsys.readouterr()
    assert "usage: sectoolkit" in captured.out


def test_wrong_command(capsys):
    with pytest.raises(SystemExit) as e:
        main(["--blabla"])
    assert e.value.code != 0
    captured = capsys.readouterr()
    assert "error: unrecognized arguments: --blabla" in captured.err


def test_no_arguments(capsys):
    main([])
    captured = capsys.readouterr()
    assert "usage: sectoolkit" in captured.out


def test_http_command(capsys):
    main(["http", "--target", "http://example.com"])
    captured = capsys.readouterr()
    assert "http://example.com" in captured.out