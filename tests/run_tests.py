from pathlib import Path
import subprocess
import sys


def run_single_test(txt_path: Path, project_root: Path):
    vole_path = project_root / "vole.py"
    expected_path = txt_path.with_suffix(".expected")
    args_path = txt_path.with_suffix(".args")

    if not expected_path.exists():
        return "SKIP", None

    extra_args = []
    if args_path.exists():
        raw_args = args_path.read_text(encoding="utf-8").strip()
        if raw_args:
            extra_args = raw_args.split()

    cmd = [sys.executable, str(vole_path), str(txt_path), *extra_args]
    proc = subprocess.run(
        cmd,
        cwd=str(project_root),
        capture_output=True,
        text=True,
        encoding="utf-8",
    )

    actual_lines = [line.rstrip() for line in proc.stdout.splitlines()]
    expected_lines = [
        line.rstrip() for line in expected_path.read_text(encoding="utf-8").splitlines()
    ]

    max_len = max(len(actual_lines), len(expected_lines))
    for idx in range(max_len):
        act = actual_lines[idx] if idx < len(actual_lines) else "<SATIR YOK>"
        exp = expected_lines[idx] if idx < len(expected_lines) else "<SATIR YOK>"
        if act != exp:
            detail = (
                f"İlk farklı satır ({idx + 1}):\n"
                f"  Beklenen : {exp}\n"
                f"  Çıkan    : {act}"
            )
            if proc.returncode != 0 and proc.stderr.strip():
                detail += f"\n  stderr   : {proc.stderr.strip()}"
            return "FAIL", detail

    return "PASS", None


def run_all_tests(tests_dir: Path, project_root: Path) -> None:
    if not tests_dir.exists():
        print(f"Test klasörü bulunamadı: {tests_dir}")
        return

    txt_files = sorted(tests_dir.glob("*.txt"))
    pass_count = 0
    fail_count = 0
    skip_count = 0

    for txt_path in txt_files:
        status, detail = run_single_test(txt_path, project_root)
        test_name = txt_path.name
        if status == "PASS":
            pass_count += 1
            print(f"[PASS] {test_name}")
        elif status == "FAIL":
            fail_count += 1
            print(f"[FAIL] {test_name}")
            if detail:
                print(detail)
        else:
            skip_count += 1
            print(f"[SKIP] {test_name} (.expected dosyası yok)")

    print(f"\n{pass_count} PASS, {fail_count} FAIL, {skip_count} SKIP")


if __name__ == "__main__":
    tests_dir = Path(__file__).resolve().parent
    root = tests_dir.parent
    run_all_tests(tests_dir, root)