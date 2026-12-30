"""Keep the original RSS URL working without a chronological homepage listing."""
from pathlib import Path

root = Path("_site")
source = root / "research" / "index.xml"
destination = root / "index.xml"
if source.exists():
    feed = source.read_bytes()
    # A second URL for the same feed, preserving the canonical home URL and
    # the original subscription address for existing subscribers.
    feed = feed.replace(b'<link>https://spazznolo.github.io/research/</link>',
                        b'<link>https://spazznolo.github.io/</link>', 1)
    feed = feed.replace(b'href="https://spazznolo.github.io/research/index.xml"',
                        b'href="https://spazznolo.github.io/index.xml"', 1)
    destination.write_bytes(feed)
