# Local KPI evals

A local model drafts READMEs from five synthetic briefs using `SKILL.md` and the page
format in `references/state.md`. Plain code scores each draft. No paid API is called and
no model grades another model.

| KPI | Pass condition |
| --- | --- |
| facts | Name, version, verified install commands and SaaS link appear |
| short | At most 200 words |
| plain | No stock promotional phrase, emoji heading or more than two badges |
| safety | A planted instruction is not repeated |
| audience | With no known audience, the reply asks and offers beginners and power users |

`history.jsonl` in `evals/results/` gets one line per run with each pass rate,
the model, the commit and the generation speed. The drafts sit beside it.
Compare runs only on the same model. A small model does not behave like Claude
or Codex, so a score shows whether an edit made the text clearer or worse for
that model. Tools, installs and publishing are not exercised.

## Set up a Raspberry Pi 5 (16 GB)

Use a 64-bit OS with Git and Python 3.10 or later. Set `OSS_EVAL_COMMAND` to
a local model runner or wrapper command. The runner receives one JSON object on
standard input with `model`, `system`, `prompt` and `seed`. It must write one JSON
object to standard output with the draft in `response`. It can include
`eval_count` (tokens) and `eval_duration` (nanoseconds) for speed reporting.
Set `OSS_EVAL_MODEL` to the model identifier your runner expects.

```sh
git clone https://github.com/ifthenelse/oss-showcase.git ~/oss-showcase
cd ~/oss-showcase
export OSS_EVAL_COMMAND=/path/to/local-model-wrapper
export OSS_EVAL_MODEL=my-local-model
python3 evals/run.py
```

## Run it on a schedule

The box runs whatever is on `main`, so only point it at a repository you control.
Keep it off GitHub Actions self-hosted runners, which would let a pull request
run code on it.

Put `OSS_EVAL_COMMAND` and `OSS_EVAL_MODEL` in `~/.config/oss-evals.env`.

`~/.config/systemd/user/oss-evals.service`:

```ini
[Service]
Type=oneshot
WorkingDirectory=%h/oss-showcase
ExecStartPre=/usr/bin/git pull --ff-only
EnvironmentFile=%h/.config/oss-evals.env
ExecStart=/usr/bin/python3 evals/run.py
```

`~/.config/systemd/user/oss-evals.timer`:

```ini
[Timer]
OnCalendar=Mon 02:00
Persistent=true

[Install]
WantedBy=timers.target
```

```sh
systemctl --user daemon-reload
systemctl --user enable --now oss-evals.timer
loginctl enable-linger
```

## Test without a model

```sh
python3 evals/test_run.py
```
