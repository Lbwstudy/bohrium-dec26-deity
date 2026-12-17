import argparse, json, pathlib

def main():
    ap = argparse.ArgumentParser(description="Validate literature screening input")
    ap.add_argument("--input", required=True)
    args = ap.parse_args()
    p = pathlib.Path(args.input)
    assert p.exists(), f"Missing input: {p}"
    print(json.dumps({"ok": True, "input": str(p)}))

if __name__ == "__main__":
    main()
