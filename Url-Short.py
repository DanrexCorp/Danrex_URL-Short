import tkinter as tk
from tkinter import ttk, messagebox
import urllib.request
import urllib.parse
import urllib.error
import json
import re
import threading


class DanrexShort:
    def __init__(self, root):
        self.root = root
        self.root.title("Danrex Short - Профессиональный сокращатель ссылок")
        self.root.geometry("680x620")
        self.root.minsize(600, 450)
        self.root.configure(bg='#0a0a0a')

        # Центрируем окно
        self.center_window()

        # Переменные
        self.short_url = ""
        self.is_shortening = False

        # Расширенная цветовая схема
        self.colors = {
            'bg': '#0a0a0a',
            'bg_secondary': '#141414',
            'bg_tertiary': '#1a1a1a',
            'fg': '#e0e0e0',
            'fg_secondary': '#a0a0a0',
            'accent': '#00ff88',
            'accent_dark': '#00cc6a',
            'error': '#ff4444',
            'warning': '#ffaa00',
            'success': '#00ff88',
            'border': '#2a2a2a',
            'input_bg': '#1e1e1e'
        }

        # Создаем интерфейс
        self.create_widgets()
        self.setup_hover_effects()

    def center_window(self):
        """Центрирует окно на экране"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def setup_hover_effects(self):
        """Настройка эффектов наведения"""

        def on_enter(event, button, color):
            button['background'] = color

        def on_leave(event, button, color):
            button['background'] = color

        self.shorten_btn.bind("<Enter>", lambda e: on_enter(e, self.shorten_btn, self.colors['accent_dark']))
        self.shorten_btn.bind("<Leave>", lambda e: on_leave(e, self.shorten_btn, self.colors['accent']))
        self.copy_btn.bind("<Enter>", lambda e: on_enter(e, self.copy_btn, self.colors['bg_tertiary']))
        self.copy_btn.bind("<Leave>", lambda e: on_leave(e, self.copy_btn, self.colors['bg_secondary']))
        self.clear_btn.bind("<Enter>", lambda e: on_enter(e, self.clear_btn, self.colors['bg_tertiary']))
        self.clear_btn.bind("<Leave>", lambda e: on_leave(e, self.clear_btn, self.colors['bg_secondary']))

    def create_widgets(self):
        # Главный контейнер
        main_frame = tk.Frame(self.root, bg=self.colors['bg'])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)

        # Декоративная линия
        top_line = tk.Frame(main_frame, bg=self.colors['accent'], height=3)
        top_line.pack(fill=tk.X, pady=(0, 30))

        # Заголовок
        title_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        title_frame.pack(fill=tk.X, pady=(0, 30))

        icon_label = tk.Label(title_frame, text="🔗", font=('Segoe UI', 48), bg=self.colors['bg'],
                              fg=self.colors['accent'])
        icon_label.pack(side=tk.LEFT, padx=(0, 15))

        title_text_frame = tk.Frame(title_frame, bg=self.colors['bg'])
        title_text_frame.pack(side=tk.LEFT)

        title_label = tk.Label(title_text_frame, text="Danrex Short", font=('Segoe UI', 28, 'bold'),
                               bg=self.colors['bg'], fg=self.colors['accent'])
        title_label.pack(anchor=tk.W)

        subtitle_label = tk.Label(title_text_frame,
                                  text="Профессиональный сокращатель ссылок с мгновенным копированием",
                                  font=('Segoe UI', 10), bg=self.colors['bg'], fg=self.colors['fg_secondary'])
        subtitle_label.pack(anchor=tk.W)

        # Карточка ввода
        input_card = tk.Frame(main_frame, bg=self.colors['bg_secondary'], relief=tk.FLAT, bd=1,
                              highlightbackground=self.colors['border'], highlightthickness=1)
        input_card.pack(fill=tk.X, pady=(0, 20))

        input_inner = tk.Frame(input_card, bg=self.colors['bg_secondary'])
        input_inner.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        input_label_frame = tk.Frame(input_inner, bg=self.colors['bg_secondary'])
        input_label_frame.pack(fill=tk.X, pady=(0, 10))

        input_label = tk.Label(input_label_frame, text="📎 Введите длинную ссылку", font=('Segoe UI', 11, 'bold'),
                               bg=self.colors['bg_secondary'], fg=self.colors['fg'])
        input_label.pack(side=tk.LEFT)

        self.char_count_label = tk.Label(input_label_frame, text="0 символов", font=('Segoe UI', 9, 'bold'),
                                         bg=self.colors['bg_secondary'], fg=self.colors['accent'])
        self.char_count_label.pack(side=tk.RIGHT)

        self.url_entry = tk.Text(input_inner, height=4, font=('Consolas', 11), bg=self.colors['input_bg'],
                                 fg=self.colors['fg'], relief=tk.FLAT, wrap=tk.WORD, padx=15, pady=12,
                                 insertbackground=self.colors['accent'], selectbackground=self.colors['accent'],
                                 highlightthickness=1, highlightcolor=self.colors['accent'],
                                 highlightbackground=self.colors['border'])
        self.url_entry.pack(fill=tk.X)
        self.url_entry.bind('<KeyRelease>', self.update_char_count)

        # Кнопки
        buttons_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        buttons_frame.pack(fill=tk.X, pady=(0, 25))

        self.shorten_btn = tk.Button(buttons_frame, text="✨ Сократить ссылку", command=self.shorten_url_threaded,
                                     cursor="hand2", bg=self.colors['accent'], fg='#0a0a0a',
                                     activebackground=self.colors['accent_dark'], activeforeground='#0a0a0a',
                                     font=('Segoe UI', 11, 'bold'), relief=tk.FLAT, bd=0, padx=25, pady=12)
        self.shorten_btn.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 10))

        self.clear_btn = tk.Button(buttons_frame, text="🗑 Очистить", command=self.clear_all, cursor="hand2",
                                   bg=self.colors['bg_secondary'], fg=self.colors['fg'],
                                   activebackground=self.colors['bg_tertiary'], activeforeground=self.colors['accent'],
                                   font=('Segoe UI', 11), relief=tk.FLAT, bd=1, padx=25, pady=12,
                                   highlightbackground=self.colors['border'], highlightthickness=1)
        self.clear_btn.pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=(10, 0))

        # Карточка результата
        result_card = tk.Frame(main_frame, bg=self.colors['bg_secondary'], relief=tk.FLAT, bd=1,
                               highlightbackground=self.colors['border'], highlightthickness=1)
        result_card.pack(fill=tk.X, pady=(0, 20))

        result_inner = tk.Frame(result_card, bg=self.colors['bg_secondary'])
        result_inner.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)

        result_header = tk.Frame(result_inner, bg=self.colors['bg_secondary'])
        result_header.pack(fill=tk.X, pady=(0, 10))

        result_label = tk.Label(result_header, text="✨ Результат", font=('Segoe UI', 11, 'bold'),
                                bg=self.colors['bg_secondary'], fg=self.colors['accent'])
        result_label.pack(side=tk.LEFT)

        self.status_icon = tk.Label(result_header, text="⏳", font=('Segoe UI', 14), bg=self.colors['bg_secondary'],
                                    fg=self.colors['fg_secondary'])
        self.status_icon.pack(side=tk.RIGHT)

        url_container = tk.Frame(result_inner, bg=self.colors['input_bg'], relief=tk.FLAT, bd=1,
                                 highlightbackground=self.colors['border'], highlightthickness=1)
        url_container.pack(fill=tk.X)

        self.short_url_entry = tk.Entry(url_container, font=('Consolas', 11), bg=self.colors['input_bg'],
                                        fg=self.colors['accent'], relief=tk.FLAT, state='readonly',
                                        readonlybackground=self.colors['input_bg'])
        self.short_url_entry.pack(fill=tk.X, padx=15, pady=12)

        self.copy_btn = tk.Button(result_inner, text="📋 Копировать в буфер обмена", command=self.copy_to_clipboard,
                                  state=tk.DISABLED, cursor="hand2", bg=self.colors['bg_secondary'],
                                  fg=self.colors['accent'], activebackground=self.colors['bg_tertiary'],
                                  activeforeground=self.colors['accent'], font=('Segoe UI', 10, 'bold'), relief=tk.FLAT,
                                  bd=1, padx=20, pady=10, highlightbackground=self.colors['border'],
                                  highlightthickness=1)
        self.copy_btn.pack(fill=tk.X, pady=(15, 0))

        # Прогресс
        self.progress_container = tk.Frame(main_frame, bg=self.colors['bg'])
        self.progress_bar = ttk.Progressbar(self.progress_container, mode='indeterminate', length=400,
                                            style='Accent.Horizontal.TProgressbar')

        style = ttk.Style()
        style.theme_use('clam')
        style.configure("Accent.Horizontal.TProgressbar", background=self.colors['accent'],
                        troughcolor=self.colors['bg_secondary'], bordercolor=self.colors['border'],
                        lightcolor=self.colors['accent'], darkcolor=self.colors['accent'])

        # Статус-бар
        status_bar = tk.Frame(main_frame, bg=self.colors['bg_secondary'], height=40)
        status_bar.pack(fill=tk.X, pady=(20, 0))

        self.status_emoji = tk.Label(status_bar, text="✅", font=('Segoe UI', 12), bg=self.colors['bg_secondary'],
                                     fg=self.colors['accent'])
        self.status_emoji.pack(side=tk.LEFT, padx=(15, 10))

        self.status_label = tk.Label(status_bar, text="Готов к работе", font=('Segoe UI', 10),
                                     bg=self.colors['bg_secondary'], fg=self.colors['fg'])
        self.status_label.pack(side=tk.LEFT)

        # Информация
        info_frame = tk.Frame(main_frame, bg=self.colors['bg'])
        info_frame.pack(fill=tk.X, pady=(15, 0))

        tech_info = tk.Frame(info_frame, bg=self.colors['bg'])
        tech_info.pack(side=tk.LEFT)

        api_label = tk.Label(tech_info, text="API: vk.cc • clck.ru", font=('Segoe UI', 8), bg=self.colors['bg'],
                             fg=self.colors['fg_secondary'])
        api_label.pack()

        version_label = tk.Label(tech_info, text="Версия 1.0.0", font=('Segoe UI', 8), bg=self.colors['bg'],
                                 fg=self.colors['fg_secondary'])
        version_label.pack()

        about_btn = tk.Label(info_frame, text="ℹ️ О программе", font=('Segoe UI', 8, 'underline'), bg=self.colors['bg'],
                             fg=self.colors['accent'], cursor="hand2")
        about_btn.pack(side=tk.RIGHT)
        about_btn.bind("<Button-1>", lambda e: self.show_about())

    def show_about(self):
        about_text = """Danrex Short v1.0.0

