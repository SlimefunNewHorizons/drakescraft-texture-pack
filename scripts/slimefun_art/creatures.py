import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1])); import slimefun_vector as V
"""Creature icons for the souljars and extraheads addons: original 8x8 faces, drawn as cube heads or inside soul jars.

A creature is (palette, 8 rows of 8 pixels, extra boxes). Lowercase pixels are skin and continue on the top and side of
the cube; uppercase pixels are features (eyes, mouth) and stay on the front; "." is empty. Every box is
(x, y, z, w, h, d, pixels) in face pixels: x to the right, y down, z to the back, with the head at 0..8 on each axis.
"""


def pair(x, y, z, w, h, d, px):
    """The same box on both sides of the face, mirrored."""
    return [(x, y, z, w, h, d, px), (8 - x - w, y, z, w, h, d, "/".join(r[::-1] for r in px.split("/")))]


NOSE = [(3, 3.6, -1.6, 2, 3.4, 1.6, "n")]
LEGS = pair(-3, 2.5, 5, 3, 1, 1, "b") + pair(-3, 5, 2, 3, 1, 1, "b")
FANGS = pair(1.6, 6, -1.2, 1.6, 3, 1.2, "b/b/F")
TENTACLES = [(x, 8, z, 1.2, h, 1.2, "b") for x, z, h in ((1.2, 5, 2), (4, 5, 2.4), (6.6, 5, 2), (0.3, 1, 2.6), (3.3, 1, 3.2), (6.3, 1, 2.4))]
SPIKES = pair(-2.2, 3.4, 3, 2.2, 1.2, 1.2, "s") + pair(-0.6, -1.6, 4, 1.3, 1.8, 1.3, "s") + [(3.4, -2.4, 3.4, 1.2, 2.4, 1.2, "s")]
EARS_CAT = pair(0.4, -1.8, 3, 2, 1.8, 1.2, "aa/ai")
EARS_PIG = pair(-1.8, 1, 3, 1.8, 4, 2.6, "e")
SKULL = "aaaaaaaa/abaaaaaa/aaaaaaba/aKKaaKKa/aKKaaKKa/aaaNNaaa/bTKTKTKb/aabaabaa"

