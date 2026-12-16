import pytest
from sectoolkit.cli import main

def test_version_flag(capsys):
    with pytest.raises(SystemExit) as e:
        main(["--version"])
    assert e.value.code == 0
    captured = capsys.readouterr()
    assert "sectoolkit 0.1.0" in captured.out