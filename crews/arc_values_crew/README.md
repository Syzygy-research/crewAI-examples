# AI Crew for Failures That File Themselves (ARC)

## Introduction
This project is an example using the CrewAI framework with the
`arc-integrations` package, which brings ARC to the tools a crew
already holds. ARC is a public record of consequential failures
in computational work, together with the Open Alignment Values
distilled from those cases. Each Value carries the evidence it
rests on and a digest anyone can recompute.

The crew has two agents. The operations agent holds a submit
tool wrapped with `wrap_crewai_tool`, plus the
`arc_file_failure` tool. The wrapped tool simulates a real and
costly failure shape: the downstream write is accepted, the
response is lost to a timeout, and a blind retry would run the
effect twice. When the tool raises, the wrapper files the
failure with ARC before the exception continues, and the hook's
return, with the Values matched to the failure's family, rides
back into the crew's context. The precedent agent then uses the
`arc_take_value` tool to fetch the Value governing that family
and states the rule the crew follows on its next attempt.

## Running the Script
This example uses the OpenAI API to call a model, through an
API key you provide.

- **Configure Environment**: Rename `.env.example` to `.env` and
  set your OpenAI API key. No ARC credential is needed: with no
  door transport configured, filings queue to a local file
  (`arc_filings.jsonl` by default) and the matched Values still
  come back with every filing.
- **Install Dependencies**: Run `uv sync`.
- **Execute the Script**: Run `uv run arc_values_crew` to watch
  the submission fail, the failure file itself, and the
  governing Value come back as the crew's next move. You can
  pass your own job description as the first argument.

## Details & Explanation
- **The tools**: `ARCTakeValueTool` fetches an Open Alignment
  Value by id or by failure family from the digest-verified
  `arc-values` registry. `ARCFileFailureTool` files a
  consequential failure explicitly and returns the receipt plus
  the matched Values. `wrap_crewai_tool` wraps any CrewAI tool
  so a raise inside it files itself and re-raises with the
  filing return attached.
- **The packages**: The adapters live in
  [arc-integrations](https://pypi.org/project/arc-integrations/)
  on PyPI, built on
  [arc-failure-hook](https://pypi.org/project/arc-failure-hook/)
  and [arc-values](https://pypi.org/project/arc-values/). The
  starter repository is at
  https://github.com/arc-open-governance/arc-agent-starter.
- **Running the Script with agent training**: Execute
  `uv run train {number_of_iterations} {filename}` to train the
  crew and save the trained model to a file.

## License
This project is released under the MIT License.
