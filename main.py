from pathlib import Path

TEXT = "Dear future me, I told Mom I'd help with her pilgrimage deposit after my position doubled. It halved. She said, \"God knows the timing,\" and squeezed my hand like I was the one hurting. Her grace undid me. Now sacred promises get funded first, in cash, before any trade. Years from now, if she's packing that white bag, help her fold. That will be my real profit. — Past you"

def main() -> None:
    assert 1 <= len(TEXT) <= 500, f"entry length out of range: {len(TEXT)}"
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Write exactly the letter text, with no trailing newline added.
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} chars ({len(TEXT.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
