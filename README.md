# cer — Checkbox Ez Remote

A small debug starter for Checkbox remote sessions. It runs both the
Checkbox agent and controller in the same TTY, so you can drive a
local remote session from a single terminal instead of juggling two.

It spawns `checkbox-cli run-agent` and `checkbox-cli control 127.0.0.1` for
you, forwards Ctrl-C to the controller, kills both processes when either one
exits, and restores the terminal (`stty sane`) as sometimes the debugger may
break your tty.

## Install

Install it into the Checkbox venv:

```sh
pip install -e .
```

## Usage

```sh
cer [args...]
```

Any arguments are passed straight through to the controller process
(`checkbox-cli control 127.0.0.1 ...`). For example, to launch with a test
plan:

```sh
cer my-launcher.conf
```
