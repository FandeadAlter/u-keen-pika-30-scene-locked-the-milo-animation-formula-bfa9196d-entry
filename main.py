from pathlib import Path

ENTRY = """MILO—paste locks verbatim:
CHAR:Milo,round orange tabby,cream muzzle/belly/paws,3 brow stripes,teal eyes,nicked left ear,red collar/brass bell,2-head chibi.
STYLE:painterly 2D anime,ink outline,teal rain vs amber lantern,wet reflections,grain;16:9 eye-level,slow pan/dolly.Negative:extra limbs,changed collar/eyes,text.
TEMPLATE:CHAR+STYLE+[action/place/light]+'sheet,continuous rain'.
TOOLS:1 Flux/Midjourney --cref sheet --cw80 --sref style --sw250 --seed4217 --ar16:9.2 Runway/Kling image-to-video,first/last frame locked,5s,24fps,motion3/10,CFG7,seed4217.3 Reject drift.4 DaVinci 1080p,one LUT.
SOUND:rain loop -18dB;piano/celesta 72bpm D;lantern 220Hz hum -24dB,swells at glow;no dialogue,same mew/bell;12f crossfades.
SCENES(bracket changes):1 rainy street,awning,shake;2 puddle reflection,hears hum;3 alley chase rolling lantern;4 bridge wind dims it,Milo shields;5 relight,amber glow,rain eases;6 curled by lantern,resolve,fade.
QC:overlay sheet;stripes/collar/eyes,palette,levels fixed."""


def main() -> None:
    assert 1 <= len(ENTRY) + 1 <= 1000
    for lock in ("CHAR:", "STYLE:", "TEMPLATE:", "TOOLS:", "SOUND:", "SCENES"):
        assert lock in ENTRY, lock
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output")
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
