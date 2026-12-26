"""The ten stamps: one flat colour, one character from the picture story, one measured number as the face value."""
import math
import drawing as d
from drawing import C, E, P, R, T, g, O, WHITE, SUN, CORAL, BLUE, TEAL, PURPLE, GREY, DARK, RED, BROWN, GREEN, ORANGE

W, H = 300, 392


def key(col=TEAL, mood="happy"):
    return (R(-10, -100, 20, 98, 6, col) + R(8, -46, 26, 16, 4, col) + R(8, -22, 20, 16, 4, col) + C(0, -146, 50, col) + d.face(0, -148, .92, mood))


def lock(col=SUN, mood=None):
    return P("M-24 -66 V-92 Q-24 -122 0 -122 Q24 -122 24 -92 V-66", sw=24) + P("M-24 -66 V-92 Q-24 -122 0 -122 Q24 -122 24 -92 V-66", sw=12, o=GREY) + R(-42, -72, 84, 72, 14, col) + (
        d.face(0, -42, .72, mood) if mood else C(0, -42, 9, O, 0) + P("M0 -40 V-22", sw=8))


def letter(seal=RED):
    return R(-52, -72, 104, 72, 8, WHITE) + P("M-48 -66 L0 -28 L48 -66") + C(0, -28, 13, seal, 5)


def sat(mood="happy", panel="#5C7BEA"):
    wing = lambda x: R(x, -128, 78, 78, 6, panel) + P(f"M{x + 39} -128 V-50 M{x} -89 H{x + 78}", sw=4, o="#DDE7FF")
    return (P("M-52 -90 H-66 M52 -90 H66", sw=10) + wing(-142) + wing(64) + P("M22 -146 L34 -184", sw=6) + C(36, -190, 9, RED) + P("M-26 -34 Q0 -8 26 -34 M0 -30 V-12", sw=6)
            + R(-54, -148, 108, 112, 20, GREY) + d.face(0, -98, 1.05, mood))


def dish():
    return P("M-44 0 L-14 -58 H14 L44 0 Z", GREY) + P("M-78 -150 C-92 -70 -20 -26 52 -48 Z", WHITE) + P("M-14 -98 L34 -136", sw=7) + C(40, -142, 11, RED)


def tree():
    leaf = "#57B96A"
    return (P("M-22 0 Q-12 -50 -18 -100 H18 Q12 -50 22 0 Z", BROWN) + C(-68, -140, 50, leaf) + C(68, -140, 50, leaf) + C(0, -188, 74, "#7FD48A") + d.face(0, -170, 1.25, "happy")
            + "".join(P(f"M{x} {y} l16 -9 v32 h-32 v-32 Z", c, 5) for x, y, c in ((-78, -150, SUN), (78, -152, WHITE), (-34, -232, WHITE), (40, -238, SUN))))


def watch():
    return R(-9, -146, 18, 20, 4, GREY) + C(0, -66, 62, CORAL) + C(0, -66, 47, WHITE) + P("M0 -66 V-98 M0 -66 L22 -54", sw=8)


def tunnel():
    c, dark = "#9B7BE8", "#7C5BD0"
    return (P("M-60 -150 H82 Q118 -150 118 -75 Q118 0 82 0 H-60 Z", c) + P("M-6 -150 Q28 -140 28 -75 Q28 -10 -6 0 M48 -150 Q82 -140 82 -75 Q82 -10 48 0", sw=5, o=dark)
            + E(-60, -75, 42, 75, "#C9B6F6") + E(-60, -75, 28, 55, DARK))


def piece(col):
    return P("M-30 -60 H-12 Q-16 -82 0 -82 Q16 -82 12 -60 H30 V-42 Q52 -46 52 -30 Q52 -14 30 -18 V0 H-30 Z", col)


def stars(points, col="#FFE9A8"):
    return "".join(C(x, y, r, col, 0) for x, y, r in points)


