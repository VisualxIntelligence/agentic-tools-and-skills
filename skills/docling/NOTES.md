# docling — notes

**Source:** [docling-project/docling](https://github.com/docling-project/docling) @ `8020a63` (12 December 2026), the `docling/.agents/skills/docling/` folder (the skill shipped inside the Python package). MIT, © The Docling Contributors ([LICENSE](LICENSE)). Copied 13 December 2026.

## What it does

Teaches an agent to use **Docling** to read documents it cannot read directly: PDF (born-digital or scanned), DOCX, PPTX, XLSX, HTML, Markdown, AsciiDoc, CSV, images, audio and XML, all converted into one `DoclingDocument` exported as Markdown or lossless JSON.

| Need | Route | Reference |
|---|---|---|
| Read a file once | CLI: `docling report.pdf --to md --output out/` (path or URL) | `references/cli.md` (pipelines, OCR engines, tables, scanned PDFs, passwords) |
| Convert in code, batch, tune the pipeline, transcribe audio | Python SDK (`DocumentConverter`) | `references/python-sdk.md` |
| Pull typed fields out of a document | `DocumentExtractor` (beta) | `references/extraction.md` |
| Chunk for retrieval | Chunkers and framework loaders | `references/rag.md` |
| No local ML or GPU | Remote docling-serve | `references/service-client.md` |
| Install only what you use | `docling-slim` extras | `references/slim-packaging.md` |

## When to use it

- Turning PDFs, decks and spreadsheets into Markdown for an agent, a summary or a RAG index, especially scanned PDFs and complex tables.
- Batch conversion of document archives.
- **Not for** the Claude apps' own file reading, which already handles common PDFs; use Docling when that falls short or for batches.

## Requirements

Python 3.10+, `pip install docling` (pulls ML models on first run; a GPU helps for VLM pipelines). Docling also runs as an MCP server (see the Docling docs, "MCP server") and as the docling-serve service.

## Using it

Install the skill (see [`../README.md`](../README.md#installing-a-skill)), then: "Convert these 40 PDFs to Markdown and pull out every table as CSV."

**Not tested here.** Files copied and read; Docling was not installed.

## Changes from upstream

- **Copied.** `SKILL.md` and `references/`. Unchanged.
- **Added.** The repo's `LICENSE` and this `NOTES.md`.
- **Left out.** Three internal dev skills in the repo's root `.agents/skills/`.
