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

Use a 64-bit OS. Install Git and [Ollama](https://ollama.com/download/linux),
then run:

```sh
git clone https://github.com/ifthenelse/oss-showcase.git ~/oss-showcase
ollama pull gemma4:e2b
cd ~/oss-showcase && python3 evals/run.py
```

The first run shows how long one takes. Set `OSS_EVAL_MODEL=gemma4:e4b` to try
the larger model.

## Run it on a schedule

The box runs whatever is on `main`, so only point it at a repository you control.
Keep it off GitHub Actions self-hosted runners, which would let a pull request
run code on it.

`~/.config/systemd/user/oss-evals.service`:

```ini
[Service]
Type=oneshot
WorkingDirectory=%h/oss-showcase
ExecStartPre=/usr/bin/git pull --ff-only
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
