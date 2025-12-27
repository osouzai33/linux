#!/usr/bin/env python3
import os, sys

ret = os.fork()
if ret == 0:
    # Child process
    print("Child Process: PID =", os.getpid(), "Parent PID =", os.getppid())
    os.execve("/bin/echo", ["echo", "pid {} からこんにちは！".format(os.getpid())], {})
    exit()
elif ret > 0:
    # Parent process
    print("Parent Process: PID =", os.getpid(), "Child PID =", ret)
    os.wait()  # Wait for the child process to finish
sys.exit(1)