# project: (ground, ink, picture). Figures stand on y = 320 and stay below y = 116, clear of the printed words.
ART = {
    "P01": (SUN, O, g(150, 318, .82, d.robot(BLUE, "think", "hold")) + g(150, 300, .42, d.book(CORAL, "bad"))),
    "P02": (CORAL, O, g(152, 312, .94, key(TEAL, "wow"), rot=8) + g(60, 320, .54, d.animal("owl", hat="grad")) + g(243, 320, .54, d.animal("fox", "sneaky", pose="point"), flip=True)),
    "P03": ("#8FD0F7", O, E(150, 322, 118, 13, "#74B9E6", 0) + g(150, 320, .77, tree())),
    "P04": (TEAL, O, g(112, 320, .8, d.animal("cat", "happy", "chef", "hold")) + g(112, 296, .27, C(0, -20, 60, "#8A5A3C", 12) + C(-20, -34, 9, d.CREAM, 0) + C(18, -8, 9, d.CREAM, 0) + C(16, -42, 9, d.CREAM, 0)) + g(232, 320, .78, watch())),
    "P05": ("#2B3566", WHITE, stars([(36, 160, 3), (262, 132, 4), (276, 262, 2.5), (28, 236, 3), (178, 128, 2.5)]) + E(150, 372, 230, 74, "#A85C36", 0)
            + g(150, 268, .78, sat("happy")) + g(66, 332, .6, letter(SUN), rot=-10) + g(236, 328, .6, letter(RED), rot=9)),
    "P06": ("#FFA6C4", O, g(84, 320, .78, d.animal("cat", "happy", pose="point")) + g(222, 320, .72, d.animal("dog", "happy", pose="wave"), flip=True) + g(160, 170, .5, piece(SUN), rot=-12) + g(232, 160, .5, piece(TEAL), rot=14)),
    "P07": ("#6FCB79", O, g(182, 318, .9, tunnel()) + g(76, 322, .76, d.animal("fox", "happy", pose="none")) + g(168, 180, .5, lock(GREY)) + g(222, 180, .5, lock(SUN))),
    "P08": ("#6A55C6", WHITE, C(240, 146, 32, "#FFE9A8", 0) + C(226, 138, 28, "#6A55C6", 0) + stars([(40, 178, 3), (268, 210, 3), (34, 262, 2.5)]) + g(134, 320, .93, d.animal("owl", hat="det", pose="hold"))
            + g(230, 318, .72, P("M-46 0 Q-46 -14 -34 -24 Q-34 -84 0 -84 Q34 -84 34 -24 Q46 -14 46 0 Z", SUN, 8) + C(0, -92, 9, SUN, 8) + C(0, 6, 11, CORAL, 7))),
    "P09": ("#FFA23E", O, stars([(34, 190, 4), (268, 238, 4)], WHITE) + g(150, 256, .8, sat("wow", "#3F66D8")) + g(88, 328, .5, key(GREY, "sleep"), rot=-8) + g(214, 328, .5, key(TEAL, "happy"), rot=8)),
    "P10": ("#CF3B41", WHITE, g(110, 320, .9, d.animal("panda", "happy", "grad", "down")) + g(226, 318, 1.08, d.stamp(CORAL, True))),
}


def stamp(pid, value, unit, title):
    """The printed face as SVG: value top left, what it counts beside it, the project's name at the foot."""
    ground, ink, art = ART[pid]
    size = 66 if len(value) <= 4 else 56 if len(value) <= 6 else 46
    lines = d.wrap(unit, 19, 250)[:2]
    return (f'<svg viewBox="0 0 {W} {H}" aria-hidden="true" focusable="false"><rect width="{W}" height="{H}" fill="{ground}"/><g transform="translate(0 9)">{art}</g>'
            f'<g fill="{ink}"><text class="v" x="18" y="{18 + size * .72:.0f}" font-size="{size}">{d.esc(value)}</text>'
            + "".join(f'<text class="u" x="19" y="{18 + size * .72 + 25 + i * 21:.0f}" font-size="19">{d.esc(t)}</text>' for i, t in enumerate(lines))
            + f'<text class="n" x="{W / 2}" y="{H - 16}" font-size="{26 if len(title) <= 20 else 23}" text-anchor="middle">{d.esc(title)}</text></g></svg>')


def postmark(top, middle, bottom, ident):
    """A round date stamp: top and bottom words on a ring, the date across the middle, and five wavy lines."""
    ring = lambda r: f'<circle cx="110" cy="110" r="{r}"/>'
    waves = "".join(f'<path d="M214 {74 + i * 18} q15 -9 30 0 t30 0 t30 0 t30 0"/>' for i in range(5))
    return (f'<svg class="postmark" viewBox="0 0 342 220" role="img" aria-label="Postmark: {d.esc(top)}, {d.esc(middle)}"><g fill="none" stroke="currentColor" stroke-width="4">{ring(102)}{ring(68)}{waves}</g>'
            f'<defs><path id="{ident}-t" d="M28 110 A82 82 0 0 1 192 110"/><path id="{ident}-b" d="M17 110 A93 93 0 0 0 203 110"/></defs><g fill="currentColor" text-anchor="middle">'
            f'<text font-size="21" class="r"><textPath href="#{ident}-t" startOffset="50%">{d.esc(top)}</textPath></text><text font-size="17" class="r"><textPath href="#{ident}-b" startOffset="50%">{d.esc(bottom)}</textPath></text>'
            + "".join(f'<text class="r" x="110" y="{y}" font-size="{s}">{d.esc(t)}</text>' for t, y, s in zip(middle.split("|"), (102, 134), (27, 27))) + "</g></svg>")
