# 文档处理工具合集 📄

收录多个文档处理/清理工具，帮助处理文档中的内部标记和特殊内容。

## 项目列表

### 1. 🧹 移除内部词汇工具 (tool-remove-internal-words)
- 语言：Python
- 功能：从文档中批量移除指定的内部词汇/标记
- 特性：支持 GUI 界面，跨平台（Windows/macOS/Linux）
- 文件：document_cleaner_gui.py, build.py, start-win.bat, start-mac.sh, start-linux.sh

### 2. 📝 全文档内部词汇移除工具 (Tool-for-Removing-Internal-Words-from-Entire-Documents)
- 语言：HTML/JavaScript
- 功能：网页版全文档内部词汇移除工具
- 特性：浏览器直接运行，无需安装
- 文件：index.html

## 使用方法

### Python GUI 版本
```bash
cd tool-remove-internal-words
pip install -r requirements.txt
python document_cleaner_gui.py
```

### 快速启动（Windows）
双击 `start-win.bat`

### 快速启动（macOS/Linux）
```bash
chmod +x start-mac.sh
./start-mac.sh
```

### 网页版
直接在浏览器中打开 `Tool-for-Removing-Internal-Words-from-Entire-Documents/index.html`

## 许可证

MIT License