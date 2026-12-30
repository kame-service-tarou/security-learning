#!/usr/bin/env python3

from pwn import *
import os
import time

exe = ELF("./chall_patched")

context.log_level = 'debug'
context.binary = exe
original = os.path.basename(exe.path).split('_')[0] # TODO: '_patched'を削除する
context.terminal = ['tmux', 'splitw', '-h']
HOST = 'addr'
PORT = 1337
D_EXE = original
D_PORT = 1337

gdbscript = '''
'''


def conn():
    def wait_new_pid(target_name: str, before_pids: set[int], timeout: float = 5.0) -> int:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            current = set(pidof(target_name))
            diff = current - before_pids
            if diff:
                return max(diff)
            time.sleep(0.05)
        raise TimeoutError("New process did not spawn in time")

    def wait_tracer(pid: int, timeout: float = 5.0) -> None:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            try:
                with open("/proc/" + str(pid) +"/status") as f:
                    for line in f:
                        if line.startswith("TracerPid:"):
                            if int(line.split()[1]) != 0:
                                return
            except FileNotFoundError:
                raise ProcessLookupError("Target process exited before GDB attached")
            time.sleep(0.05)
        raise TimeoutError("GDB did not attach in time")

    match args.TYPE:
        case 'REMOTE':
            io = remote(HOST, PORT)
        case 'DBG':
            io = gdb.debug([exe.path], gdbscript)
        case 'DOCKER':
            before = set(pidof(D_EXE))
            io = remote('localhost', D_PORT)
            docker_pid = wait_new_pid(D_EXE, before)
            docker_gdbscript  = "set sysroot /proc/" + str(docker_pid) + "/root\n"
            docker_gdbscript += "sharedlibrary\n"
            gdb.attach(docker_pid, exe=original, gdbscript=docker_gdbscript + gdbscript)
            wait_tracer(docker_pid)
        case _:
            io = process([exe.path])
    return io

io = conn()


def main():
    # good luck pwning :)

    io.interactive()


if __name__ == "__main__":
    main()


