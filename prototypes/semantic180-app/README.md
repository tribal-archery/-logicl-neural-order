# Semantic 180 — App Prototype

This prototype extends the existing Semantic 180 website; it is not a separate product or replacement site.

## Purpose
Demonstrate the core interaction loop:
1. Search/browse a term.
2. Inspect its source record.
3. Explore typed relations as a graph.
4. Separate PRIMARY (directly represented in the source dataset) from SECONDARY (cross-links and hypotheses).
5. Inspect provenance and drift status.

## Run
From this directory, run `python -m http.server 8000`, then open `http://localhost:8000`. No build step or external dependency is required.

## Current prototype boundary
- The interface and interactions are functional.
- The bundled graph is explicitly illustrative demo data, not an imported or verified corpus.
- Counts of 175 terms and 14 medusot are project targets/declared structure, not claims that all records are loaded here.
- No write-back to Wix or a production database is implemented.
- No neural model training is performed; the graph is a navigable representation of typed relations.

## Next integration steps
1. Import the website's actual chapter/term records.
2. Assign stable IDs to sources, passages, terms, relations, and medusot.
3. Replace demo JSON with versioned corpus data.
4. Add an API/MCP service for read/write operations with audit history.
5. Connect the public website as an entry point to this application.
