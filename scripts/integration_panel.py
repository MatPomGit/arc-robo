"""Minimal local panel for the pinned, offline ARC Robo integration scenario."""
import json
from pathlib import Path
import queue
import subprocess
import sys
import threading

ROOT = Path(__file__).resolve().parents[1]


def run_offline():
    result = subprocess.run([sys.executable, str(ROOT / "scripts/run_integration.py"), "--mode", "offline"],
                            cwd=ROOT, capture_output=True, text=True, timeout=60)
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "Integration failed")
    return json.loads(result.stdout)


def metrics(report):
    perception = report["perception"]
    return [(f"{row['sensor_id']} ({row['modality']})", 100 * row["quality"]["valid_fraction"])
            for row in perception["frames"]], perception["pairing"]["matched"]


def main():
    import tkinter as tk
    from tkinter import ttk, filedialog, messagebox

    root = tk.Tk()
    root.title("ARC Robo | Integracja offline")
    root.geometry("540x360")
    frame = ttk.Frame(root, padding=16)
    frame.pack(fill="both", expand=True)
    ttk.Label(frame, text="RGB-D: test syntetyczny, bez ROS 2").pack(anchor="w")
    status = tk.StringVar(value="Gotowy. Wymaga pobranych submodułów.")
    ttk.Label(frame, textvariable=status, wraplength=500).pack(anchor="w", pady=8)
    results = ttk.Frame(frame)
    results.pack(fill="x")
    mailbox = queue.Queue()
    report = None

    def worker():
        try:
            mailbox.put((True, run_offline()))
        except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as exc:
            mailbox.put((False, str(exc)))

    def start():
        nonlocal report
        report = None
        for child in results.winfo_children():
            child.destroy()
        run.configure(state="disabled")
        save.configure(state="disabled")
        status.set("Test w toku...")
        threading.Thread(target=worker, daemon=True).start()
        root.after(100, poll)

    def poll():
        nonlocal report
        try:
            ok, value = mailbox.get_nowait()
        except queue.Empty:
            root.after(100, poll)
            return
        run.configure(state="normal")
        if not ok:
            status.set("FAIL: " + value)
            return
        report = value
        rows, matched = metrics(report)
        status.set(f"PASS (offline): liczba dopasowanych par: {matched}")
        for label, fraction in rows:
            ttk.Label(results, text=f"{label}: {fraction:.1f}% poprawnych próbek").pack(anchor="w")
            ttk.Progressbar(results, maximum=100, value=fraction).pack(fill="x", pady=(0, 8))
        save.configure(state="normal")

    def export():
        if report is None:
            return
        filename = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON", "*.json")])
        if filename:
            try:
                with Path(filename).open("x", encoding="utf-8") as file:
                    json.dump(report, file, indent=2, allow_nan=False)
            except OSError as exc:
                messagebox.showerror("Nie zapisano", str(exc))

    def close():
        if str(run.cget("state")) == "disabled":
            messagebox.showinfo("Test trwa", "Zakończ okno po zakończeniu testu (limit 60 s).")
        else:
            root.destroy()

    run = ttk.Button(frame, text="Uruchom test RGB-D", command=start)
    run.pack(fill="x", pady=8)
    save = ttk.Button(frame, text="Zapisz raport JSON", command=export, state="disabled")
    save.pack(fill="x")
    root.protocol("WM_DELETE_WINDOW", close)
    root.mainloop()


if __name__ == "__main__":
    main()
