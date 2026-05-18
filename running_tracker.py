import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
from datetime import datetime

DATA_FILE = "workouts.json"

WORKOUT_TYPES = [
    "Длинная",
    "Темповая",
    "Прогрессивная",
    "Интервальная",
    "Восстановительная",
    "Лёгкая",
    "Фартлек",
    "Соревнование",
]

TYPE_COLORS = {
    "Длинная":           "#cce5ff",   # синий
    "Темповая":          "#fff3cd",   # жёлтый
    "Прогрессивная":     "#d4edda",   # зелёный
    "Интервальная":      "#f8d7da",   # красный
    "Восстановительная": "#e2e3e5",   # серый
    "Лёгкая":            "#d1ecf1",   # голубой
    "Фартлек":           "#ffeeba",   # оранжевый
    "Соревнование":      "#f5c6cb",   # розовый
}

COLUMNS = ("date", "type", "distance", "time", "cadence", "hr_min", "hr_max")
COL_LABELS = {
    "date":     "Дата",
    "type":     "Вид тренировки",
    "distance": "Дистанция (км)",
    "time":     "Время",
    "cadence":  "Каденс (шаг/мин)",
    "hr_min":   "Пульс мин",
    "hr_max":   "Пульс макс",
}


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_data(workouts):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(workouts, f, ensure_ascii=False, indent=2)


