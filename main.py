import os
import sys
import logging
from datetime import datetime

# 确保logs目录存在
os.makedirs('logs', exist_ok=True)

# 设置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'logs/cleaner_{datetime.now().strftime("%Y%m%d")}.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

from utils import is_admin, run_as_admin, format_size
from cleaner import Cleaner
from bigfile_finder import BigFileFinder

def print_banner():
    print("=" * 60)
    print("     C盘清理工具 v1.0")
    print("     C Drive Cleaner Tool")
    print("=" * 60)

def print_menu():
    print("\n请选择操作:")
    print("1. 快速清理 (只清理高安全级别文件)")
    print("2. 标准清理 (高安全级别 + 浏览器缓存 + Windows更新缓存)")
    print("3. 深度清理 (清理所有可清理项)")
    print("4. 扫描大体积文件 (≥400MB)")
    print("5. 退出")
    print("-" * 40)

def confirm_action(prompt):
    while True:
        response = input(f"{prompt} (Y/N): ").strip().upper()
        if response in ['Y', 'N']:
            return response == 'Y'
        print("请输入 Y 或 N")

def cleanup_workflow(mode):
    cleaner = Cleaner()
    
    print(f"\n正在扫描可清理文件 ({mode}模式)...")
    scan_results = cleaner.scan(mode)
    
    if not scan_results:
        print("没有找到可清理的文件")
        return
    
    print("\n扫描结果:")
    print("-" * 60)
    total_size = 0
    for item in scan_results:
        if item['files']:
            print(f"{item['name']}: {len(item['files'])} 个文件, {format_size(item['size'])}")
            if 'note' in item:
                print(f"  提示: {item['note']}")
            total_size += item['size']
    
    print("-" * 60)
    print(f"总计可释放空间: {format_size(total_size)}")
    
    if not confirm_action("确认执行清理操作吗"):
        print("已取消清理")
        return
    
    print("\n正在执行清理...")
    results = cleaner.clean(scan_results)
    
    summary = cleaner.get_summary()
    print("\n清理完成!")
    print("-" * 60)
    print(f"已清理文件: {summary['cleaned_count']} 个")
    print(f"释放空间: {summary['total_freed_formatted']}")
    print("-" * 60)
    
    if results['skipped']:
        print(f"\n跳过的文件: {summary['skipped_count']} 个")
        skipped_size = sum(s.get('size', 0) for s in results['skipped'])
        print(f"跳过文件总大小: {format_size(skipped_size)}")
        
        reasons = {}
        for skip in results['skipped']:
            reason = skip.get('reason', '未知原因')
            reasons[reason] = reasons.get(reason, 0) + 1
        
        print("\n跳过原因统计:")
        for reason, count in reasons.items():
            print(f"  - {reason}: {count} 个文件")
        
        print("\n重要说明:")
        print("  - .NET优化缓存(NativeImages)被Windows系统进程锁定，无法清理")
        print("  - 临时文件可能在清理过程中被其他程序重新创建")
        print("  - 如需清理.NET缓存，建议使用专业清理工具或重新安装.NET")

def bigfile_workflow():
    finder = BigFileFinder()
    
    print("\n正在扫描大体积文件 (≥400MB)...")
    big_files = finder.scan()
    
    if not big_files:
        print("没有找到大于 400MB 的文件")
        return
    
    summary = finder.get_summary(big_files)
    formatted = finder.format_results(big_files)
    
    print("\n大体积文件扫描结果:")
    print("-" * 60)
    print(f"找到 {summary['file_count']} 个大文件，总计 {summary['total_size_formatted']}")
    print("-" * 60)
    
    print(f"\n{'-'*60}")
    print(f"| {'序号':^4} | {'大小':^12} | {'修改时间':^19} | {'文件路径'}")
    print(f"{'-'*60}")
    
    for i, f in enumerate(formatted[:20], 1):
        path = f['path']
        if len(path) > 60:
            path = path[:57] + "..."
        print(f"| {i:^4} | {f['size']:^12} | {f['modified']:^19} | {path}")
    
    if len(formatted) > 20:
        print(f"... 还有 {len(formatted) - 20} 个文件未显示")
    
    print(f"\n文件类型统计:")
    for ext, count in summary['extension_stats'].items():
        print(f"  {ext}: {count} 个")

def main():
    # 确保logs目录存在
    os.makedirs('logs', exist_ok=True)
    
    print_banner()
    
    if not is_admin():
        print("警告: 当前不是管理员权限，部分系统目录可能无法清理")
        if confirm_action("是否以管理员身份重新运行"):
            run_as_admin()
            return
    
    while True:
        print_menu()
        
        try:
            choice = int(input("请输入选项编号: ").strip())
        except ValueError:
            print("无效输入，请输入数字")
            continue
        
        if choice == 1:
            cleanup_workflow('quick')
        elif choice == 2:
            cleanup_workflow('standard')
        elif choice == 3:
            cleanup_workflow('deep')
        elif choice == 4:
            bigfile_workflow()
        elif choice == 5:
            print("谢谢使用，再见!")
            break
        else:
            print("无效选项，请重新输入")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n程序已终止")
        sys.exit(0)
    except Exception as e:
        logger.error(f"程序运行出错: {e}", exc_info=True)
        print(f"程序运行出错: {e}")
        sys.exit(1)