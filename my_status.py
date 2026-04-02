import subprocess
from datetime import datetime


def run(cmd: str):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return p.stdout.strip(), p.stderr.strip(), p.returncode


def main():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    out, err, code = run("python3 -m src.main summary")

    report_header = f"[{now}] claw-code status\n" + "=" * 40 + "\n"

    if code == 0:
        report_body = out
        print(out[:2000])
    else:
        report_body = f"ERROR: {err}"
        print(report_body)

    with open("status_report.txt", "w", encoding="utf-8") as f:
        f.write(report_header)
        f.write(report_body)

    print("\n已生成 status_report.txt")


if __name__ == "__main__":
    main()
