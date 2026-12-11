import os

def merge_csv_to_txt():
    """
    将当前目录下所有 .csv 文件的内容合并到一个文本文件中。
    自动跳过输出文件本身（防止无限循环）。
    尝试多种常见编码，优先使用 UTF-8，失败后尝试 GBK。
    """
    # 输出文件名（不要以 .csv 结尾，避免被误当成源文件）
    output_filename = "merged_result.txt"
    
    # 获取当前目录下所有文件，并按名称排序
    all_files = sorted(os.listdir("."))
    
    # 筛选出 .csv 文件（忽略大小写）
    csv_files = [f for f in all_files if f.lower().endswith(".csv")]
    
    if not csv_files:
        print("当前目录下没有找到任何 .csv 文件。")
        return
    
    print(f"共发现 {len(csv_files)} 个 CSV 文件，开始合并...\n")
    
    # 清空或创建输出文件（使用 'w' 模式覆盖旧内容）
    with open(output_filename, "w", encoding="utf-8") as out_f:
        out_f.write("")  # 先清空
    
    # 逐个处理 CSV 文件
    success_count = 0
    for csv_file in csv_files:
        # 跳过输出文件本身（万一输出文件也被命名为 .csv 的情况）
        if csv_file == output_filename:
            continue
        
        # 尝试用不同编码读取
        content = None
        encodings_to_try = ["utf-8", "utf-8-sig", "gbk", "gb2312", "latin-1"]
        for enc in encodings_to_try:
            try:
                with open(csv_file, "r", encoding=enc) as f:
                    content = f.read()
                break  # 成功读取，跳出循环
            except UnicodeDecodeError:
                continue  # 尝试下一个编码
        
        if content is None:
            print(f"⚠️  无法读取文件: {csv_file}（编码识别失败），跳过。")
            continue
        
        # 将内容追加到输出文件
        with open(output_filename, "a", encoding="utf-8") as out_f:
            out_f.write(f"===== 来自文件: {csv_file} =====\n")
            out_f.write(content)
            out_f.write("\n\n")  # 两个空行作为分隔
        
        print(f"✅ 已合并: {csv_file}")
        success_count += 1
    
    print(f"\n🎉 合并完成！共成功合并 {success_count} 个文件。")
    print(f"📄 结果保存在: {os.path.abspath(output_filename)}")

if __name__ == "__main__":
    merge_csv_to_txt()
