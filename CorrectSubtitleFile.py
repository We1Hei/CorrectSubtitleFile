import os

def process_txt_files(directory_path):
    # 检查目录是否存在
    if not os.path.exists(directory_path):
        print(f"错误: 目录 '{directory_path}' 不存在。")
        return

    # 遍历目录下的所有文件
    for filename in os.listdir(directory_path):
        if filename.endswith(".txt"):
            file_path = os.path.join(directory_path, filename)
            
            try:
                # 读取文件内容
                # 注意：如果你的文件编码不是utf-8（例如是gbk），请修改encoding参数
                with open(file_path, 'r', encoding='utf-8') as f:
                    lines = f.readlines()
                
                new_lines = []
                found_events = False
                file_modified = False

                for line in lines:
                    # 如果还没有找到 [Events]，检查当前行是否包含
                    if not found_events:
                        new_lines.append(line)
                        if '[Events]' in line:
                            found_events = True
                    else:
                        # 已经找到 [Events] 之后的内容
                        if ',,,' in line:
                            # 将连续的三个逗号替换为两个逗号
                            new_line = line.replace(',,,', ',,')
                            new_lines.append(new_line)
                            file_modified = True
                        else:
                            new_lines.append(line)

                # 如果文件内容发生了改变，则写回文件
                if file_modified:
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.writelines(new_lines)
                    print(f"已处理并修改: {filename}")
                else:
                    print(f"未变更 (无需修改或未找到标记): {filename}")

            except Exception as e:
                print(f"处理文件 {filename} 时出错: {e}")

# ==========================================
# 使用说明：
# 请将下面的 path_to_your_directory 替换为你实际的文件夹路径
# Windows 路径示例: r"C:\Users\Name\Documents\Files"
# Mac/Linux 路径示例: "/Users/Name/Documents/Files"
# ==========================================

target_directory = r"F:\Download"  # <--- 在这里修改你的目录路径
process_txt_files(target_directory)