import pytest
from src.html_generator import generate_html

def test_html_generator():
    data = [{"title": "Test", "link": "http://test", "blurb": "Blurb text"}]
    html = generate_html(data)
    assert "Test" in html
    assert "Blurb text" in html
    assert "http://test" in html