CREATURES = {
    # hostile
    "BLAZE": ("a=f4b321 b=d8850f c=ffe06b K=3a1a04 W=fffbe0 D=8f4708",
              "bacaacab/aaccaaca/abaaaaba/aKKaaKKa/aWKaaKWa/aaabbaaa/abDDDDba/babaabab",
              pair(-2.8, 1.5, 3, 1.3, 6, 1.3, "c/a/b") + [(2.2, -3.2, 5, 1.3, 2.6, 1.3, "c/a"), (6, -2.6, 2, 1.3, 2.2, 1.3, "c/a")]),
    "SPIDER": ("a=463a33 b=2c2420 c=5b4c42 R=ff2f2f S=a80f14 F=d9d0c0",
               "cabaacba/abaaaaba/RaaccaaR/aRRaaRRa/aRSaaSRa/aaabbaaa/abaaaaba/babaabab", LEGS + FANGS),
    "CAVE_SPIDER": ("a=17606c b=0c3a45 c=2b8390 R=ff3b3b S=a30f1c F=b8f060",
                    "acaaaaca/aabaabaa/aRaaaaRa/aaRaaRaa/RRaccaRR/SRaaaaRS/aabbbbaa/babaabab", LEGS + FANGS),
    "CREEPER": ("a=4fb443 b=3b9335 c=7bd368 K=0c180c D=1f4a1f",
                "acabaaca/baacabab/aKKaaKKa/aKDcaDKa/cabaacab/aacKKaba/baKKKKac/abKabKba", []),
    "ZOMBIE": ("a=5f9e4d b=4c8440 c=77b562 h=35602f K=121a10 D=33582b",
               "hhhhhhhh/hahhahhh/aaaacaaa/caaaaaba/aKKaaKKa/aaabbaaa/abDDDDaa/aabaacab", []),
    "HUSK": ("a=b39b67 b=8d7748 c=cfba86 K=1c140c D=5e4b2a",
             "ccccbccc/bbcccccb/aaaabbbb/aaaaaaaa/aKKaaKKa/bbbaaaaa/aaDDDDbb/ccccaaac", []),
    "DROWNED": ("a=58a795 b=3f8373 c=7cc7b2 h=27584c K=0e3b46 E=8ff7ff D=1f4a44",
                "hhhhhhhh/hbhhhbhh/haaaaahh/aaaacaab/aEEaaEEa/aKEbbEKa/abDDDDba/hacaabah",
                [(0.6, -1.6, 2, 1.1, 1.6, 1.1, "h"), (5, -2.6, 4, 1.1, 2.6, 1.1, "h")]),
    "ZOMBIE_VILLAGER": ("a=6aa257 b=4d8040 n=85bd6d r=6b4a33 K=2a0a0a E=ff4a3a D=2f5427",
                        "aaaaabaa/abaaaaaa/aDDDDDDa/aEKaaKEa/baaaaaaa/aaaaaaba/aaDDDDaa/abaaaaba",
                        NOSE + [(-0.6, 8, -0.6, 9.2, 1.7, 9.2, "r")]),
    "SKELETON": ("a=d6d6d2 b=a9a9a6 K=1b1b1f N=55555a T=8a8a88", SKULL, []),
    "WITHER_SKELETON": ("a=3b3a3d b=262528 K=050506 N=0e0e10 T=6e6c70", SKULL, []),
    "STRAY": ("a=c9d6dc b=98adb6 h=4d6a7d j=34505f K=0f2230 E=9fe6ff N=5a707c T=7b929d",
              "hhjhhhjh/hjhhjhhh/haahaahj/aKKaaKKa/aKEaaEKa/haaNNaah/jTKTKTKj/hhaaaahh",
              [(-0.6, -0.8, -0.6, 9.2, 2.3, 9.2, "hhjhhjh/jhhjhhj"), (-0.6, 8, 1, 9.2, 1.3, 7.6, "jhhjhj")]),
    "BOGGED": ("a=b5bd8c b=86945d m=5c7a37 K=1a2312 N=4a5433 T=6d7a4a r=d9372f w=f2e6cf",
               "mmammmma/ammaaamm/abaaaaam/aKKaaKKa/aKKaaKKm/maaNNaaa/bTKTKTKb/mmbaabam",
               [(1.6, -1.2, 4, 1, 1.2, 1, "w"), (0.6, -3, 3, 3, 1.9, 3, "rwr/rrr"), (5.7, -1, 2, 0.9, 1, 0.9, "w"), (5, -2.4, 1.3, 2.3, 1.4, 2.3, "rw")]),
    "WITHER": ("a=2b2a30 b=1a191e c=45434d K=060608 E=f4fbff T=b9c4cc",
               "abaacaba/aacaaaab/baaaabaa/aEEaaEEa/aKEaaEKa/abaKKaba/aTKTTKTa/baKKKKab",
               [(*p, "aaaa/EaaE/aaaa/aTTa") for p in ((-3.8, 2.4, 2, 3.8, 3.8, 3.8), (8.4, 2.4, 1, 3.8, 3.8, 3.8))]),
    "ENDERMAN": ("a=1d1922 b=2d2735 c=120f16 P=e079fa Q=fbe3ff",
                 "abaaaaba/aaabaaaa/baaaabaa/aaaaaaaa/PQPaaPQP/aabaabaa/acccccca/aabaaaba", []),
    "ENDERMITE": ("a=4a3563 b=6a4d8a c=8d6cb0 K=f0a6ff",
                  ".a.aa.a./..abba../.abccba./abKbbKba/.bbccbb./a.abba.a/.abccba./a..aa..a", []),
    "SILVERFISH": ("a=6d7479 b=99a1a6 c=c4cbcf K=14171a",
                   "a..bb..a/.abccba./aaKccKaa/.abccba./a.abba.a/.abccba./a..ab..a/...aa...", []),
    "PHANTOM": ("a=4a5c9e b=35437a c=6d80c4 G=8dff5a H=e2ffb8 D=1a2142",
                "bbabbabb/aabaabaa/acaaaaca/GGaaaaGG/HGGaaGGH/aaabbaaa/cDDDDDDc/cTcDDcTc".replace("T", "H"),
                pair(-2.6, 0.6, 4, 2.6, 4.6, 1, "b../bab/.bc/..b")),
    "GHAST": ("a=f3f3f3 b=d5d7db K=45464d R=a8abb3 M=6e2f36",
              "abaaaaab/aaaaabaa/baaaaaaa/aKKaaKKa/aRaaaaRa/aRaMMaRa/aaaMMaaa/abaaaaba", TENTACLES),
    "MAGMA_CUBE": ("a=3d1512 b=2a0c0b o=f0641a y=ffb52e E=fff06a R=ff7a1c",
                   "aabaaaba/oyoooyoo/abaaaaba/aEEaaEEa/aRRaaRRa/oooyyooo/abaaabaa/oyooooyo", []),
    "SLIME": ("a=7ad65f b=5fb848 c=a5f088 K=1d4a1c D=2f7030",
              "cccccccb/caaaaaab/cKKaaKKb/cKKaaKKb/caaaaaab/caaaDDab/caaaaaab/bbbbbbbb", []),
    "GUARDIAN": ("a=5d9a8c b=437568 c=86bfae s=f08a3c W=f6f3ea P=d9468f K=35102a",
                 "abcaabca/baaccaab/caWWWWac/aWWPPWWa/aWPKKPWa/baWPPWab/abcaacba/babccbab", SPIKES),
    "ELDER_GUARDIAN": ("a=d2cdb8 b=a9a390 c=ece8d8 s=8c6bb0 W=fbf9f2 P=8a7a3c K=c4243a",
                       "cabccbac/abaaaaba/bbWWWWbb/aWPPPPWa/aWPKKPWa/bbWWWWbb/acbaabca/bacbbcab",
                       SPIKES + pair(-1.6, 7, 1, 1.8, 1.2, 1.2, "s")),
    "SHULKER": ("a=9a6a9c b=7b4f7e c=bb8dbd k=2a1a2e F=e8dfa0 K=2b2114",
                "cccccccc/caaaaaab/abbbbbba/kkkkkkkk/kFKFFKFk/kFFFFFFk/cccccccc/abaaaaba", [(-0.5, -0.6, -0.5, 9, 3, 9, "ccccc/abaab")]),
    "BREEZE": ("a=8a9be8 b=6473c4 c=b7c6ff w=dff2ff K=2b2560 E=f6ffff",
               "ccaccacc/abaaaaba/bKKaaKKb/aEKaaKEa/aEEaaEEa/caabbaac/abKKKKba/ccaaaacc",
               pair(-2.4, 2, 3, 1.6, 1.4, 1.4, "w") + [(-1.6, 8.6, -1, 11, 1.3, 9, "wcwwcw"), (1.4, -2, 3, 5, 1.1, 1.4, "wcw")]),
    "VEX": ("a=b9cbd9 b=8ea5b8 c=dceaf4 K=2a3442 R=e8404a h=7189a0",
            "hhbhhbhh/abaaaaba/aKaaaaKa/aRKaaKRa/aRRaaRRa/aabaabaa/aaKKKKaa/baaaaaab",
            pair(-4, -0.5, 6, 4, 4, 0.6, "cc./.cb/..b") + [(9.6, 0, 1, 1, 6, 0.6, "c"), (8.8, 6, 1, 2.6, 0.9, 0.8, "h")]),
    "RAVAGER": ("a=6a6763 b=4d4a47 c=85817b K=120f0e R=d0342c n=57534f H=c9bfa8 T=e6dfcc",
                "cbaaaabc/abaccaba/bbbaabbb/aRKaaKRa/abaaaaba/KKKKKKKK/TKTKKTKT/baabbaab",
                [(2.4, 2.6, -2, 3.2, 3.2, 2, "nn/KK")] + pair(-1.8, -2.6, 2, 1.8, 4, 1.8, "H")),
    # illagers, villagers
    "EVOKER": ("a=9ba3a3 b=7c8585 n=b0b8b8 K=23262a G=4fd07a W=f2f5f5 g=e8b93c k=23202b",
               "aaaaaaaa/abaaaaba/aKKaaKKa/aaKKKKaa/aWGaaGWa/abaaaaba/aaKKKKaa/baaaaaab",
               NOSE + [(-0.6, 8, -0.6, 9.2, 2.2, 9.2, "ggggggg/kkgggkk")]),
    "VINDICATOR": ("a=9ba3a3 b=7c8585 n=b0b8b8 K=17181b G=3f8f9e W=f2f5f5 w=7a5230 i=dfe6ea j=9aa7b0",
                   "bbabbabb/aaaaaaaa/KKaaaaKK/aKKKKKKa/aWGKKGWa/abaaaaba/abKKKKba/baaaaaab",
                   NOSE + [(9.2, -1.4, 2, 1, 10, 1, "w"), (8.2, -1, 1.8, 3.2, 3.4, 1.2, "iij/ijj")]),
    "PILLAGER": ("a=9ba3a3 b=7c8585 n=b0b8b8 h=3d4650 K=17181b G=8e9b46 W=f2f5f5 w=f1ede2 k=2b2b33 r=5f4632",
                 "hhhhhhhh/hhhhhhhh/hKKaaKKh/aaKaaKaa/aWGaaGWa/abaaaaba/aaaKKKba/baaaaaab",
                 NOSE + [(1.2, -4.8, 5, 5.6, 4.8, 0.6, "wwwww/wkwkw/wwkww/wkkkw")]),
    "ILLUSIONER": ("a=9ba3a3 b=7c8585 n=b0b8b8 h=2f5fc0 j=20428c K=17181b G=62c8ff W=f2f5f5",
                   "jhhhhhhj/hhhhhhhh/hKKaaKKh/haKKKKah/hWGaaGWh/haaaaaah/haKKKKah/jhaaaahj",
                   NOSE + [(-0.6, -0.8, -0.6, 9.2, 2.4, 9.2, "hhhhh/jhjhj"), (2.5, -2.4, 3, 3, 1.7, 4, "h")]),
    "VILLAGER": ("a=c99872 b=ad7b57 n=dcae88 r=7b5233 B=4a2f1c G=3f9c4c W=fbf7f0 M=7a4a35",
                 "aaaaaaaa/aabaaaaa/aBBBBBBa/aWGaaGWa/aaaaaaaa/abaaaaba/aaMMMMaa/baaaaaab",
                 NOSE + [(-0.6, 8, -0.6, 9.2, 1.7, 9.2, "r")]),
    "WANDERING_TRADER": ("a=c99872 b=ad7b57 n=dcae88 h=3767b5 j=274b88 g=efc04a B=4a2f1c G=3f7fd0 W=fbf7f0 r=c0392f",
                         "hhhhhhhh/ggggghgg/hBBBBBBh/hWGaaGWh/haaaaaah/jaaaaaaj/jjaaaajj/hjjjjjjh",
                         NOSE + [(-0.6, -1, -0.6, 9.2, 2.2, 9.2, "hhhhhhh/ghgrghg"), (-0.6, 8, -0.6, 9.2, 1.7, 9.2, "jhj")]),
    "WITCH": ("a=cda084 b=ab7b60 n=dcb196 h=4b2c66 j=341d49 g=3fae5a B=2c1b14 G=7a3fc0 W=fbf7f0 M=6b3a30",
              "bbbbbbbb/aaaaaaaa/aBBBBBBa/aWGaaGWa/aaaaaaaa/abaaaaba/aaMMMMaa/baaaaaab",
              NOSE + [(4.2, 5, -2.1, 0.8, 0.8, 0.5, "B"), (-1.8, -0.4, -1.8, 11.6, 1.4, 11.6, "j"), (0.8, -3.2, 1, 6.4, 2.8, 6.4, "hhhh/ghgg"),
                      (2.6, -5.6, 3, 3.6, 2.4, 3.6, "h"), (4.4, -7, 5, 1.8, 1.6, 1.8, "j")]),
    # nether
    "PIGLIN": ("a=eba878 b=cc8455 n=f3bb92 e=d8915f K=2a1710 W=fff7ea T=fffbe8 N=8a4c30 g=ffd23f",
               "abaaaaba/aaaaabaa/abaaaaaa/WKaaaaKW/aaaaaaaa/abaaaaba/aaaaaaaa/baaaaaab",
               EARS_PIG + [(1.6, 4, -1.4, 4.8, 3, 1.4, "nnnn/nNNn/nnnn"), (1, 5, -1.7, 1, 2.2, 1, "T"), (6, 5, -1.7, 1, 2.2, 1, "T"), (-2.2, 4.4, 2.6, 1.2, 1.4, 1, "g"), (8.7, 4.4, 2.6, 1.2, 1.4, 1, "g")]),
    "ZOMBIFIED_PIGLIN": ("a=eba092 b=cc7c70 z=74a350 y=55803a s=e9e2cd e=6d9a4b n=f0b3a4 K=171010 R=ff5038 N=6b3b33 T=fffbe8",
                         "aazzzyza/aaazzzza/abazssza/WKaasKKs/aazasKRs/abaazssy/zzaaaayz/zyaabayz".replace("W", "T"),
                         EARS_PIG[1:] + [(-1.8, 1, 3, 1.8, 2.6, 2.6, "a"), (1.6, 4.4, -1.4, 4.4, 2.8, 1.4, "nnzz/nNNz"), (1, 5.4, -1.7, 1, 2, 1, "T")]),
    "STRIDER": ("a=b4494a b=8f3337 c=cf6a63 h=5b3a4a K=1c1014 W=fff3ea M=5a1a22",
                "abaaaaba/aacaacaa/baaaaaab/WKaaaaKW/WWaaaaWW/aabaabaa/MMMMMMMM/cbaccabc",
                [(1, -2.6, 1.6, 0.8, 2.6, 0.8, "h"), (3.6, -3.2, 4, 0.8, 3.2, 0.8, "h"), (6.2, -2.6, 1.6, 0.8, 2.6, 0.8, "h")]
                + pair(-2.8, 2.2, 4, 2.8, 0.8, 0.8, "h") + pair(-2.4, 4.6, 2, 2.4, 0.8, 0.8, "h")),
    # farm and wild animals
    "CHICKEN": ("a=f7f7f4 b=dcdcd8 K=17171b Y=f2a72c Z=cc7d14 R=d8302c",
                "aaaaaaaa/aabaaaaa/aaaaaaaa/KKaaaaKK/KKaaaaKK/aaaaaaaa/abaaaaba/aabaabaa",
                [(3.3, -1.7, 1, 1.4, 1.7, 5, "R"), (3.1, 6, -1.4, 1.8, 2.2, 1.4, "R"), (2, 4, -2.4, 4, 2, 2.4, "YYYY/ZZZZ")]),
    "COW": ("a=66442e b=4d3220 w=efe9e0 g=d2b6a8 K=140d0a W=fbf7f0 N=5a3d35 H=d9d0ba e=573823",
            "aabwwaaa/abawwaba/aaawwaaa/WKaaaaKW/aaaaabaa/abaaaaaa/aaaaaaaa/baaaaaab",
            pair(-1.4, 2, 3, 1.4, 1.6, 2, "e") + pair(-0.8, -2, 3, 1.4, 2.6, 1.4, "H") + [(1, 5, -1.3, 6, 3, 1.3, "gggggg/gNggNg/gggggg")]),
    "MOOSHROOM": ("a=b3231f b=8a1716 w=eee6de g=dcc0b4 K=140d0a W=fbf7f0 N=5a3d35 r=e23a2e s=f3ead8 e=94201c H=d9d0ba",
                  "aabaawwa/abaaawwa/aaaaaaaa/WKaaaaKW/awaaabaa/wwaaaaaa/aaaaaaaa/baaaaaab",
                  pair(-1.4, 2, 3, 1.4, 1.6, 2, "e") + [(3.3, -1.8, 3.6, 1.4, 1.8, 1.4, "s"), (1.4, -4, 1.8, 5.2, 2.4, 5, "rrsrr/rsrrs"),
                                                       (1, 5, -1.3, 6, 3, 1.3, "gggggg/gNggNg/gggggg")]),
    "PIG": ("a=f3a9a6 b=dd8684 n=f9c1bb e=e59290 K=1f1214 W=fffafa N=a14a52",
            "abaaaaba/aaaabaaa/aaaaaaaa/WKaaaaKW/aaaaaaaa/abaaaaba/aaaaaaaa/baaaaaab",
            pair(-0.4, -1.3, 2, 2, 2, 1.2, "e") + [(2, 4, -1.7, 4, 3, 1.7, "nnnn/NnnN/nnnn")]),
    "SHEEP": ("a=f4f2ec b=d8d5cc s=d6a78c K=17120f W=ffffff N=b06a5c",
              "abaabaab/aaabaaaa/assssssa/WKssssKW/bssssssa/assNNssb/asNssNsa/bassssab",
              [(-0.8, -1, -0.7, 9.6, 2.6, 9.4, "abaabaab/baabaaba")]),
    "HORSE": ("a=9a6236 b=7a4a26 w=f4eee4 m=2e1d12 n=6b4128 K=120b07 W=fbf7f0 N=22130b",
              "aammmmaa/abawwaba/aaawwaaa/KWawwaWK/aaawwaaa/abawwaaa/aaawwaaa/baawwaab",
              pair(0.2, -2.4, 4, 1.6, 2.4, 1, "a/b") + [(2.8, -1.4, 0, 2.4, 1.4, 8.4, "m"), (1.3, 4.6, -3, 5.4, 3.6, 3, "aawwaa/nnnnnn/nNnnNn")]),
    "LLAMA": ("a=e4cfa4 b=c7ad7c c=f5e8c8 n=f3e6c9 K=1a120c W=ffffff N=6d4c38 r=d03a3a t=2fa7a0",
              "cbccbccb/bcabbacb/aaaaaaaa/WKaaaaKW/aaaaaaaa/abaaaaba/aaaaaaaa/baaaaaab",
              pair(0.2, -3.2, 3.4, 1.8, 3.2, 1.6, "a/b") + [(2, 4, -2.4, 4, 3, 2.4, "nnnn/nNNn/nnnn"), (-0.6, 8, -0.6, 9.2, 1.7, 9.2, "rtrtrtr")]),
    "WOLF": ("a=d6d2ce b=b4aeaa c=ece9e6 K=15120f W=ffffff r=d32f2f i=8d8078 n=efe9e2",
             "abaaaaba/aabbbbaa/aaabbaaa/aWKaaKWa/aaaaaaaa/caaaaaac/ccaaaacc/cccccccc",
             pair(0.3, -2.2, 3, 2.2, 2.2, 1.2, "bb/bi") + [(2.2, 4.2, -2, 3.6, 3, 2, "nKKn/nnnn/nKKn"), (-0.5, 8, -0.5, 9, 1.3, 9, "r")]),
    "FOX": ("a=ee8426 b=cf6a16 w=fbf6ee k=2c1c16 K=1a100b W=ffffff",
            "abaaaaba/aaaaaaaa/aaabbaaa/aWKaaKWa/aaaaaaaa/waaaaaaw/wwaaaaww/wwwwwwww",
            pair(-0.1, -2.8, 3, 2.6, 2.8, 1.2, "kk/ak/aw") + [(2.2, 4.8, -2.4, 3.6, 2.6, 2.4, "aKKa/wwww")]),
    "OCELOT": ("a=f0cb62 b=8a5a24 w=fbf1d8 i=b8763a K=182410 G=4fc64a P=d9788a",
               "abaabaab/baabbaba/aabaabaa/GKaaaaKG/aaaaaaaa/baaaaaab/awwwwwwa/bawwwwab",
               EARS_CAT + [(2.4, 5, -1.4, 3.2, 2.2, 1.4, "wPPw/wwww")]),
    "PANDA": ("a=f7f5f0 b=dddad2 k=1f1d22 K=1f1d22 W=ffffff",
              "aaaaaaaa/aabaabaa/aKKaaKKa/KKWaaWKK/KKKaaKKK/abaaaaba/aaaaaaaa/baaaaaab",
              pair(-0.9, -1.8, 3, 2.6, 2.4, 1.6, "k") + [(2.3, 4.7, -1.3, 3.4, 2.5, 1.3, "aKKa/aaaa/aKKa")]),
    "POLAR_BEAR": ("a=f1f4f6 b=d2dade e=dbe3e8 K=17181c n=e2e9ed",
                   "aabaaaaa/aaaaabaa/aaaaaaaa/abKaaKba/aaaaaaaa/abaaaaba/aaaaaaaa/baaaaaab",
                   pair(-0.3, -1.4, 3, 1.8, 1.6, 1.3, "e") + [(1.8, 4.4, -2.4, 4.4, 3.2, 2.4, "nKKn/nKKn/nnnn")]),
    "RABBIT": ("a=c69a6b b=a67b4d w=f1e4d0 i=eab3a8 K=1b100b W=ffffff P=e8808a",
               "abaaaaba/aaaaaaaa/aabaabaa/KWaaaaWK/KKaaaaKK/waaPPaaw/wwwwwwww/awwTTwwa".replace("T", "W"),
               pair(0.6, -5.4, 3, 2, 5.4, 1.1, "aa/ai/ai/ai")),
    "BAT": ("a=5a4330 b=433122 c=745a42 i=b27a68 K=0f0a08 W=f7f1e8 E=ffb84a",
            "abaaaaba/bacaacab/aaaaaaaa/aEKaaKEa/aaabbaaa/aacKKcaa/acWccWca/babaabab",
            pair(-1.6, -3.8, 3, 3.6, 4.2, 1.1, "aaa/aia/aib") + pair(-5, 3, 5, 5, 3.4, 0.6, "bbbb/.bab/..b.")),
    "PARROT": ("a=e0332b b=b5201d w=f7f1ec y=ffd23a u=2e6fe0 K=121014 N=3b3a42",
               "abaaaaba/aaabbaaa/aaaaaaaa/wwaaaaww/wKaaaaKw/wwaaaaww/abaaaaba/yyuuuuyy",
               [(3.4, -3, 4.4, 1.2, 3, 1.2, "y/a"), (3.2, -1.8, 2, 1.6, 1.8, 1.6, "a"), (2.7, 3.4, -2.2, 2.6, 2.4, 2.2, "N"), (3.1, 5.8, -1.6, 1.8, 1.4, 1.2, "K")]),
    "IRON_GOLEM": ("a=dcd6cc b=bcb4a8 c=eeeae2 n=cbbfb0 v=5c9a3c K=5a4a40 R=d8322c",
                   "acaaaabv/aaaaaavv/bbbbbbbv/aKKaaKKa/aKRaaRKa/vaaaaaaa/vvaaaaba/avbaabaa",
                   [(3, 3.6, -2, 2, 4, 2, "n")]),
    # water
    "SQUID": ("a=3c5f86 b=2a4567 c=5a82ad K=0c1420 W=f3f8fc T=7c3f4d",
              "abaaaaba/aacaaaaa/aaaaacaa/WWaaaaWW/WKaaaaKW/aaaaaaaa/aabTTbaa/baaaaaab", TENTACLES),
    "GLOW_SQUID": ("a=2fa99e b=1c7a7c c=8df7d6 K=08302f W=eafff8 T=0f5558",
                   "acaaaaca/aaabcaaa/cabaaaac/WWaaaaWW/WKacaaKW/aaaaaaca/cabTTbaa/bacaacab", [(*b[:6], "b/c") for b in TENTACLES]),
    "DOLPHIN": ("a=8fa9c2 b=6f8aa6 w=e8eef2 K=11161c M=5d7690",
                "abaaaaba/aaaaaaaa/aabaabaa/aaaaaaaa/KKaaaaKK/waaaaaaw/wwwwwwww/wwwwwwww",
                [(3.2, -3, 4, 1.6, 3, 3, "b"), (2, 4.8, -3.4, 4, 2.4, 3.4, "aaaa/MMMM/wwww")] + pair(-2.6, 5.4, 3, 2.6, 1, 2, "b")),
    "AXOLOTL": ("a=fbb9dc b=f29bc9 g=d6458f h=b32d74 K=2a1120 M=c8568f",
                "abaaaaba/aaaaaaaa/aaaaaaaa/KKaaaaKK/KKaaaaKK/abaaaaba/aMMMMMMa/aabaabaa",
                pair(-3, 0, 4, 3, 1.1, 1, "hgg") + pair(-3.6, 3, 4, 3.6, 1.1, 1, "hgg") + pair(-3, 6, 4, 3, 1.1, 1, "hgg")
                + pair(1.2, -2.6, 4, 1.1, 2.6, 1, "h/g") + [(3.45, -3.2, 4, 1.1, 3.2, 1, "h/g")]),
    "TADPOLE": ("a=7d5b3c b=5f4229 c=9a7550 K=0f0a07 W=f1e7d2 M=3d2816",
                "abaaaaba/aacaaaaa/aaaaacaa/WWaaaaWW/WKaaaaKW/aaaaaaaa/aaMMMMaa/bccccccb",
                [(8, 2.4, 3.4, 5.2, 3.4, 0.8, "aabc/bbbb/aabc"), (3.5, -1.5, 2, 1, 1.5, 6, "b")]),
    "FROG": ("a=6fae4a b=528c35 c=8fce62 w=f0e6bd K=14160c E=f5c542 M=33591f",
             "abaaaaba/aacaacaa/abaaaaba/aaKaaKaa/aaaaaaaa/MMMMMMMM/wwwwwwww/wwwwwwww",
             pair(-0.4, -2.4, 1.4, 2.8, 2.6, 2.8, "aaa/EKE/aaa")),
    "TURTLE": ("a=4fae52 b=358a3c c=e4dc9c d=256b30 K=0e140c W=ffffff M=8d8a52",
               "dddbbddd/abaddaba/aaaaaaaa/WKaaaaKW/KKabbaKK/aaaaaaaa/MMMMMMMM/cccccccc",
               [(-2.2, 1, 9, 12.4, 7, 3, "dbddbd/bdbbdb/dbddbd")]),
    # other wild creatures
    "ALLAY": ("a=52c8f4 b=2fa4dc c=a2ecff K=0c3f66 W=f4feff M=1c7fb4",
              "ccaccacc/acaaaaca/aaaaaaaa/aKKaaKKa/aKWaaWKa/abaaaaba/aaaMMaaa/baaaaaab",
              pair(-4.4, 0.4, 6, 4.4, 5, 0.6, "ccc./.cac/..cb") + pair(0.8, -1.8, 4, 1.2, 1.8, 1.2, "c")),
    "ARMADILLO": ("a=b4705f b=8e5146 c=cf9079 n=e0a890 s=7a4238 K=1b0f0d W=fbf3ee N=5d322b",
                  "sbssbssb/bssbbssb/aaaaaaaa/aKaaaaKa/aKaaaaKa/abaaaaba/aaaaaaaa/baaaaaab",
                  pair(-1, -3, 3.4, 1.9, 3.8, 1, "cc/ca") + [(2.4, 4.6, -3, 3.2, 3, 3, "nnn/nNn/nnn"), (0.5, -1, 5, 7, 1, 3, "sbsbs")]),
    "CAMEL": ("a=e3ad5e b=c48c3e m=8a5a28 n=efc27c K=1c120a W=fffaf0 N=6b4320",
              "mmbmmbmm/ambaabma/aaaaaaaa/mmaaaamm/WKaaaaKW/aaaaaaaa/abaaaaba/baaaaaab",
              pair(-1.6, 0.4, 5, 1.8, 1.6, 1.2, "b") + [(1.6, 3.8, -3.6, 4.8, 3.8, 3.6, "nnnn/nNNn/nnnn/NNNN"), (2.4, -1.4, 1, 3.2, 1.4, 5, "m")]),
    "GOAT": ("a=ece6da b=cbc2b2 n=ded5c5 H=8d8275 J=5d544a K=17120e Y=e9b63c N=6f5b50",
             "aabaabaa/abaaaaba/aaaaaaaa/YKaaaaKY/aaaaaaaa/abaaaaba/aaaaaaaa/baaaaaab",
             pair(1, -4.4, 3, 1.5, 4.4, 1.5, "J/H/H") + pair(-2.2, 1.4, 3, 2.2, 1.3, 1.6, "b")
             + [(3, 7.4, -1.6, 2, 2.8, 1.2, "b"), (2, 4, -2.4, 4, 3.4, 2.4, "nnnn/nNNn/nnnn")]),
    "SNIFFER": ("a=a63c30 b=7f2920 m=4f8f43 l=6fb257 y=f0d28c x=d6ae62 K=140c0a W=fbf3e6 N=c96f6a",
                "mlmmlmml/amlmmlma/aamaamaa/WKaaaaKW/aaaaaaaa/abaaaaba/baaaaaab/aabaabaa",
                pair(-1.6, 1.4, 3, 1.6, 5, 2.2, "b") + [(-0.5, -1, -0.4, 9, 1.4, 8.8, "lmllml"), (0.8, 4.4, -2.8, 6.4, 3.6, 2.8, "NNNN/yyyy/xyyx")]),
}

