"""Lock the Character, Lock the Look - entry writer.

Writes a dense, reusable AI-video character-consistency formula
to /output/entry.txt: reference sheet and identity anchors, a shot
prompt template, continuity and voice rules, QC/export settings and
troubleshooting fixes, all with numbered steps and checkable defaults.
"""

import os

LINES = [
    "LOCK: ID verbatim/shot; only action/scene changes. Seed=repro, refs/LoRA=identity.",
    "1 SHEET(original,own voice): front/3-4/profile/back+6expr+3poses+wardrobe/prop. ID=face/mark,hair,skin,outfit,palette3hex,heads-tall,prop.",
    "2 SHOT:\"[ID]+[action/expr]+[place]+[WS/MS/CU,35mm,move]+[light5600/3200K]+[style]\" NEG:new face,morph,hair/outfit change,extra finger,text.",
    "3 CONTINUITY: LoRA20-40img CHAR1 wt.8; adapter.75,3-5refs incl.profile; img2vid ok'd 1st frame,motion.35-.55. 3-6s,24fps; wardrobe/prop-hand/screen-dir/eyeline fixed; last=next 1st,match-on-action.",
    "4 VOICE: 1 ID age/timbre/accent/pitch,140wpm. Guide 1st,lines<=12w,.3s pauses; lip<=40ms,check p/b/m. Ambience cont,music-20dB,SFX on action; -16LUFS,-1dBTP.",
    "5 QC: 1st/mid/last vs sheet; reject anchor/voice drift,<=3rerolls>shorten. Deflicker>denoise>inpaint>2x upscale post-QC,interp24fps; H.265 1080p16Mbps,AAC320k.",
    "6 FIX: profile>ref,adapter+.05; outfit>wardrobe ref,motion-.1; flicker>shorter,CFG down; lip>shift1f; bg>reuse plate.",
]


def main():
    text = "\n".join(LINES)
    assert 1 <= len(text) <= 1000, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
