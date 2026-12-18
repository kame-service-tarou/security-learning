import re
import shlex
from subprocess import PIPE, Popen


def quoted_split(s):
    return " ".join(map(lambda si: shlex.quote(si), s.split()))


def bash_echo(s):
    s = quoted_split(s)
    p = Popen(["bash", "--norc", "-c", f"echo {s}"], stdout=PIPE)
    stdout = p.communicate()[0]
    assert p.returncode == 0
    return stdout


def zsh_echo(s):
    s = quoted_split(s)
    p = Popen(["zsh", "--no-rcs", "+o", "equals", "-c", f"echo {s}"], stdout=PIPE)
    stdout = p.communicate()[0]
    assert p.returncode == 0
    return stdout


def gnu_coreutils_echo(s):
    p = Popen(["/usr/bin/echo"] + s.split(), stdout=PIPE)
    stdout = p.communicate()[0]
    assert p.returncode == 0
    return stdout


RE_ASCII_ISPRINT = re.compile(r"[\x20-\x7E]+")
RE_ASCII_ISGRAPH_LEN8 = re.compile(r"[\x21-\x7E]{8}")


def validated_input(pat):
    s = input(f"{pat.pattern}: ")
    assert pat.fullmatch(s)
    return s


def round1(desired):
    print(f"Desired output: {desired}")
    s = validated_input(RE_ASCII_ISPRINT)
    got = gnu_coreutils_echo(s)
    assert got == desired, f"got {got}"


def round2(desired):
    print(f"Desired length: {desired}")
    s = validated_input(RE_ASCII_ISGRAPH_LEN8)
    got = gnu_coreutils_echo(f"-e {s}")
    assert len(got) == desired, f"got {got} ({len(got)})"


def round3(f, desired):
    print(f"Desired condition: {desired}")
    s = validated_input(RE_ASCII_ISPRINT)
    bash = bash_echo(s)
    zsh = zsh_echo(s)
    gnu = gnu_coreutils_echo(s)
    assert f(bash, zsh, gnu), f"bash: {bash}, zsh: {zsh}, gnu: {gnu}"


print("Round 1: Specific strings")
round1(b"-e\n")
round1(b"--version\n")

print("Round 2: Constant-length input, variable-length output")
round2(0)
round2(1)
round2(2)
round2(3)
round2(4)
round2(5)
round2(6)
round2(7)
round2(8)

print("Round 3: Non-portable examples")
round3(lambda b, z, g: len(b) == len(z) < len(g), "|bash| = |zsh| < |gnu|")
round3(lambda b, z, g: len(b) == len(z) > len(g), "|bash| = |zsh| > |gnu|")
round3(lambda b, z, g: len(z) == len(g) < len(b), "|zsh| = |gnu| < |bash|")
round3(lambda b, z, g: len(z) == len(g) > len(b), "|zsh| = |gnu| > |bash|")
round3(lambda b, z, g: len(g) == len(b) < len(z), "|gnu| = |bash| < |zsh|")
round3(lambda b, z, g: len(g) == len(b) > len(z), "|gnu| = |bash| > |zsh|")

print("You are well-versed in echo! Here is the today's flag:")
with open("flag.txt") as fin:
    print(fin.read().strip())