PAL = {n: {k: "#" + v for k, v in (e.split("=") for e in c[0].split())} for n, c in CREATURES.items()}
THEME = V.T("#9fc4d2", "#e6f6fb", "#4d6f80", "#19dcef")


def poly(pts, fill, extra=""):
    return f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in pts)} Z" fill="{fill}" {extra}/>'


def cells(px, x, y, w, h):
    """Yield (x, y, width, height, letter) for horizontal runs of a pixel grid stretched over w x h."""
    rows = px.split("/")
    ch = h / len(rows)
    for j, r in enumerate(rows):
        cw, i = w / len(r), 0
        while i < len(r):
            k = i
            while k < len(r) and r[k] == r[i]:
                k += 1
            if r[i] != ".":
                yield x + i * cw, y + j * ch, (k - i) * cw, ch, r[i]
            i = k


def iso(x, y, z):
    return 18 + 8 * x + 3.75 * z, 38 + 1.5 * x + 7.75 * y - 1.75 * z


def cuboid(box, pal, sw):
    """A box in the cube view: outline, pixel front, lighter top and darker side continued from the edge pixels."""
    x, y, z, w, h, d, px = box
    rows, X, Y, B = px.split("/"), x + w, y + h, z + d
    skin = lambda c, alt: pal[c if c.islower() or len(px) < 3 else alt]
    quads = []
    if "." not in px:
        hull = [iso(x, y, z), iso(x, y, B), iso(X, y, B), iso(X, Y, B), iso(X, Y, z), iso(x, Y, z)]
        quads.append(poly(hull, V.OUT, f'stroke="{V.OUT}" stroke-width="{sw * 2}"'))
        base = next((c for c in px if c.islower()), px[0])
        n = max(1, round(d / 2))
        quads.append(poly([iso(x, y, z), iso(x, y, B), iso(X, y, B), iso(X, y, z)], V.lt(pal[base], 0.24)))
        quads.append(poly([iso(X, y, z), iso(X, y, B), iso(X, Y, B), iso(X, Y, z)], V.dk(pal[base], 0.38)))
        quads.append(poly([iso(x, y, z), iso(X, y, z), iso(X, Y, z), iso(x, Y, z)], pal[base]))
        for i, c in enumerate(rows[0]):
            cw = w / len(rows[0])
            for k in range(n):
                f = 0.2 + 0.12 * ((i * 3 + k * 5) % 7 in (0, 3)) if n > 1 else 0.28
                a, b, e, g = x + i * cw, x + (i + 1) * cw + .04, z + k * d / n, z + (k + 1) * d / n + .04
                quads.append(poly([iso(a, y, e), iso(a, y, min(g, B)), iso(min(b, X), y, min(g, B)), iso(min(b, X), y, e)], V.lt(skin(c, base), f)))
        for j, r in enumerate(rows):
            ch = h / len(rows)
            for k in range(n):
                f = 0.34 + 0.12 * ((j * 3 + k * 5) % 7 in (1, 4)) if n > 1 else 0.36
                a, b, e, g = y + j * ch, y + (j + 1) * ch + .04, z + k * d / n, z + (k + 1) * d / n + .04
                quads.append(poly([iso(X, a, e), iso(X, a, min(g, B)), iso(X, min(b, Y), min(g, B)), iso(X, min(b, Y), e)], V.dk(skin(r[-1], base), f)))
    else:  # thin shapes with holes, such as wings
        quads += [poly([iso(a, b, z), iso(a + c, b, z), iso(a + c, b + e, z), iso(a, b + e, z)], V.OUT, f'stroke="{V.OUT}" stroke-width="{sw * 2}"') for a, b, c, e, _ in cells(px, x, y, w, h)]
    front = "".join(f'<rect x="{a:.2f}" y="{b:.2f}" width="{c + .03:.2f}" height="{e + .03:.2f}" fill="{pal[l]}"/>' for a, b, c, e, l in cells(px, x, y, w, h))
    ox, oy = iso(0, 0, z)
    quads.append(f'<g transform="matrix(8 1.5 0 7.75 {ox:.2f} {oy:.2f})">{front}</g>')
    if "." not in px:
        edge = [iso(x, y, z), iso(X, y, z), iso(X, Y, z)]
        quads.append(V.HL("M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in edge), 0.45, sw * 0.5))
    return "".join(quads)


def head(name):
    _, face, extras = CREATURES[name]
    pal, cube = PAL[name], (0, 0, 0, 8, 8, 8, face)
    behind = [b for b in extras if b[0] < 0 and b[0] + b[3] <= 0.3 or b[2] >= 8 or b[1] >= 8]
    boxes = behind + [cube] + [b for b in extras if b not in behind]
    pts = [iso(x + i * w, y + j * h, z + k * d) for x, y, z, w, h, d, _ in boxes for i in (0, 1) for j in (0, 1) for k in (0, 1)]
    x0, x1, y0, y1 = min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts)
    s = min(1.12, 116 / (x1 - x0), 110 / (y1 - y0))
    body = "".join(cuboid(b, pal, (1.5 if b is cube else 1.25) / s) for b in boxes)
    return V.doc(V.G(body, f"translate({64 - s * (x0 + x1) / 2:.2f} {117 - s * y1:.2f}) scale({s:.3f})"), THEME)


def flat_face(name, cx, cy, size, faint):
    """The front view of the creature, fitted into a square around (cx, cy)."""
    _, face, extras = CREATURES[name]
    grey = lambda c: V._mix(c, (150, 178, 190), 0.42)
    pal = {k: grey(v) if faint else v for k, v in PAL[name].items()}
    boxes = sorted([(0, 0, 0, 8, 8, 8, face)] + extras, key=lambda b: (b[2] < 0, b[2] == 0, -b[2] if b[2] < 0 else 0))
    x0, x1 = min(b[0] for b in boxes), max(b[0] + b[3] for b in boxes)
    y0, y1 = min(b[1] for b in boxes), max(b[1] + b[4] for b in boxes)
    size *= 0.92 if x1 - x0 > 9.5 else 1  # wide ears and horns must stay clear of the jar shoulders
    s = min(size / (x1 - x0), size * 0.98 / (y1 - y0), size / 9)
    out = ""
    for x, y, z, w, h, d, px in boxes:
        runs = list(cells(px, x, y, w, h))
        line = "".join(f"M{a:.2f} {b:.2f}h{c:.2f}v{e:.2f}h{-c:.2f}z" for a, b, c, e, _ in runs)
        out += f'<path d="{line}" fill="{V.OUT}" stroke="{V.OUT}" stroke-width="{(2.6 if z < 0 else 4.4) / s:.2f}"/>'
        if "." not in px:
            out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{pal[next((c for c in px if c.islower()), px[0])]}"/>'
        out += "".join(f'<rect x="{a:.2f}" y="{b:.2f}" width="{c + .03:.2f}" height="{e + .03:.2f}" fill="{pal[l]}"/>' for a, b, c, e, l in runs)
    g = V.G(out, f"translate({cx - s * (x0 + x1) / 2:.2f} {cy - s * (y0 + y1) / 2:.2f}) scale({s:.3f})")
    return f'<g opacity=".72">{g}</g>' if faint else g


GLASS = "M42 27 H86 V33 C104 37 112 46 112 60 V100 C112 111 105 117 94 117 H34 C23 117 16 111 16 100 V60 C16 46 24 37 42 33 Z"


def jar(name=None, filled=False):
    glass = V.lg("jr", [(0, "#eafcff"), (0.5, "#b9dbe6"), (1, "#86aebd")])
    soul = '<radialGradient id="so" cx=".5" cy=".55" r=".62"><stop offset="0" stop-color="#e9ffff"/><stop offset=".5" stop-color="#4df0fa"/><stop offset="1" stop-color="#0a9fc4"/></radialGradient>'
    b = f"<defs>{glass}{soul}</defs>"
    if filled:
        b += V.glow(64, 74, 63) + V.P(GLASS, "url(#so)")
        b += "".join(V.HL(d, 0.75, 3, "#f2ffff") for d in ("M25 104 C20 92 32 88 26 76", "M103 102 C109 90 97 84 103 70", "M50 38 C46 44 56 46 52 51", "M78 36 C83 42 74 45 79 50"))
    else:
        b += V.P(GLASS, "url(#jr)", 3, 'fill-opacity=".5"')
    if name and not filled:
        b += '<path d="M18 103 C28 94 38 105 50 100 C62 94 72 106 84 100 C94 95 102 98 110 102 V102 C110 110 104 115.500 94 115.500 H34 C24 115.500 18 110 18 100 Z" fill="#35d3e6" opacity=".75"/>'
    if name:
        b += flat_face(name, 64, 77, 68, not filled)
    if name and not filled:
        b += V.HL("M28 110 C38 105 46 113 58 109 S80 107 90 110", 0.7, 2.5, "#d8fdff")
    b += V.HL("M23 62 C23 52 28 46 37 42", 0.9, 4.5) + V.HL("M23 72 V80", 0.8, 4) + V.HL("M105 62 V96", 0.35, 3)
    if not name:  # empty jar: only reflections
        b += V.HL("M48 60 L36 84 M62 60 L42 100", 0.5, 4) + V.HL("M30 110 H92", 0.6, 3)
    b += V.P(GLASS, "none")
    b += V.P("M46 6 Q64 2 82 6 L79 22 H49 Z", "url(#wd)") + V.HL("M52 9 Q62 6 74 8", 0.4, 2.5, "#ffe2b8")
    return V.doc(b + V.R(38, 19, 52, 11, "url(#gv)", 4) + V.HL("M43 22.500 H76", 0.7, 2), THEME)


HEADS = """ALLAY ARMADILLO AXOLOTL BAT BLAZE BOGGED BREEZE CAMEL CAVE_SPIDER CHICKEN COW DOLPHIN DROWNED ELDER_GUARDIAN ENDERMAN
EVOKER FOX FROG GHAST GLOW_SQUID GOAT GUARDIAN HORSE HUSK ILLUSIONER IRON_GOLEM LLAMA MAGMA_CUBE MOOSHROOM OCELOT PANDA PARROT
PIG PIGLIN PILLAGER POLAR_BEAR RABBIT RAVAGER SHEEP SHULKER SLIME SNIFFER SPIDER SQUID STRAY STRIDER TADPOLE TURTLE VEX VILLAGER
VINDICATOR WANDERING_TRADER WITCH WITHER ZOMBIE_VILLAGER ZOMBIFIED_PIGLIN""".split()
JARS = """BLAZE CAVE_SPIDER CHICKEN COW CREEPER DROWNED ENDERMAN ENDERMITE EVOKER FOX GHAST GUARDIAN HORSE HUSK ILLUSIONER IRON_GOLEM
LLAMA MAGMA_CUBE MOOSHROOM OCELOT PANDA PARROT PHANTOM PIG PILLAGER POLAR_BEAR RABBIT RAVAGER SHEEP SILVERFISH SKELETON SLIME SPIDER
SQUID STRAY VILLAGER VINDICATOR WITCH WITHER_SKELETON WOLF ZOMBIE_VILLAGER ZOMBIE ZOMBIFIED_PIGLIN""".split()


def draw() -> dict[str, str]:
    art = {f"{n}_HEAD": head(n) for n in HEADS}
    art["SOUL_JAR"] = jar()
    for n in JARS:
        art[f"{n}_SOUL_JAR"], art[f"FILLED_{n}_SOUL_JAR"] = jar(n), jar(n, True)
    return art