class WorkoutDialog(tk.Toplevel):
    def __init__(self, parent, title, workout=None):
        super().__init__(parent)
        self.title(title)
        self.resizable(False, False)
        self.result = None
        self.grab_set()

        pad = {"padx": 10, "pady": 5}

        fields_frame = tk.Frame(self, bg="#f8f9fa")
        fields_frame.pack(fill="both", expand=True, padx=20, pady=15)

        tk.Label(fields_frame, text="Дата (ДД.ММ.ГГГГ):", bg="#f8f9fa", anchor="w").grid(
            row=0, column=0, sticky="w", **pad)
        self.date_var = tk.StringVar(value=workout["date"] if workout else datetime.now().strftime("%d.%m.%Y"))
        tk.Entry(fields_frame, textvariable=self.date_var, width=20).grid(row=0, column=1, sticky="ew", **pad)

        tk.Label(fields_frame, text="Вид тренировки:", bg="#f8f9fa", anchor="w").grid(
            row=1, column=0, sticky="w", **pad)
        self.type_var = tk.StringVar(value=workout["type"] if workout else WORKOUT_TYPES[0])
        ttk.Combobox(fields_frame, textvariable=self.type_var, values=WORKOUT_TYPES,
                     state="readonly", width=22).grid(row=1, column=1, sticky="ew", **pad)

        tk.Label(fields_frame, text="Дистанция (км):", bg="#f8f9fa", anchor="w").grid(
            row=2, column=0, sticky="w", **pad)
        self.distance_var = tk.StringVar(value=workout.get("distance", "") if workout else "")
        tk.Entry(fields_frame, textvariable=self.distance_var, width=20).grid(row=2, column=1, sticky="ew", **pad)

        tk.Label(fields_frame, text="Время (ЧЧ:ММ:СС):", bg="#f8f9fa", anchor="w").grid(
            row=3, column=0, sticky="w", **pad)
        self.time_var = tk.StringVar(value=workout.get("time", "") if workout else "")
        tk.Entry(fields_frame, textvariable=self.time_var, width=20).grid(row=3, column=1, sticky="ew", **pad)

        tk.Label(fields_frame, text="Каденс (шаг/мин):", bg="#f8f9fa", anchor="w").grid(
            row=4, column=0, sticky="w", **pad)
        self.cadence_var = tk.StringVar(value=workout.get("cadence", "") if workout else "")
        tk.Entry(fields_frame, textvariable=self.cadence_var, width=20).grid(row=4, column=1, sticky="ew", **pad)

        tk.Label(fields_frame, text="Пульс мин (уд/мин):", bg="#f8f9fa", anchor="w").grid(
            row=5, column=0, sticky="w", **pad)
        self.hr_min_var = tk.StringVar(value=workout.get("hr_min", "") if workout else "")
        tk.Entry(fields_frame, textvariable=self.hr_min_var, width=20).grid(row=5, column=1, sticky="ew", **pad)

        tk.Label(fields_frame, text="Пульс макс (уд/мин):", bg="#f8f9fa", anchor="w").grid(
            row=6, column=0, sticky="w", **pad)
        self.hr_max_var = tk.StringVar(value=workout.get("hr_max", "") if workout else "")
        tk.Entry(fields_frame, textvariable=self.hr_max_var, width=20).grid(row=6, column=1, sticky="ew", **pad)

        btn_frame = tk.Frame(self, bg="#f8f9fa")
        btn_frame.pack(fill="x", padx=20, pady=(0, 15))
        tk.Button(btn_frame, text="Сохранить", bg="#28a745", fg="white", relief="flat",
                  padx=12, pady=5, command=self._save).pack(side="right", padx=4)
        tk.Button(btn_frame, text="Отмена", bg="#6c757d", fg="white", relief="flat",
                  padx=12, pady=5, command=self.destroy).pack(side="right", padx=4)

        self.configure(bg="#f8f9fa")
        self.center(parent)

    def center(self, parent):
        self.update_idletasks()
        pw, ph = parent.winfo_width(), parent.winfo_height()
        px, py = parent.winfo_rootx(), parent.winfo_rooty()
        w, h = self.winfo_width(), self.winfo_height()
        self.geometry(f"+{px + (pw - w) // 2}+{py + (ph - h) // 2}")

    def _save(self):
        try:
            datetime.strptime(self.date_var.get().strip(), "%d.%m.%Y")
        except ValueError:
            messagebox.showerror("Ошибка", "Неверный формат даты. Используйте ДД.ММ.ГГГГ", parent=self)
            return

        dist = self.distance_var.get().strip()
        if dist:
            try:
                float(dist.replace(",", "."))
            except ValueError:
                messagebox.showerror("Ошибка", "Дистанция должна быть числом", parent=self)
                return

        time_str = self.time_var.get().strip()
        if time_str:
            parts = time_str.split(":")
            if not (len(parts) in (2, 3) and all(p.isdigit() for p in parts)):
                messagebox.showerror("Ошибка", "Формат времени: ЧЧ:ММ:СС или ММ:СС", parent=self)
                return

        for label, var in [("Каденс", self.cadence_var), ("Пульс мин", self.hr_min_var), ("Пульс макс", self.hr_max_var)]:
            v = var.get().strip()
            if v:
                try:
                    int(v)
                except ValueError:
                    messagebox.showerror("Ошибка", f"{label} должен быть целым числом", parent=self)
                    return

        self.result = {
            "date":     self.date_var.get().strip(),
            "type":     self.type_var.get().strip(),
            "distance": dist,
            "time":     time_str,
            "cadence":  self.cadence_var.get().strip(),
            "hr_min":   self.hr_min_var.get().strip(),
            "hr_max":   self.hr_max_var.get().strip(),
        }
        self.destroy()


