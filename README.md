# AI Newsletter Curator: RSS Newsletter Generator Sketch

A Python sketch: hand technology stories to a language model acting as editor, then save an HTML email draft with the selected items.

Write-up with honest limits: https://muhammadrauf.com/ai-newsletter-curator-rss-email-draft/

## Honest scope first

This is a layout and prompt sketch, not a working curator yet. The three module shape is useful. Real feed reading, validation, attribution, and email rendering need building before any issue is sent.

- The RSS reader never reads a feed. It imports the feed parsing library, prints a fetching message, ignores every feed address, and returns six invented articles with example links. Nothing in the console, HTML, or original README labelled them as sample data.
- The command line hardcodes three feeds, although the original plan promised five. Feeds cannot be configured without editing source. There is no date, author, source name, canonical link, deduplication, recency filter, or past issue memory.
- Even in the intended design, only feed summaries reach the editor. Full article text is never fetched, so blurbs can claim more than the summary supports.
- The model client is constructed before the key check, so construction can raise before the labelled mock reply runs. The mock ignores the requested limit and returns one item with no link.
- Every article is pasted into one unbounded prompt to a hardcoded old model, with no article cap, token count, cost estimate, timeout, or retry. Feed text is untrusted prompt input and is not fenced as data.
- The JSON reply is trusted without schema validation. Item types, count, title match, and link membership in the input are never checked, so altered or invented links can reach the draft and malformed items can crash the generator.
- Voice mimicry borrows a named publication style in one prompt. There is no own voice reference, past issue examples, attribution, source, or date in the output, and no human approval step.
- Model failure returns an empty list, the main function prints failure and exits as success, so a scheduler cannot tell a missed issue from a published one. Empty input and zero or negative limits are not rejected.
- HTML is built by unescaped string insertion, so markup or dangerous link schemes in feed or model text pass through. Styles live in a head style block that many email clients strip, despite the original inline styled claim. There is no plain text alternative, preheader, unsubscribe footer, issue date, or archive. Output always overwrites the same file.
- The HTML library in requirements is never imported, the test runner is missing from requirements, and dependencies are unpinned. The single test checks one happy path only.
- The requirements document contains a backdating commit strategy. It was not followed: dates in the release and changelog are labelled honestly.

## What is in the code

- RSS reader: currently returns six invented sample articles, feed addresses ignored.
- AI editor: one prompt selects and rewrites stories, JSON reply, labelled mock without a key.
- HTML generator: command line entry point, simple template, one output file.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Newsletter-Curator.git
cd AI-Newsletter-Curator
pip install -r requirements.txt
python -m src.html_generator --limit 3
```

## Configuration

Environment variable names referenced by the code:

- `OPENAI_API_KEY`

Use placeholders only in documentation, never a real secret or key. Do not send the generated file until real feeds, validation, attribution, and email rendering exist.

## Testing

The test checks that one title, blurb, and link appear in generated HTML. Before real use, add tests for feed parsing failures, duplicates, stale stories, escaping, dangerous links, invented model links, empty input, and fallback behaviour. Pytest must be added to requirements first.

Feeds, dependencies, and the model were not run in the 27 December 2026 check. This README is based on a static trace of the committed source.

## Build order

1. Read real feeds with per feed failure isolation, source, author, date, canonical link, deduplication, and issue window. Label sample mode in the output.
2. Editorial rules, past issue memory, selection reasons, rejected list, article and token caps with cost estimate.
3. Validate model replies: schema, types, count, link membership, supported claims. Fence feed text as untrusted data.
4. Own voice from past issues, attribution in every item, human approval before sending.
5. Proper email HTML: escaping, safe links, inline styles, plain text, preheader, footer, dated archive, client rendering checks.
6. Loud failure with failure exit codes, pinned dependencies, real tests.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Sample data must always be labelled as sample.

## License

MIT, see [LICENSE](LICENSE).
