import glob, os, random, shutil, sys, time, tkinter as tk
from tkinter import filedialog, messagebox
import winsound

# --- THE BREEZE LANGUAGE ENGINE ---
def run_breeze_code(raw_text, output_box, win):
  output_box.config(state="normal")
  output_box.delete("1.0", tk.END)
  output_box.config(state="disabled")

  def show_text(msg):
    output_box.config(state="normal")
    output_box.insert(tk.END, str(msg) + "\n")
    output_box.see(tk.END)
    output_box.config(state="disabled")
    win.update()

  def ask_user(prompt_msg=""):
    ans_var = tk.StringVar()
    ask_win = tk.Toplevel(win)
    ask_win.title("Breeze Question")
    ask_win.geometry("320x130")
    ask_win.grab_set()

    tk.Label(
        ask_win, text=prompt_msg or "Type your answer:", font=("Arial", 11)
    ).pack(pady=10)
    entry = tk.Entry(ask_win, font=("Arial", 12), width=25)
    entry.pack(pady=5)
    entry.focus()

    def submit(event=None):
      ans_var.set(entry.get())
      ask_win.destroy()

    entry.bind("<Return>", submit)
    tk.Button(
        ask_win,
        text="OK",
        command=submit,
        bg="#2ea44f",
        fg="white",
        font=("Arial", 10, "bold"),
        width=10,
    ).pack(pady=5)
    win.wait_window(ask_win)
    return ans_var.get()

  raw_lines = [
      line.strip()
      for line in raw_text.splitlines()
      if line.strip() and not line.strip().startswith("//")
  ]
  memory, lists, tricks = {}, {}, {}

  def fill_vars(text):
    for name in sorted(memory.keys(), key=len, reverse=True):
      text = text.replace("$" + name, str(memory[name]))
    for name in sorted(lists.keys(), key=len, reverse=True):
      text = text.replace("$" + name, ", ".join(map(str, lists[name])))
    return text

  def get_val(text):
    text = fill_vars(text).strip()
    low = text.lower()
    if low.startswith("random "):
      a, b = low[7:].split(" to ")
      return random.randint(int(a), int(b))
    if low.startswith("pick from "):
      return random.choice(lists.get(text[10:].strip(), ["nothing"]))
    if low.startswith("count "):
      return len(lists.get(text[6:].strip(), []))
    try:
      return int(eval(text, {"__builtins__": None}, {}))
    except Exception:
      try:
        return float(eval(text, {"__builtins__": None}, {}))
      except Exception:
        return text

  def find_end(lines, start):
    depth = 1
    for idx in range(start + 1, len(lines)):
      word = lines[idx].split()[0].lower()
      if word in ("if", "repeat", "while", "teach"):
        depth += 1
      elif word == "end":
        depth -= 1
        if depth == 0:
          return idx
    return len(lines)

  main_lines, idx = [], 0
  while idx < len(raw_lines):
    if raw_lines[idx].lower().startswith("teach "):
      trick_name = raw_lines[idx][6:].strip().lower()
      end_idx = find_end(raw_lines, idx)
      tricks[trick_name] = raw_lines[idx + 1 : end_idx]
      idx = end_idx + 1
    else:
      main_lines.append(raw_lines[idx])
      idx += 1

  def check_cond(raw_cond):
    cond = (
        fill_vars(raw_cond)
        .replace(" is not ", " != ")
        .replace(" is ", " == ")
        .replace(" over ", " > ")
        .replace(" under ", " < ")
    )
    parts = cond.split()
    if (
        len(parts) == 3
        and not parts[0].replace(".", "").isdigit()
        and not parts[0].startswith('"')
    ):
      parts[0] = f'"{parts[0]}"'
    if (
        len(parts) == 3
        and not parts[2].replace(".", "").isdigit()
        and not parts[2].startswith('"')
    ):
      parts[2] = f'"{parts[2]}"'
    return bool(eval(" ".join(parts), {"__builtins__": None}, {}))

  def run(lines, start, end):
    i = start
    while i < end:
      line = lines[i]
      low = line.lower()

      if low.startswith("say "):
        show_text(fill_vars(line[4:]))
      elif low.startswith("popup "):
        messagebox.showinfo("Breeze", fill_vars(line[6:]))
      elif low.startswith("ask "):
        var = line[4:].strip()
        ans = ask_user(f"Enter {var}:")
        memory[var] = int(ans) if ans.isdigit() else ans
      elif low == "clear":
        output_box.config(state="normal")
        output_box.delete("1.0", tk.END)
        output_box.config(state="disabled")
      elif low == "beep":
        try:
          winsound.Beep(750, 300)
        except Exception:
          win.bell()
      elif low.startswith("wait "):
        time.sleep(float(fill_vars(line[5:])))
      elif low.startswith("set ") and " to " in low:
        var, val = line[4:].split(" to ", 1)
        memory[var.strip()] = get_val(val)
      elif low.startswith("add ") and " to " in low:
        amt, var = line[4:].split(" to ", 1)
        var = var.strip()
        if var in lists:
          lists[var].append(fill_vars(amt).strip())
        else:
          memory[var] = memory.get(var, 0) + get_val(amt)
      elif low.startswith("take ") and " from " in low:
        amt, var = line[5:].split(" from ", 1)
        var = var.strip()
        if var in lists:
          item = fill_vars(amt).strip()
          if item in lists[var]:
            lists[var].remove(item)
        else:
          memory[var] = memory.get(var, 0) - get_val(amt)
      elif low.startswith("make list "):
        lists[line[10:].strip()] = []
      elif low.startswith("save ") and " to " in low:
        what, fname = line[5:].split(" to ", 1)
        with open(fname.strip(), "w", encoding="utf-8") as f:
          f.write(str(fill_vars(what)))
      elif low.startswith("load ") and " into " in low:
        fname, var = line[5:].split(" into ", 1)
        if os.path.exists(fname.strip()):
          with open(fname.strip(), "r", encoding="utf-8") as f:
            c = f.read().strip()
            memory[var.strip()] = int(c) if c.isdigit() else c
      elif low.startswith("make folder "):
        os.makedirs(fill_vars(line[12:]).strip(), exist_ok=True)
      elif low.startswith("move all ") and " to " in low:
        pat, dst = line[9:].split(" to ", 1)
        pat, dst = fill_vars(pat).strip(), fill_vars(dst).strip()
        os.makedirs(dst, exist_ok=True)
        for fp in glob.glob(pat):
          if os.path.isfile(fp):
            shutil.move(fp, os.path.join(dst, os.path.basename(fp)))
      elif low.startswith("move ") and " to " in low:
        src, dst = line[5:].split(" to ", 1)
        src, dst = fill_vars(src).strip(), fill_vars(dst).strip()
        if os.path.exists(src):
          os.makedirs(dst, exist_ok=True)
          shutil.move(src, os.path.join(dst, os.path.basename(src)))
      elif low.startswith("rename ") and " to " in low:
        o, n = line[7:].split(" to ", 1)
        o, n = fill_vars(o).strip(), fill_vars(n).strip()
        if os.path.exists(o):
          os.rename(o, n)
      elif low.startswith("repeat "):
        times = int(get_val(line[7:].replace("times", "")))
        end_i = find_end(lines, i)
        for _ in range(times):
          run(lines, i + 1, end_i)
        i = end_i
      elif low.startswith("while "):
        end_i = find_end(lines, i)
        while check_cond(line[6:]):
          run(lines, i + 1, end_i)
        i = end_i
      elif low.startswith("if "):
        end_i = find_end(lines, i)
        if check_cond(line[3:]):
          run(lines, i + 1, end_i)
        i = end_i
      elif low.startswith("do "):
        tn = line[3:].strip().lower()
        if tn in tricks:
          run(tricks[tn], 0, len(tricks[tn]))
      elif low == "stop":
        break
      i += 1

  try:
    run(main_lines, 0, len(main_lines))
  except Exception as e:
    show_text(f"Oops! Check your code: {e}")


