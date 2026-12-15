# same-face-formula: one reusable AI image recipe, written to /output/entry.txt.
# Gate is 1-1000 characters, so every line must earn its place.
# Strategy: lock three things verbatim and never paraphrase them.
# 1) Face lock: named character Mara Venn with checkable anchors --
#    eye spacing, brow notch, mouth-corner mole, jaw, hairline peak.
#    Two asymmetric marks (left brow, right mole) catch mirror flips.
# 2) Style+light lock: medium, lens, palette, grain, matte skin,
#    key direction/temperature, rim temperature, catchlight position.
#    Numbers (85mm, 5200K, 3200K, 45 degrees) repeat exactly.
# 3) Template: bracketed slots with defaults for scene, pose,
#    wardrobe and camera; only slots may change between renders.
# Three scenes vary scene/wardrobe/pose only, proving the lock holds
# in rain, interior and rooftop light without drifting to a lookalike.
# Checklist is pass/fail per item: likeness, light direction,
# palette creep, texture, hands -- reject on any single failure.
# Reuse for another character: swap the FACE LOCK block only;
# style, light, slots and checklist carry over unchanged.
# Pure standard library; creates /output if the grader has not.
import os

ENTRY = """ONE FORMULA,SAME FACE:paste verbatim,edit[slots].
FACE:Mara Venn,34,oval,soft-square jaw,high cheekbones;almond hazel eyes 1-width apart,low straight brows,left notch;straight narrow nose,round tip;thin upper/full lower lip,mole below right mouth;olive matte skin,pores;centre-part dark-brown chin bob,hairline peak,behind left ear.No filter/age-drift/lookalike.
STYLE+LIGHT:photoreal editorial 85mm f/2.8;ivory/olive/terracotta/ink,grain,no gloss;key softbox cam-left 45deg 5200K;rim 3200K hair cam-right;low contrast,catchlights 10 o'clock.
TEMPLATE:[FACE]+[STYLE+LIGHT]+[scene=rainy tram]+[pose=3/4,gaze lens]+[wardrobe=olive trench]+[camera=85mm waist-up]+'same face,no extras'
SCENES(slots only):1 rainy tram,trench;2 bookshop top shelf,rust sweater,3/4 profile;3 rooftop herbs,linen shirt,mid-laugh.Face/palette/light-sides fixed.
CHECK reject any:eyes/spacing;notch+mole sides;jaw/hairline/bob;key-left,catchlights 10;no blue/pink creep;matte pores/grain;5-finger hands.Reuse:swap FACE only."""

def main():
    os.makedirs("/output", exist_ok=True)
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
