# T-008: LLM Tool Integration Handoff

**Date:** 2026-04-03
**Story:** T-008 — Write CLAUDE.md for LLM tool integration

## What Was Done

Created `CLAUDE.md` in the project root — the file that LLMs (Claude Code,
opencode, etc.) read automatically when working in this directory. It documents
all three CLI tools and tells the LLM how to use them in conversation.

## What CLAUDE.md Is

When an LLM opens a project directory, it reads `CLAUDE.md` for project-specific
instructions. This is how the LLM knows about available tools, domain constraints,
and expected workflows without the user having to explain everything each time.

## What's In CLAUDE.md

### 1. Domain Constraints
Key facts the LLM needs for rate math and sequence validation:
- 910,000 buckets / 0.98 seconds framework
- 100 exact sub-harmonic rates (divisors of 910,000)
- 8 engines × 4 event codes, with code-to-engine mapping table
- 2048 instruction limit, 4 conditional counters

### 2. Tool Documentation
Each of the three CLI tools with:
- Usage examples showing exact command syntax
- All available flags and options
- JSON output schemas (copied from actual tool output, not invented)
- Notes on behavior (e.g., `xpm-generate --json` writes to stderr)

### 3. Typical Workflow
The four-step workflow: ratecalc → generate → validate → deploy command.
This guides the LLM through the correct sequence of tool invocations.

### 4. Deployment Context
The `seqprogram.py` command format and common XPM PV names, so the LLM
can provide a complete deployment command at the end.

## How to Verify

1. The CLAUDE.md file exists at the project root
2. All three CLI tools are documented with usage examples
3. JSON schemas match actual tool output (compare with `--json` flag)
4. The workflow section covers ratecalc → generate → validate → deploy
5. Domain constraints (910k buckets, 2048 limit, 4 counters, event codes) are listed
6. The seqprogram.py command format is included

## Design Decisions

- **JSON schemas from real output**: The schemas in CLAUDE.md were captured from
  actual tool runs, not written from memory. This ensures accuracy.
- **stderr note for generate**: Called out explicitly because it's a common source
  of confusion — `xpm-generate --json` puts the summary on stderr so stdout
  remains clean for the script content.
- **No PV database**: We don't embed a full PV allocation table. The LLM should
  ask the user which XPM and engine to use, since allocations change per experiment.
