#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文件名批量修改工具
支持多种修改模式：添加前缀/后缀、替换文本、序号重命名等
"""

import os
import re
import argparse
from pathlib import Path


def add_prefix_suffix(directory, prefix=None, suffix=None, file_type=None):
    """添加前缀或后缀到文件名"""
    for filepath in Path(directory).iterdir():
        if filepath.is_file():
            if file_type and not filepath.suffix == file_type:
                continue
            
            stem = filepath.stem
            suffix_ext = filepath.suffix
            
            new_name = f"{prefix}{stem}{suffix}{suffix_ext}" if prefix and suffix else \
                       f"{prefix}{stem}{suffix_ext}" if prefix else \
                       f"{stem}{suffix}{suffix_ext}"
            
            new_path = filepath.parent / new_name
            if filepath != new_path:
                print(f"重命名: {filepath.name} -> {new_name}")
                filepath.rename(new_path)


def replace_text(directory, old_text, new_text, file_type=None):
    """替换文件名中的指定文本"""
    for filepath in Path(directory).iterdir():
        if filepath.is_file():
            if file_type and not filepath.suffix == file_type:
                continue
            
            new_name = filepath.name.replace(old_text, new_text)
            new_path = filepath.parent / new_name
            
            if filepath != new_path:
                print(f"重命名: {filepath.name} -> {new_name}")
                filepath.rename(new_path)


def rename_with_sequence(directory, pattern, start=1, file_type=None):
    """使用序号重命名文件"""
    files = [f for f in Path(directory).iterdir() if f.is_file()]
    
    if file_type:
        files = [f for f in files if f.suffix == file_type]
    
    files.sort(key=lambda x: x.name)
    
    for i, filepath in enumerate(files, start=start):
        suffix_ext = filepath.suffix
        new_name = pattern.format(i) + suffix_ext
        new_path = filepath.parent / new_name
        
        if filepath != new_path:
            print(f"重命名: {filepath.name} -> {new_name}")
            filepath.rename(new_path)


def regex_replace(directory, pattern, replacement, file_type=None):
    """使用正则表达式替换文件名"""
    regex = re.compile(pattern)
    
    for filepath in Path(directory).iterdir():
        if filepath.is_file():
            if file_type and not filepath.suffix == file_type:
                continue
            
            new_name = regex.sub(replacement, filepath.name)
            new_path = filepath.parent / new_name
            
            if filepath != new_path:
                print(f"重命名: {filepath.name} -> {new_name}")
                filepath.rename(new_path)


def main():
    parser = argparse.ArgumentParser(description='文件名批量修改工具')
    parser.add_argument('-d', '--directory', default='.', help='目标目录路径')
    parser.add_argument('--prefix', help='添加前缀')
    parser.add_argument('--suffix', help='添加后缀（不含扩展名）')
    parser.add_argument('--replace', nargs=2, metavar=('OLD', 'NEW'), help='替换文本')
    parser.add_argument('--sequence', metavar='PATTERN', help='序号重命名模式，如 "file_{:03d}"')
    parser.add_argument('--start', type=int, default=1, help='序号起始值')
    parser.add_argument('--regex', nargs=2, metavar=('PATTERN', 'REPLACEMENT'), help='正则替换')
    parser.add_argument('--type', dest='file_type', help='指定文件类型，如 .txt, .jpg')
    parser.add_argument('--dry-run', action='store_true', help='预览模式，不实际执行')
    
    args = parser.parse_args()
    
    directory = Path(args.directory)
    if not directory.exists():
        print(f"错误：目录 {directory} 不存在")
        return
    
    # 统计文件数量
    files = list(directory.iterdir())
    if args.file_type:
        files = [f for f in files if f.is_file() and f.suffix == args.file_type]
    else:
        files = [f for f in files if f.is_file()]
    
    print(f"找到 {len(files)} 个文件")
    
    if args.dry_run:
        print("\n=== 预览模式 ===")
    
    if args.prefix or args.suffix:
        add_prefix_suffix(directory, args.prefix, args.suffix, args.file_type)
    elif args.replace:
        replace_text(directory, args.replace[0], args.replace[1], args.file_type)
    elif args.sequence:
        rename_with_sequence(directory, args.sequence, args.start, args.file_type)
    elif args.regex:
        regex_replace(directory, args.regex[0], args.regex[1], args.file_type)
    else:
        parser.print_help()


if __name__ == '__main__':
    main()
