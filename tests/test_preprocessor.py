from src.preprocess.preprocessor import Preprocessor


def test_clean_lowercase():
    p = Preprocessor()
    s = "This Is A TEST"
    assert p.clean_text(s) == "this is a test"


def test_remove_url_email():
    p = Preprocessor()
    s = "Visit https://example.com or email me@test.com"
    out = p.clean_text(s)
    assert 'http' not in out and '@' not in out
