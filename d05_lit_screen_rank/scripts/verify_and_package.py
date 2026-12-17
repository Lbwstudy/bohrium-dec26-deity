import argparse, json, pathlib

def main():
    ap = argparse.ArgumentParser(description="Verify screening output")
    ap.add_argument("--output", required=True)
    args = ap.parse_args()
    data = json.loads(pathlib.Path(args.output).read_text(encoding="utf-8"))
    assert "included" in data and "excluded" in data
    print(json.dumps({"verified": True}))

if __name__ == "__main__":
    main()
