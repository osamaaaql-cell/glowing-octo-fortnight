from src.main import main


def test_main_prints(capfd):
    main()
    captured = capfd.readouterr()
    assert "glowing-octo-fortnight" in captured.out