class RunningTracker(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Журнал беговых тренировок")
        self.geometry("1000x600")
        self.minsize(800, 400)
        self.configure(bg="#f8f9fa")
        self.workouts = load_data()
        self._build_ui()
        self._refresh_table()

    def _build_ui(self):
        # Header
        header = tk.Frame(self, bg="#343a40", height=50)
        header.pack(fill="x")
        tk.Label(header, text="🏃 Журнал беговых тренировок", font=("Segoe UI", 14, "bold"),
                 bg="#343a40", fg="white").pack(side="left", padx=15, pady=10)

        # Toolbar
        toolbar = tk.Frame(self, bg="#e9ecef", pady=6)
        toolbar.pack(fill="x", padx=10, pady=(6, 0))
        btn_style = {"relief": "flat", "padx": 10, "pady": 4, "font": ("Segoe UI", 9)}
        tk.Button(toolbar, text="+ Добавить", bg="#28a745", fg="white",
                  command=self.add_workout, **btn_style).pack(side="left", padx=4)
        tk.Button(toolbar, text="✏ Изменить", bg="#007bff", fg="white",
                  command=self.edit_workout, **btn_style).pack(side="left", padx=4)
        tk.Button(toolbar, text="🗑 Удалить", bg="#dc3545", fg="white",
                  command=self.delete_workout, **btn_style).pack(side="left", padx=4)
        tk.Button(toolbar, text="📊 Статистика", bg="#6f42c1", fg="white",
                  command=self.show_stats, **btn_style).pack(side="left", padx=4)
        tk.Button(toolbar, text="💾 Экспорт CSV", bg="#17a2b8", fg="white",
                  command=self.export_csv, **btn_style).pack(side="right", padx=4)

        # Legend
        legend_frame = tk.Frame(self, bg="#f8f9fa")
        legend_frame.pack(fill="x", padx=14, pady=4)
        tk.Label(legend_frame, text="Цвета:", bg="#f8f9fa", font=("Segoe UI", 8)).pack(side="left")
        for wtype, color in TYPE_COLORS.items():
            lbl = tk.Label(legend_frame, text=f" {wtype} ", bg=color,
                           font=("Segoe UI", 7), relief="groove", bd=1)
            lbl.pack(side="left", padx=2)

        # Table
        table_frame = tk.Frame(self)
        table_frame.pack(fill="both", expand=True, padx=10, pady=6)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", rowheight=26, font=("Segoe UI", 9))
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"), background="#343a40", foreground="white")
        style.map("Treeview", background=[("selected", "#0d6efd")])

        for wtype, color in TYPE_COLORS.items():
            safe = wtype.replace(" ", "_")
            style.configure(f"{safe}.Treeview", background=color)

        self.tree = ttk.Treeview(table_frame, columns=COLUMNS, show="headings", selectmode="browse")
        widths = {"date": 100, "type": 160, "distance": 110, "time": 90, "cadence": 120, "hr_min": 90, "hr_max": 90}
        for col in COLUMNS:
            self.tree.heading(col, text=COL_LABELS[col],
                              command=lambda c=col: self._sort_by(c))
            self.tree.column(col, width=widths[col], anchor="center")

        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        self.tree.pack(side="left", fill="both", expand=True)
        vsb.pack(side="right", fill="y")

        self.tree.bind("<Double-1>", lambda e: self.edit_workout())

        # Status bar
        self.status_var = tk.StringVar()
        tk.Label(self, textvariable=self.status_var, bg="#343a40", fg="#adb5bd",
                 font=("Segoe UI", 8), anchor="w").pack(fill="x", side="bottom")

        # tag colors
        for wtype, color in TYPE_COLORS.items():
            self.tree.tag_configure(wtype, background=color)

    def _refresh_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for w in self.workouts:
            values = (w["date"], w["type"], w.get("distance", ""), w.get("time", ""),
                      w.get("cadence", ""), w.get("hr_min", ""), w.get("hr_max", ""))
            tag = w["type"] if w["type"] in TYPE_COLORS else ""
            self.tree.insert("", "end", values=values, tags=(tag,))
        count = len(self.workouts)
        total_km = sum(float(w["distance"].replace(",", ".")) for w in self.workouts if w.get("distance"))
        self.status_var.set(f"  Тренировок: {count}   |   Суммарная дистанция: {total_km:.1f} км")

    def _sort_by(self, col):
        idx = COLUMNS.index(col)
        try:
            self.workouts.sort(key=lambda w: (float(list(w.values())[idx].replace(",", ".")) if list(w.values())[idx] else 0), reverse=False)
        except (ValueError, IndexError):
            self.workouts.sort(key=lambda w: list(w.values())[idx])
        self._refresh_table()

    def add_workout(self):
        dlg = WorkoutDialog(self, "Добавить тренировку")
        self.wait_window(dlg)
        if dlg.result:
            self.workouts.append(dlg.result)
            save_data(self.workouts)
            self._refresh_table()

    def _selected_index(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showinfo("Выберите тренировку", "Сначала выберите строку в таблице.")
            return None
        return self.tree.index(sel[0])

    def edit_workout(self):
        idx = self._selected_index()
        if idx is None:
            return
        dlg = WorkoutDialog(self, "Изменить тренировку", workout=self.workouts[idx])
        self.wait_window(dlg)
        if dlg.result:
            self.workouts[idx] = dlg.result
            save_data(self.workouts)
            self._refresh_table()

    def delete_workout(self):
        idx = self._selected_index()
        if idx is None:
            return
        w = self.workouts[idx]
        if messagebox.askyesno("Удалить", f"Удалить тренировку {w['date']} — {w['type']}?"):
            self.workouts.pop(idx)
            save_data(self.workouts)
            self._refresh_table()

    def show_stats(self):
        if not self.workouts:
            messagebox.showinfo("Статистика", "Нет данных для анализа.")
            return

        total_km = sum(float(w["distance"].replace(",", ".")) for w in self.workouts if w.get("distance"))
        by_type = {}
        for w in self.workouts:
            by_type.setdefault(w["type"], {"count": 0, "km": 0.0})
            by_type[w["type"]]["count"] += 1
            if w.get("distance"):
                by_type[w["type"]]["km"] += float(w["distance"].replace(",", "."))

        hr_min_vals = [int(w["hr_min"]) for w in self.workouts if w.get("hr_min")]
        hr_max_vals = [int(w["hr_max"]) for w in self.workouts if w.get("hr_max")]
        cad_vals = [int(w["cadence"]) for w in self.workouts if w.get("cadence")]

        lines = [f"Всего тренировок: {len(self.workouts)}",
                 f"Суммарная дистанция: {total_km:.1f} км",
                 f"Средняя дистанция: {total_km/len(self.workouts):.2f} км",
                 ""]
        if hr_min_vals:
            lines.append(f"Пульс мин — среднее: {sum(hr_min_vals)//len(hr_min_vals)} уд/мин")
        if hr_max_vals:
            lines.append(f"Пульс макс — среднее: {sum(hr_max_vals)//len(hr_max_vals)} уд/мин")
        if cad_vals:
            lines.append(f"Каденс — среднее: {sum(cad_vals)//len(cad_vals)} шаг/мин")
        lines.append("")
        lines.append("По видам:")
        for t, d in sorted(by_type.items(), key=lambda x: -x[1]["count"]):
            lines.append(f"  {t}: {d['count']} тр. / {d['km']:.1f} км")

        win = tk.Toplevel(self)
        win.title("Статистика")
        win.configure(bg="#f8f9fa")
        win.resizable(False, False)
        tk.Label(win, text="Статистика тренировок", font=("Segoe UI", 11, "bold"),
                 bg="#343a40", fg="white").pack(fill="x", pady=0)
        text = tk.Text(win, font=("Segoe UI", 10), bg="#f8f9fa", relief="flat",
                       width=45, height=len(lines) + 2, state="normal")
        text.insert("1.0", "\n".join(lines))
        text.configure(state="disabled")
        text.pack(padx=20, pady=15)
        tk.Button(win, text="Закрыть", command=win.destroy, bg="#6c757d", fg="white",
                  relief="flat", padx=10, pady=4).pack(pady=(0, 12))

    def export_csv(self):
        path = filedialog.asksaveasfilename(defaultextension=".csv",
                                            filetypes=[("CSV файлы", "*.csv")],
                                            title="Сохранить как CSV")
        if not path:
            return
        import csv
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=list(COL_LABELS.values()))
            writer.writeheader()
            for w in self.workouts:
                writer.writerow({
                    "Дата": w["date"], "Вид тренировки": w["type"],
                    "Дистанция (км)": w.get("distance", ""), "Время": w.get("time", ""),
                    "Каденс (шаг/мин)": w.get("cadence", ""), "Пульс мин": w.get("hr_min", ""),
                    "Пульс макс": w.get("hr_max", ""),
                })
        messagebox.showinfo("Экспорт", f"Файл сохранён:\n{path}")


if __name__ == "__main__":
    app = RunningTracker()
    app.mainloop()
