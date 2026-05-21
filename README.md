# 📁 Real World File Handling Project

A modern Python-based CLI application for performing real-world file management operations using the built-in `pathlib` module.

This project allows users to:

- 📄 Create files
- 📖 Read file contents
- ✏️ Update existing files
- 🗑️ Delete files
- 📂 View files and folders dynamically

Built with clean modular functions and exception handling to simulate practical file system operations.

---

# 🚀 Features

✅ Create new files dynamically  
✅ Read existing file contents  
✅ Update file data  
✅ Append new content into files  
✅ Delete files safely  
✅ Rename files  
✅ Directory traversal using `Path.rglob()`  
✅ Error handling with `try-except`  
✅ Beginner-friendly code structure  

---

# 🛠️ Tech Stack

| Technology | Usage |
|------------|------|
| Python 3 | Core Programming Language |
| pathlib | File & Folder Handling |
| Git | Version Control |
| GitHub | Project Hosting |

---

# 📂 Project Structure

```bash
real_world-file_project/
│
├── main.py
├── README.md
```

---

# ⚡ How It Works

The application provides a menu-driven interface where users can choose different file operations.

```text
1 → Create File
2 → Read File
3 → Update File
4 → Delete File
```

The project automatically scans folders and files using:

```python
Path.rglob('*')
```

---

# 📦 Installation

Clone the repository:

```bash
git clone https://github.com/sujonmajhi012-dot/real_world-file_project.git
```

Move into project directory:

```bash
cd real_world-file_project
```

---

# ▶️ Run The Project

```bash
python main.py
```

---

# 🧠 Concepts Used

- Functions
- Exception Handling
- File Handling
- pathlib Module
- Conditional Statements
- Loops
- User Input Handling
- CRUD Operations

---

# 🔥 Future Improvements

- GUI Version using Tkinter or PyQt
- File Encryption Support
- Search Functionality
- Multi-file Operations
- Logging System
- Database Integration
- Cloud File Management

---

# 📸 Example Workflow

```text
Create File → Write Content → Read File → Update File → Delete File
```

---

# ⚠️ Current Issues / Improvements Needed

This project is functional but can be improved further:

- Minor rename logic issue
- File overwrite mode needs correction
- Append input syntax bug
- Better validation required

These improvements are part of the learning journey and future enhancements.

---

# 💡 Learning Outcome

This project helps beginners understand practical:

- File system manipulation
- Real-world Python scripting
- Path management
- Error handling
- Command-line applications

---

# 👨‍💻 Author

## Sujon Majhi

Aspiring Software Developer | Python Enthusiast | Full Stack & Data Science Learner

---

# ⭐ Support

If you found this project helpful:

- Star the repository
- Fork the project
- Contribute improvements

---

# 📜 License

This project is open-source and available under the MIT License.