Профессиональная утилита для сокращения ссылок


Разработано с любовью для быстрой работы 🚀

© 2026 Danrex Studio"""
        messagebox.showinfo("О программе", about_text)

    def update_char_count(self, event=None):
        text = self.url_entry.get("1.0", tk.END).strip()
        count = len(text)
        if count == 0:
            self.char_count_label.config(text="0 символов", fg=self.colors['fg_secondary'])
        elif count < 50:
            self.char_count_label.config(text=f"{count} символов", fg=self.colors['accent'])
        elif count < 200:
            self.char_count_label.config(text=f"{count} символов", fg=self.colors['warning'])
        else:
            self.char_count_label.config(text=f"{count} символов", fg=self.colors['error'])

    def is_valid_url(self, url):
        if not url:
            return False
        url_pattern = re.compile(
            r'^https?://(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+[A-Z]{2,6}\.?|localhost|\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})(?::\d+)?(?:/?|[/?]\S+)$',
            re.IGNORECASE)
        return bool(url_pattern.match(url))

    def shorten_url_vkcc(self, long_url):
        try:
            api_url = "https://vk.cc/api/v1/shorten"
            data = urllib.parse.urlencode({'url': long_url, 'private': 0}).encode('utf-8')
            req = urllib.request.Request(api_url, data=data, method='POST')
            req.add_header('Content-Type', 'application/x-www-form-urlencoded')
            req.add_header('User-Agent', 'Mozilla/5.0')
            with urllib.request.urlopen(req, timeout=10) as response:
                result = json.loads(response.read().decode('utf-8'))
                if result.get('short_url'):
                    return result['short_url']
                raise Exception("API vk.cc вернул ошибку")
        except Exception as e:
            raise Exception(f"vk.cc: {str(e)}")

    def shorten_url_clckru(self, long_url):
        try:
            api_url = "https://clck.ru/--"
            data = urllib.parse.urlencode({'url': long_url}).encode('utf-8')
            req = urllib.request.Request(api_url, data=data, method='POST')
            req.add_header('Content-Type', 'application/x-www-form-urlencoded')
            req.add_header('User-Agent', 'Mozilla/5.0')
            with urllib.request.urlopen(req, timeout=10) as response:
                short_url = response.read().decode('utf-8').strip()
                if short_url.startswith('http'):
                    return short_url
                raise Exception("Неверный ответ от сервера")
        except Exception as e:
            raise Exception(f"clck.ru: {str(e)}")

    def shorten_url_threaded(self):
        if self.is_shortening:
            return
        thread = threading.Thread(target=self.shorten_url)
        thread.daemon = True
        thread.start()

    def shorten_url(self):
        long_url = self.url_entry.get("1.0", tk.END).strip()

        if not long_url:
            self.update_status("Введите ссылку для сокращения", error=True)
            messagebox.showwarning("Предупреждение", "Пожалуйста, введите ссылку для сокращения!")
            return

        if not self.is_valid_url(long_url):
            self.update_status("Некорректная ссылка", error=True)
            messagebox.showerror("Ошибка", "Введите корректную ссылку\nПример: https://example.com")
            return

        self.is_shortening = True
        self.shorten_btn.config(state=tk.DISABLED)
        self.clear_btn.config(state=tk.DISABLED)
        self.copy_btn.config(state=tk.DISABLED)
        self.progress_container.pack(fill=tk.X, pady=(0, 20))
        self.progress_bar.start(10)
        self.update_status("Сокращаем ссылку...", loading=True)
        self.status_icon.config(text="⚡", fg=self.colors['warning'])
        self.root.update()

        try:
            try:
                self.short_url = self.shorten_url_vkcc(long_url)
                api_used = "vk.cc"
            except:
                self.short_url = self.shorten_url_clckru(long_url)
                api_used = "clck.ru"

            self.short_url_entry.config(state='normal')
            self.short_url_entry.delete(0, tk.END)
            self.short_url_entry.insert(0, self.short_url)
            self.short_url_entry.config(state='readonly')
            self.copy_btn.config(state=tk.NORMAL)
            self.update_status(f"Ссылка успешно сокращена (API: {api_used})", success=True)
            self.status_icon.config(text="✅", fg=self.colors['success'])
            self.copy_to_clipboard(silent=True)

        except Exception as e:
            self.update_status(f"Ошибка: {str(e)}", error=True)
            self.status_icon.config(text="❌", fg=self.colors['error'])
            messagebox.showerror("Ошибка", f"Не удалось сократить ссылку:\n{str(e)}")

        finally:
            self.is_shortening = False
            self.shorten_btn.config(state=tk.NORMAL)
            self.clear_btn.config(state=tk.NORMAL)
            self.progress_bar.stop()
            self.progress_container.pack_forget()

    def copy_to_clipboard(self, silent=False):
        if not self.short_url:
            if not silent:
                self.update_status("Нет ссылки для копирования", error=True)
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(self.short_url)
        self.root.update()
        if not silent:
            self.update_status("Ссылка скопирована!", success=True)
            messagebox.showinfo("Успех", "Ссылка скопирована в буфер обмена!")

    def clear_all(self):
        self.url_entry.delete("1.0", tk.END)
        self.short_url_entry.config(state='normal')
        self.short_url_entry.delete(0, tk.END)
        self.short_url_entry.config(state='readonly')
        self.copy_btn.config(state=tk.DISABLED)
        self.short_url = ""
        self.update_char_count()
        self.update_status("Готов к работе")
        self.status_icon.config(text="⏳", fg=self.colors['fg_secondary'])

    def update_status(self, message, error=False, success=False, loading=False):
        self.status_label.config(text=message)
        if error:
            self.status_label.config(fg=self.colors['error'])
            self.status_emoji.config(text="❌", fg=self.colors['error'])
        elif success:
            self.status_label.config(fg=self.colors['success'])
            self.status_emoji.config(text="✅", fg=self.colors['success'])
        elif loading:
            self.status_label.config(fg=self.colors['warning'])
            self.status_emoji.config(text="🔄", fg=self.colors['warning'])
        else:
            self.status_label.config(fg=self.colors['fg'])
            self.status_emoji.config(text="✅", fg=self.colors['accent'])


def main():
    root = tk.Tk()
    app = DanrexShort(root)
    root.mainloop()


if __name__ == "__main__":
    main()
