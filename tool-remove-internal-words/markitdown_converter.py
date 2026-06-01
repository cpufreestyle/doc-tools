#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MarkItDown 集成模块 - Office文档转Markdown
支持格式: Word(.docx), Excel(.xlsx), PowerPoint(.pptx), PDF, HTML, EPUB, 图片等
"""

import os
import sys
from pathlib import Path

# MarkItDown 导入
try:
    from markitdown import MarkItDown
    HAS_MARKITDOWN = True
except ImportError:
    HAS_MARKITDOWN = False
    print("Warning: markitdown not installed. Run: pip install markitdown")


class DocumentConverter:
    """文档转换器 - 使用 MarkItDown 将各种格式转为 Markdown"""

    # MarkItDown 支持的格式
    SUPPORTED_EXTENSIONS = {
        '.docx', '.doc',      # Word
        '.xlsx', '.xls',      # Excel
        '.pptx', '.ppt',      # PowerPoint
        '.pdf',               # PDF
        '.html', '.htm',      # HTML
        '.epub',              # EPUB
        '.png', '.jpg',       # 图片 (OCR)
        '.jpeg', '.gif',      # 图片
        '.bmp', '.tiff',      # 图片
        '.rtf',               # Rich Text
        '.odt',               # OpenDocument
        '.eml', '.msg',       # 邮件
        '.csv',               # CSV
    }

    def __init__(self):
        if not HAS_MARKITDOWN:
            raise ImportError("markitdown is required. Install with: pip install markitdown")
        self.converter = MarkItDown()

    def is_supported(self, filepath: str) -> bool:
        """检查文件是否支持转换"""
        ext = Path(filepath).suffix.lower()
        return ext in self.SUPPORTED_EXTENSIONS

    def convert(self, filepath: str) -> str:
        """
        将文档转换为 Markdown 格式

        Args:
            filepath: 文件路径

        Returns:
            Markdown 格式的文本内容
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"File not found: {filepath}")

        ext = Path(filepath).suffix.lower()
        if not self.is_supported(filepath):
            raise ValueError(f"Unsupported file format: {ext}")

        try:
            result = self.converter.convert(filepath)
            return result.text_content
        except Exception as e:
            raise Exception(f"Conversion failed for {filepath}: {str(e)}")

    def convert_to_file(self, input_path: str, output_path: str = None) -> str:
        """
        转换文件并保存为 Markdown

        Args:
            input_path: 输入文件路径
            output_path: 输出文件路径 (可选，默认同目录同名.md)

        Returns:
            输出文件路径
        """
        if output_path is None:
            output_path = str(Path(input_path).with_suffix('.md'))

        content = self.convert(input_path)

        # 确保输出目录存在
        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        # 写入文件
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)

        return output_path

    def batch_convert(self, directory: str, output_dir: str = None, extensions: set = None) -> list:
        """
        批量转换目录下的文档

        Args:
            directory: 输入目录
            output_dir: 输出目录 (默认与输入相同)
            extensions: 要转换的扩展名集合 (默认全部支持)

        Returns:
            [(原文件, 输出文件), ...] 列表
        """
        if extensions is None:
            extensions = self.SUPPORTED_EXTENSIONS

        if output_dir is None:
            output_dir = directory

        results = []

        for root, dirs, files in os.walk(directory):
            for filename in files:
                ext = Path(filename).suffix.lower()
                if ext in extensions:
                    input_path = os.path.join(root, filename)
                    relative_path = os.path.relpath(input_path, directory)
                    output_path = os.path.join(output_dir, relative_path)
                    output_path = str(Path(output_path).with_suffix('.md'))

                    try:
                        self.convert_to_file(input_path, output_path)
                        results.append((input_path, output_path, 'Success'))
                        print(f"✓ Converted: {filename}")
                    except Exception as e:
                        results.append((input_path, None, f'Failed: {str(e)}'))
                        print(f"✗ Failed: {filename} - {str(e)}")

        return results


# CLI 入口
def main():
    """命令行工具"""
    import argparse

    parser = argparse.ArgumentParser(
        description='MarkItDown 文档转 Markdown 工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
支持格式:
  Word (.docx, .doc), Excel (.xlsx, .xls), PowerPoint (.pptx, .ppt)
  PDF, HTML, EPUB, 图片 (PNG, JPG, GIF, BMP, TIFF)
  RTF, ODT, EMail (.eml, .msg), CSV

示例:
  python markitdown_converter.py document.docx
  python markitdown_converter.py document.docx -o output.md
  python markitdown_converter.py folder/ -o output_folder/
        """
    )

    parser.add_argument('input', help='输入文件或目录')
    parser.add_argument('-o', '--output', help='输出文件或目录')
    parser.add_argument('-v', '--verbose', action='store_true', help='详细输出')

    args = parser.parse_args()

    if not HAS_MARKITDOWN:
        print("Error: markitdown not installed.")
        print("Install with: pip install markitdown")
        sys.exit(1)

    converter = DocumentConverter()

    if os.path.isdir(args.input):
        # 批量转换
        results = converter.batch_convert(args.input, args.output)
        print(f"\n转换完成: {len([r for r in results if r[2]=='Success'])}/{len(results)} 成功")
    else:
        # 单文件转换
        try:
            if args.output:
                output_path = converter.convert_to_file(args.input, args.output)
                print(f"✓ 已保存: {output_path}")
            else:
                content = converter.convert(args.input)
                print(content)
        except Exception as e:
            print(f"✗ 转换失败: {e}")
            sys.exit(1)


if __name__ == '__main__':
    main()
