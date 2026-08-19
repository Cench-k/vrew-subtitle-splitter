import os
import sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
from vrew_engine import VrewEngine

class VrewSplitterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Vrew 1줄 자막 자동 분할기 (16:9 & 폰트 170pt 맞춤)")
        self.root.geometry("640x600")
        self.root.minsize(580, 540)
        self.root.configure(bg="#f8fafc")

        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.primary_color = "#3b82f6"
        self.primary_hover = "#2563eb"
        self.bg_color = "#f8fafc"
        self.card_bg = "#ffffff"
        self.text_main = "#0f172a"
        self.text_muted = "#64748b"

        self.input_file_path = tk.StringVar()
        self.char_limit = tk.IntVar(value=18) # 16:9 폰트 170pt 가독성 최적 추천값: 18자
        self.status_msg = tk.StringVar(value="Vrew 프로젝트 파일(.vrew)을 선택해 주세요.")
        self.last_output_path = None

        self._build_ui()

        if len(sys.argv) > 1 and sys.argv[1].endswith(".vrew"):
            self.input_file_path.set(sys.argv[1])
            self.status_msg.set(f"파일 준비 완료: {os.path.basename(sys.argv[1])}")

    def _build_ui(self):
        header_frame = tk.Frame(self.root, bg="#1e293b", padx=20, pady=18)
        header_frame.pack(fill="x")

        title_lbl = tk.Label(
            header_frame, 
            text="🎬 Vrew 1줄 자막 자동 분할기", 
            font=("Pretendard", 16, "bold"), 
            fg="#ffffff", 
            bg="#1e293b"
        )
        title_lbl.pack(anchor="w")

        desc_lbl = tk.Label(
            header_frame, 
            text="16:9 화면에서 2줄로 넘치지 않고 1줄에 꽉 차게 자연스러운 호흡으로 분할합니다.", 
            font=("Pretendard", 9), 
            fg="#94a3b8", 
            bg="#1e293b"
        )
        desc_lbl.pack(anchor="w", pady=(4, 0))

        main_container = tk.Frame(self.root, bg=self.bg_color, padx=20, pady=16)
        main_container.pack(fill="both", expand=True)

        # 1. 파일 선택
        file_card = tk.LabelFrame(
            main_container, 
            text=" 1. .vrew 파일 선택 ", 
            font=("Pretendard", 10, "bold"), 
            fg=self.text_main, 
            bg=self.card_bg, 
            padx=15, 
            pady=12,
            relief="groove"
        )
        file_card.pack(fill="x", pady=(0, 14))

        file_row = tk.Frame(file_card, bg=self.card_bg)
        file_row.pack(fill="x")

        self.file_entry = tk.Entry(
            file_row, 
            textvariable=self.input_file_path, 
            font=("Pretendard", 10), 
            bg="#f1f5f9", 
            fg=self.text_main, 
            relief="solid", 
            bd=1
        )
        self.file_entry.pack(side="left", fill="x", expand=True, ipady=5, padx=(0, 8))

        browse_btn = tk.Button(
            file_row, 
            text="파일 찾기...", 
            font=("Pretendard", 9, "bold"), 
            bg="#e2e8f0", 
            fg="#334155", 
            relief="flat", 
            padx=12, 
            pady=5, 
            cursor="hand2",
            command=self._browse_file
        )
        browse_btn.pack(side="right")

        # 2. 글자 수 설정
        setting_card = tk.LabelFrame(
            main_container, 
            text=" 2. 1줄 최대 글자 수 설정 (16:9 폰트 170pt 맞춤) ", 
            font=("Pretendard", 10, "bold"), 
            fg=self.text_main, 
            bg=self.card_bg, 
            padx=15, 
            pady=12,
            relief="groove"
        )
        setting_card.pack(fill="x", pady=(0, 14))

        slider_row = tk.Frame(setting_card, bg=self.card_bg)
        slider_row.pack(fill="x", pady=(4, 8))

        self.char_slider = tk.Scale(
            slider_row, 
            from_=10, 
            to=26, 
            orient="horizontal", 
            variable=self.char_limit, 
            bg=self.card_bg, 
            highlightthickness=0, 
            font=("Pretendard", 10, "bold"),
            fg=self.primary_color,
            troughcolor="#e2e8f0",
            command=self._on_slider_change
        )
        self.char_slider.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.char_display_lbl = tk.Label(
            slider_row, 
            text="18 자", 
            font=("Pretendard", 12, "bold"), 
            fg=self.primary_color, 
            bg=self.card_bg,
            width=6
        )
        self.char_display_lbl.pack(side="right")

        preset_row = tk.Frame(setting_card, bg=self.card_bg)
        preset_row.pack(fill="x")

        preset_lbl = tk.Label(
            preset_row, 
            text="💡 빠른 선택:", 
            font=("Pretendard", 9), 
            fg=self.text_muted, 
            bg=self.card_bg
        )
        preset_lbl.pack(side="left", padx=(0, 6))

        presets = [
            ("14자 (짧은 호흡)", 14),
            ("16자 (적정/안전)", 16),
            ("18자 (1줄 꽉 찬 최적)", 18),
            ("20자 (넓은 화면)", 20)
        ]
        for p_label, p_val in presets:
            btn = tk.Button(
                preset_row, 
                text=p_label, 
                font=("Pretendard", 8), 
                bg="#f1f5f9", 
                fg="#475569", 
                activebackground="#e2e8f0",
                relief="flat", 
                padx=8, 
                pady=3, 
                cursor="hand2",
                command=lambda v=p_val: self._set_preset(v)
            )
            btn.pack(side="left", padx=3)

        # 3. 변환 버튼
        self.convert_btn = tk.Button(
            main_container, 
            text="✨ 1줄 자막으로 자동 변환 시작", 
            font=("Pretendard", 12, "bold"), 
            bg=self.primary_color, 
            fg="#ffffff", 
            activebackground=self.primary_hover,
            activeforeground="#ffffff",
            relief="flat", 
            pady=10, 
            cursor="hand2",
            command=self._start_conversion
        )
        self.convert_btn.pack(fill="x", pady=(4, 14))

        # 4. 결과 로그
        log_card = tk.LabelFrame(
            main_container, 
            text=" 3. 처리 결과 및 로그 ", 
            font=("Pretendard", 10, "bold"), 
            fg=self.text_main, 
            bg=self.card_bg, 
            padx=12, 
            pady=10,
            relief="groove"
        )
        log_card.pack(fill="both", expand=True)

        self.log_text = tk.Text(
            log_card, 
            height=6, 
            font=("Consolas", 9), 
            bg="#f8fafc", 
            fg="#334155", 
            relief="solid", 
            bd=1,
            wrap="word"
        )
        self.log_text.pack(fill="both", expand=True, pady=(0, 6))

        bottom_row = tk.Frame(log_card, bg=self.card_bg)
        bottom_row.pack(fill="x")

        self.status_lbl = tk.Label(
            bottom_row, 
            textvariable=self.status_msg, 
            font=("Pretendard", 9), 
            fg=self.text_muted, 
            bg=self.card_bg
        )
        self.status_lbl.pack(side="left", anchor="w")

        self.open_folder_btn = tk.Button(
            bottom_row, 
            text="📁 결과 폴더 열기", 
            font=("Pretendard", 9), 
            bg="#e2e8f0", 
            fg="#334155", 
            relief="flat", 
            padx=10, 
            pady=3, 
            cursor="hand2",
            state="disabled",
            command=self._open_output_folder
        )
        self.open_folder_btn.pack(side="right")

    def _on_slider_change(self, val):
        self.char_display_lbl.config(text=f"{val} 자")

    def _set_preset(self, val):
        self.char_limit.set(val)
        self.char_display_lbl.config(text=f"{val} 자")

    def _browse_file(self):
        file_path = filedialog.askopenfilename(
            title="Vrew 프로젝트 파일(.vrew) 선택",
            filetypes=[("Vrew Project", "*.vrew"), ("All Files", "*.*")]
        )
        if file_path:
            self.input_file_path.set(file_path)
            self.status_msg.set(f"파일 선택됨: {os.path.basename(file_path)}")
            self._log(f"선택된 파일: {file_path}")

    def _log(self, text):
        self.log_text.insert("end", text + "\n")
        self.log_text.see("end")

    def _start_conversion(self):
        in_path = self.input_file_path.get().strip()
        if not in_path or not os.path.exists(in_path):
            messagebox.showwarning("파일 없음", "올바른 .vrew 파일을 선택해 주세요.")
            return

        limit = self.char_limit.get()
        self.convert_btn.config(state="disabled", text="⏳ 변환 처리 중...")
        self.status_msg.set("1줄 분할 작업 진행 중...")

        threading.Thread(target=self._run_process, args=(in_path, limit), daemon=True).start()

    def _run_process(self, in_path, limit):
        try:
            self._log(f"\n[작업 시작] 1줄 최대 글자 수: {limit}자 기준")
            engine = VrewEngine(max_chars_per_line=limit)
            out_path, stats = engine.split_vrew_file(in_path)

            self.last_output_path = out_path
            self._log(f"✔ 변환 완료!")
            self._log(f"  - 원본 클립 수: {stats['original_clips']}개")
            self._log(f"  - 분할된 클립 수: {stats['result_clips']}개")
            self._log(f"  - 분할 발생 횟수: {stats['split_count']}회")
            self._log(f"  - 결과 파일: {out_path}\n")

            self.root.after(0, self._on_success, out_path, stats)
        except Exception as e:
            self._log(f"❌ 오류 발생: {str(e)}")
            self.root.after(0, self._on_error, str(e))

    def _on_success(self, out_path, stats):
        self.convert_btn.config(state="normal", text="✨ 1줄 자막으로 자동 변환 시작")
        self.status_msg.set("변환이 성공적으로 완료되었습니다!")
        self.open_folder_btn.config(state="normal")
        messagebox.showinfo("변환 완료", f"성공적으로 1줄 자막 변환이 완료되었습니다!\n\n클립 수: {stats['original_clips']}개 ➜ {stats['result_clips']}개\n\n결과 파일:\n{os.path.basename(out_path)}")

    def _on_error(self, err_msg):
        self.convert_btn.config(state="normal", text="✨ 1줄 자막으로 자동 변환 시작")
        self.status_msg.set("오류가 발생했습니다.")
        messagebox.showerror("변환 오류", f"처리 중 오류가 발생했습니다:\n{err_msg}")

    def _open_output_folder(self):
        if self.last_output_path and os.path.exists(self.last_output_path):
            folder = os.path.dirname(os.path.abspath(self.last_output_path))
            os.system(f'explorer "{folder}"')

def main():
    root = tk.Tk()
    app = VrewSplitterApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
