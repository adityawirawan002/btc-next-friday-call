import os

CALL = "BTC closes Friday Dec 18 at $49,400: Dec 16 FOMC rate clarity sparks dealer short-covering into thin year-end books toward the $50k call wall."


def main():
    assert 1 <= len(CALL) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CALL + "\n")


if __name__ == "__main__":
    main()
