"""
Workflow Selector GUI
Provides a graphical interface for selecting which workflow to use
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Optional, List, Dict
import sys


class WorkflowSelectorDialog:
    """Dialog for selecting a workflow"""

    def __init__(self, workflows: List[Dict[str, str]], image_path: str):
        """
        Initialize workflow selector dialog

        Args:
            workflows: List of available workflows
            image_path: Path to the image being sent
        """
        self.workflows = workflows
        self.image_path = image_path
        self.selected_workflow = None
        self.root = None

    def show(self) -> Optional[Dict[str, str]]:
        """
        Show the dialog and return selected workflow

        Returns:
            Selected workflow dict or None if cancelled
        """
        self.root = tk.Tk()
        self.root.title("Send to ComfyUI - Select Workflow")
        self.root.geometry("500x400")
        self.root.resizable(False, False)

        # Center the window
        self._center_window()

        # Set icon (if available)
        try:
            self.root.iconbitmap(default='comfyui.ico')
        except:
            pass  # Icon file not found, use default

        # Create UI
        self._create_ui()

        # Start the GUI event loop
        self.root.mainloop()

        return self.selected_workflow

    def _center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')

    def _create_ui(self):
        """Create the user interface"""
        # Header frame
        header_frame = ttk.Frame(self.root, padding="10")
        header_frame.pack(fill=tk.X)

        # Title
        title_label = ttk.Label(
            header_frame,
            text="Send Image to ComfyUI",
            font=('Arial', 14, 'bold')
        )
        title_label.pack()

        # Image info
        info_label = ttk.Label(
            header_frame,
            text=f"Image: {self._get_short_path(self.image_path)}",
            font=('Arial', 9)
        )
        info_label.pack(pady=(5, 0))

        # Separator
        ttk.Separator(self.root, orient='horizontal').pack(fill=tk.X, padx=10, pady=10)

        # Main content frame
        content_frame = ttk.Frame(self.root, padding="10")
        content_frame.pack(fill=tk.BOTH, expand=True)

        # Instruction label
        instruction_label = ttk.Label(
            content_frame,
            text="Select a workflow:",
            font=('Arial', 10)
        )
        instruction_label.pack(anchor=tk.W, pady=(0, 5))

        # Listbox frame with scrollbar
        list_frame = ttk.Frame(content_frame)
        list_frame.pack(fill=tk.BOTH, expand=True)

        # Scrollbar
        scrollbar = ttk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Listbox
        self.listbox = tk.Listbox(
            list_frame,
            font=('Arial', 10),
            yscrollcommand=scrollbar.set,
            activestyle='dotbox',
            selectmode=tk.SINGLE
        )
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.listbox.yview)

        # Populate listbox
        for workflow in self.workflows:
            self.listbox.insert(tk.END, workflow['name'])

        # Select first item by default
        if self.workflows:
            self.listbox.selection_set(0)
            self.listbox.activate(0)

        # Bind double-click to send
        self.listbox.bind('<Double-Button-1>', lambda e: self._on_send())

        # Bind Enter key to send
        self.root.bind('<Return>', lambda e: self._on_send())

        # Bind Escape key to cancel
        self.root.bind('<Escape>', lambda e: self._on_cancel())

        # Button frame
        button_frame = ttk.Frame(self.root, padding="10")
        button_frame.pack(fill=tk.X, side=tk.BOTTOM)

        # Buttons
        send_button = ttk.Button(
            button_frame,
            text="Send to ComfyUI",
            command=self._on_send,
            width=20
        )
        send_button.pack(side=tk.RIGHT, padx=(5, 0))

        cancel_button = ttk.Button(
            button_frame,
            text="Cancel",
            command=self._on_cancel,
            width=15
        )
        cancel_button.pack(side=tk.RIGHT)

        # Status label
        self.status_label = ttk.Label(
            button_frame,
            text="",
            font=('Arial', 8),
            foreground='gray'
        )
        self.status_label.pack(side=tk.LEFT)

        # Focus on listbox
        self.listbox.focus_set()

    def _get_short_path(self, path: str, max_length: int = 60) -> str:
        """
        Get shortened version of path for display

        Args:
            path: Full file path
            max_length: Maximum length

        Returns:
            Shortened path
        """
        if len(path) <= max_length:
            return path

        # Show beginning and end of path
        half = (max_length - 3) // 2
        return f"{path[:half]}...{path[-half:]}"

    def _on_send(self):
        """Handle send button click"""
        selection = self.listbox.curselection()

        if not selection:
            messagebox.showwarning(
                "No Selection",
                "Please select a workflow to send the image to."
            )
            return

        index = selection[0]
        self.selected_workflow = self.workflows[index]
        self.root.quit()
        self.root.destroy()

    def _on_cancel(self):
        """Handle cancel button click"""
        self.selected_workflow = None
        self.root.quit()
        self.root.destroy()


def select_workflow(workflows: List[Dict[str, str]], image_path: str) -> Optional[Dict[str, str]]:
    """
    Show workflow selection dialog

    Args:
        workflows: List of available workflows
        image_path: Path to the image being sent

    Returns:
        Selected workflow dict or None if cancelled
    """
    if not workflows:
        return None

    dialog = WorkflowSelectorDialog(workflows, image_path)
    return dialog.show()


if __name__ == "__main__":
    # Test the dialog
    test_workflows = [
        {"name": "Upscale 2x", "file": "workflows/upscale_2x.json"},
        {"name": "Photorealistic Enhancement", "file": "workflows/photo_enhance.json"},
        {"name": "Anime Style", "file": "workflows/anime.json"},
        {"name": "Background Removal", "file": "workflows/bg_remove.json"},
    ]

    selected = select_workflow(test_workflows, "C:\\Users\\Test\\Pictures\\test.jpg")
    if selected:
        print(f"Selected: {selected['name']}")
    else:
        print("Cancelled")
