import pytest

from crawl4ai.markdown_generation_strategy import DefaultMarkdownGenerator


@pytest.mark.parametrize(
    ("attribute", "first"),
    [(" start", 1), (' start=""', 1), (' start="x"', 1), (' start="4"', 4), ("", 1)],
)
def test_list_start_preserves_document(attribute, first):
    html = f"<h1>Agenda</h1><ol{attribute}><li>Call to order</li><li>Minutes</li></ol><p>Adjourned.</p>"
    markdown = DefaultMarkdownGenerator().generate_markdown(html).raw_markdown
    assert [line.strip() for line in markdown.splitlines() if line.strip()] == [
        "# Agenda",
        f"{first}. Call to order",
        f"{first + 1}. Minutes",
        "Adjourned.",
    ]
