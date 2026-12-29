# Log: append a dated note

One job: append one note to the local log.

## Inputs

- Working: user note, target data root.
- Reference: none.

## Process

1. Validate the note is non-empty.
2. Append it with a date/actor to the log file using the script.

## Outputs

- One appended line in the log file.

## Check

Run `python3 scripts/log_note.py --check`; the line is present and no existing history is overwritten.
