import argparse, json
from .analyzer import analyze_apk

def main():
    parser = argparse.ArgumentParser(description="Offline APK inventory; never executes the app")
    parser.add_argument("apk", help="Path to APK you are permitted to inspect")
    parser.add_argument("--output", help="Write JSON report to this path")
    args = parser.parse_args()
    report = analyze_apk(args.apk)
    rendered = json.dumps(report, indent=2)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle: handle.write(rendered + "\n")
    print(rendered)

if __name__ == "__main__": main()
