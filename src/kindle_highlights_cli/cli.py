#!/usr/bin/env python3

"""
CLI tool to convert Kindle My Clippings.txt to Markdown, Anki, or Obsidian.
"""

from pathlib import Path
import click
from pydantic import BaseModel
from typing import List, Optional, Dict
import re


class Highlight(BaseModel):
    book: str
    content: str
    location: Optional[str] = None
    page: Optional[str] = None
    date: Optional[str] = None
    type: str  # "Highlight" or "Note"


def parse_clippings(file_path: str) -> List[Highlight]:
    """Parse My Clippings.txt into a list of Highlight objects."""
    with open(file_path, "r", encoding="utf-8-sig") as file:
        content = file.read()
    
    # Split into entries (Kindle uses "==========" as separator)
    entries = content.split("==========")
    highlights = []
    
    for entry in entries:
        entry = entry.strip()
        if not entry:
            continue
        
        # Parse book, metadata, and content
        lines = entry.split("\n")
        if len(lines) < 3:
            continue
        
        book = lines[0].strip()
        metadata = lines[1].strip()
        content = "\n".join(lines[3:]).strip()
        
        # Extract metadata (simplified pattern, accounting for leading "- ")
        metadata_pattern = r"- (Your|Added a) (Highlight|Note)( on Page (\d+))?( on Location (\d+(-\d+)?))? \| Added on (.+)"
        match = re.match(metadata_pattern, metadata)
        if not match:
            continue
        
        highlight_type = match.group(2)
        page = match.group(4) if match.group(4) else None
        location = match.group(6) if match.group(6) else None
        date = match.group(8)
        
        highlights.append(
            Highlight(
                book=book,
                content=content,
                location=location,
                page=page,
                date=date,
                type=highlight_type,
            )
        )
    
    return highlights


def export_to_markdown(highlights: List[Highlight], output_dir: str) -> None:
    """Export highlights to Markdown files (one per book)."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    books = {highlight.book: [] for highlight in highlights}
    for highlight in highlights:
        books[highlight.book].append(highlight)
    
    for book, book_highlights in books.items():
        # Sanitize book name for filename
        sanitized_book = re.sub(r"[^a-zA-Z0-9\s]", "", book).replace(" ", "_")
        file_path = output_path / f"{sanitized_book}.md"
        
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(f"# {book}\n\n")
            for highlight in book_highlights:
                file.write(f"## {highlight.type}\n")
                if highlight.page:
                    file.write(f"**Page:** {highlight.page}\n")
                if highlight.location:
                    file.write(f"**Location:** {highlight.location}\n")
                if highlight.date:
                    file.write(f"**Date:** {highlight.date}\n")
                file.write(f"\n{highlight.content}\n\n---\n\n")


def export_to_anki(highlights: List[Highlight], output_file: str) -> None:
    """Export highlights to Anki import format."""
    with open(output_file, "w", encoding="utf-8") as file:
        for highlight in highlights:
            # Anki format: "Front;Back"
            front = f"{highlight.book} - {highlight.type}"
            back = highlight.content
            if highlight.page:
                back += f"\n\nPage: {highlight.page}"
            if highlight.location:
                back += f"\nLocation: {highlight.location}"
            file.write(f"{front};{back}\n")


def main():
    """Entry point for the CLI."""
    cli()


@click.group()
def cli():
    """Convert Kindle My Clippings.txt to structured formats."""
    pass


@cli.command()
@click.option("--input", type=click.Path(exists=True), required=True, help="Path to My Clippings.txt")
@click.option("--output", type=click.Choice(["markdown", "anki", "obsidian"]), required=True, help="Output format")
@click.option("--output-dir", type=click.Path(), default="output", help="Output directory (for Markdown/Obsidian)")
@click.option("--output-file", type=click.Path(), default="anki_import.txt", help="Output file (for Anki)")
def convert(input: str, output: str, output_dir: str, output_file: str):
    """Convert My Clippings.txt to the specified format."""
    click.echo(f"Parsing {input}...")
    highlights = parse_clippings(input)
    click.echo(f"Parsed {len(highlights)} highlights")
    
    if output == "markdown":
        click.echo(f"Exporting to Markdown in {output_dir}...")
        export_to_markdown(highlights, output_dir)
    elif output == "anki":
        click.echo(f"Exporting to Anki import file: {output_file}...")
        export_to_anki(highlights, output_file)
    elif output == "obsidian":
        click.echo(f"Exporting to Obsidian in {output_dir}...")
        export_to_markdown(highlights, output_dir)
    
    click.echo("Done!")


if __name__ == "__main__":
    main()