# --- VISUAL STUDIO WINDOW ---
win = tk.Tk()
win.title("Breeze Studio (.bz)")


win.geometry("680x560")
win.configure(bg="#1e242b")
win.title("Breeze Studio (.bz)")
try:
  base_path = getattr(sys, "_MEIPASS", os.path.abspath("."))
  win.iconbitmap(os.path.join(base_path, "logo.ico"))
except Exception:
  pass

# Top Toolbar
bar = tk.Frame(win, bg="#1e242b")
bar.pack(fill="x", padx=12, pady=10)


def open_bz():
  path = filedialog.askopenfilename(filetypes=[("Breeze Files", "*.bz")])
  if path:
    editor.delete("1.0", tk.END)
    editor.insert("1.0", open(path, encoding="utf-8").read())


def save_bz():
  path = filedialog.asksaveasfilename(
      defaultextension=".bz", filetypes=[("Breeze Files", "*.bz")]
  )
  if path:
    open(path, "w", encoding="utf-8").write(editor.get("1.0", tk.END))


tk.Button(
    bar,
    text="▶ RUN",
    command=lambda: run_breeze_code(editor.get("1.0", tk.END), output, win),
    bg="#2ea44f",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=14,
).pack(side="left")
tk.Button(
    bar,
    text="📂 Open .bz",
    command=open_bz,
    bg="#343d48",
    fg="white",
    font=("Arial", 10),
    padx=10,
).pack(side="left", padx=8)
tk.Button(
    bar,
    text="💾 Save .bz",
    command=save_bz,
    bg="#343d48",
    fg="white",
    font=("Arial", 10),
    padx=10,
).pack(side="left")

# Code Box
tk.Label(
    win,
    text="Write your Breeze code below:",
    bg="#1e242b",
    fg="#9da5b4",
    font=("Arial", 10, "bold"),
).pack(anchor="w", padx=12)
editor = tk.Text(
    win,
    height=14,
    font=("Consolas", 12),
    bg="#282c34",
    fg="#ffffff",
    insertbackground="white",
    padx=10,
    pady=10,
)
editor.pack(fill="both", expand=True, padx=12, pady=5)

# Starter Example pre-loaded for beginners
editor.insert(
    "1.0",
    "say Welcome to Breeze!\nask name\npopup Nice to meet you $name!\nrepeat"
    " 3\n    say Breeze is super easy!\nend",
)

# Output Box
tk.Label(
    win,
    text="Output:",
    bg="#1e242b",
    fg="#9da5b4",
    font=("Arial", 10, "bold"),
).pack(anchor="w", padx=12, pady=(5, 0))
output = tk.Text(
    win,
    height=8,
    font=("Consolas", 12),
    bg="#14181d",
    fg="#58d68d",
    state="disabled",
    padx=10,
    pady=10,
)
output.pack(fill="both", expand=True, padx=12, pady=(5, 12))

# If a user double-clicks a .bz file directly, load it automatically
if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
  editor.delete("1.0", tk.END)
  editor.insert("1.0", open(sys.argv[1], encoding="utf-8").read())

win.mainloop()

