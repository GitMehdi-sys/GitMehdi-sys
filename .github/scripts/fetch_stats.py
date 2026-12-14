"""Fetch both profile stats cards before publishing either of them."""

from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree

BASE_URL = (
    "https://github-readme-stats.vercel.app/api?username=GitMehdi-sys"
    "&show_icons=true&count_private=true&include_all_commits=true"
    "&hide_rank=true&hide_border=true"
)
THEMES = {
    "dark": "title_color=22D3EE&icon_color=A78BFA&text_color=94A3B8&bg_color=0A101F",
    "light": "title_color=0891B2&icon_color=7C3AED&text_color=0F172A&bg_color=FFFFFF",
}


def fetch_card(colors):
    with urlopen(f"{BASE_URL}&{colors}&card_width=500", timeout=30) as response:
        data = response.read()

    # The provider also returns HTTP 200 for error cards.
    svg = ElementTree.fromstring(data)
    commits = svg.findtext(".//*[@data-testid='commits']", default="")
    if svg.tag != "{http://www.w3.org/2000/svg}svg" or not commits.strip()[:1].isdigit():
        raise ValueError("Invalid GitHub stats card. Keeping the previous cards.")
    return data


if __name__ == "__main__":
    cards = {theme: fetch_card(colors) for theme, colors in THEMES.items()}
    output = Path("out")
    output.mkdir(exist_ok=True)
    for theme, card in cards.items():
        (output / f"stats-{theme}.svg").write_bytes(card)
