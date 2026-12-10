from watch import parse_vtt

VTT = """WEBVTT

1
00:00:01.000 --> 00:00:02.000
[Music]

00:03.000 --> 00:04.000
hello <00:00:03.500><c>there</c>

00:00:04.000 --> 00:00:05.000
hello there
general

00:01:10.000 --> 00:01:11.000
[Music]
"""

assert parse_vtt(VTT) == ["[00:01] [Music]", "[00:03] hello there", "[00:04] general", "[01:10] [Music]"], parse_vtt(VTT)
assert parse_vtt(VTT.replace("\n", "\r\n")) == parse_vtt(VTT)
assert parse_vtt("01:02:03.000 --> 01:02:04.000\nlate") == ["[1:02:03] late"]
assert parse_vtt(VTT.replace("\n", "\r")) == parse_vtt(VTT)
assert parse_vtt(VTT.replace("\n\n", "\n  \n")) == parse_vtt(VTT)
assert parse_vtt("00:00:01.000 --> 00:00:02.000\nR&amp;D") == ["[00:01] R&D"]
print("ok")
