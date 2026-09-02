import os
import signal
import sys
from shutil import which
from subprocess import Popen, TimeoutExpired

ps = []


def handle_sigint(signum, frame):
    if len(ps) > 1:
        try:
            ps[1].send_signal(signal.SIGINT)
        except Exception:
            ...


once = set()


def killall():
    global once
    for p in ps:
        try:
            if p.pid not in once:
                print("Killing:", *p.args)
                once.add(p.pid)

            p.kill()
        except Exception:
            ...


def main():
    argv = sys.argv[1:]
    try:
        dash_i = argv.index("--")
        agent_argv = argv[:dash_i]
        controller_argv = argv[dash_i + 1 :]
    except ValueError:
        agent_argv = ["--log-level", "WARNING"]
        controller_argv = argv
    env = os.environ
    env["ALLOW_CHECKBOX_AGENT_NONROOT"] = "1"
    env["PYTHONUNBUFFERED"] = "1"
    signal.signal(signal.SIGINT, handle_sigint)
    try:
        ps.append(
            Popen(
                ["checkbox-cli", "run-agent", *agent_argv],
                env=env,
                start_new_session=True,
            )
        )
        ps.append(
            Popen(
                ["checkbox-cli", "control", "127.0.0.1", *controller_argv],
                env=env,
                start_new_session=True,
            )
        )
        done = False
        while not done:
            for p in ps:
                try:
                    p.wait(0.1)
                    killall()
                    done = True
                    break
                except TimeoutExpired:
                    ...
    finally:
        killall()
    stty = which("stty")
    if stty:
        os.execl(stty, "stty", "sane")
    else:
        print("Couldn't sane, if tty is broken try calling `stty sane`")


if __name__ == "__main__":
    main()
