import os
import sys
import urllib.request

SO_FILENAME = "OK.cpython-314-aarch64-linux-android.so"
SO_URL = f"https://raw.githubusercontent.com/RAJA-CYBER420/Open-/main/{SO_FILENAME}"


def prepare_environment():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if script_dir and script_dir not in sys.path:
        sys.path.insert(0, script_dir)

    so_path = os.path.join(script_dir, SO_FILENAME)
    if not os.path.exists(so_path):
        print("[*] Downloading OK module...")
        urllib.request.urlretrieve(SO_URL, so_path)


def run_tool():
    prepare_environment()
    try:
        import OK
    except ImportError as err:
        print(f"[!] ImportError: {err}")
        print(f"[i] Python: {sys.version.split()[0]} | Required: Python 3.14 aarch64")
        sys.exit(1)

    # Agar OK import hotay hi khud menu/loop chala chuka ho to dobara na chalayein
    if getattr(OK, "_RAJA_STARTED", False):
        return

    for fn_name in (
        "startup_banner",
        "open_socials",
        "raja_approval",
        "run_security_checks",
        "BNG_71_",
    ):
        fn = getattr(OK, fn_name, None)
        if callable(fn):
            fn()


if __name__ == "__main__":
    run_tool()
