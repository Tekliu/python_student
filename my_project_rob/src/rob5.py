import os

def merge_csv_to_txt():
    all_files=sorted(os.listdir("."))
    outfile="outfile.txt"
    #csv_files=[f for f in all_files if f.lower().endswith(".csv")]
    # if not csv_files:
    #     print("没文件")
    #     return
    # print(f"共发现{len(csv_files)}个文件,开始合并")
    with open(outfile,"w",encoding="UTF-8") as f:
        f.write("")
    for file in all_files:
        with open(file,"r",encoding="UTF-8") as read_f:
            content=read_f.read()
            with open(outfile,"a",encoding="UTF-8") as out_f:
                out_f.write(content)
                out_f.write("\n\n")
    print("合并完成")
    with open(outfile,"r",encoding="UTF-8") as f:
        comtent=f.read()
        print(comtent)
merge_csv_to_txt()