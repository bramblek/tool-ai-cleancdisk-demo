import os
import shutil
import ctypes
import sys
import stat
from datetime import datetime

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def run_as_admin():
    if not is_admin():
        ctypes.windll.shell32.ShellExecuteW(
            None,
            "runas",
            sys.executable,
            " ".join(sys.argv),
            None,
            1
        )
        sys.exit(0)

def get_file_size(path):
    try:
        if os.path.isfile(path):
            return os.path.getsize(path)
        elif os.path.isdir(path):
            total_size = 0
            for dirpath, dirnames, filenames in os.walk(path):
                for filename in filenames:
                    try:
                        filepath = os.path.join(dirpath, filename)
                        total_size += os.path.getsize(filepath)
                    except:
                        pass
            return total_size
        return 0
    except:
        return 0

def format_size(bytes_size):
    if bytes_size < 1024:
        return f"{bytes_size} B"
    elif bytes_size < 1024 * 1024:
        return f"{bytes_size / 1024:.2f} KB"
    elif bytes_size < 1024 * 1024 * 1024:
        return f"{bytes_size / (1024 * 1024):.2f} MB"
    else:
        return f"{bytes_size / (1024 * 1024 * 1024):.2f} GB"

def format_time(timestamp):
    return datetime.fromtimestamp(timestamp).strftime("%Y-%m-%d %H:%M:%S")

def remove_readonly(func, path, exc_info):
    os.chmod(path, stat.S_IWRITE)
    func(path)

def delete_file(path):
    try:
        if os.path.isfile(path):
            os.remove(path)
            return True, None
        elif os.path.isdir(path):
            shutil.rmtree(path, onerror=remove_readonly)
            return True, None
        return False, "路径不存在"
    except PermissionError:
        return False, "权限不足"
    except FileNotFoundError:
        return False, "文件已被删除"
    except Exception as e:
        return False, str(e)

def list_files_with_pattern(base_path, pattern):
    import fnmatch
    results = []
    
    if not os.path.exists(base_path):
        return results
    
    if os.path.isfile(base_path):
        if fnmatch.fnmatch(os.path.basename(base_path), pattern):
            results.append(base_path)
        return results
    
    pattern_parts = pattern.replace('/', '\\').split('\\')
    
    def match_pattern_parts(path, parts, current_idx):
        if current_idx >= len(parts):
            return [path]
        
        matches = []
        current_pattern = parts[current_idx]
        
        if os.path.isfile(path):
            return matches
        
        try:
            for item in os.listdir(path):
                item_path = os.path.join(path, item)
                if fnmatch.fnmatch(item, current_pattern):
                    if current_idx == len(parts) - 1:
                        if os.path.isfile(item_path):
                            matches.append(item_path)
                        elif os.path.isdir(item_path):
                            for root, dirs, files in os.walk(item_path):
                                for f in files:
                                    matches.append(os.path.join(root, f))
                    else:
                        matches.extend(match_pattern_parts(item_path, parts, current_idx + 1))
        except PermissionError:
            pass
        except Exception:
            pass
        
        return matches
    
    results = match_pattern_parts(base_path, pattern_parts, 0)
    return results

def get_user_sid():
    try:
        import subprocess
        result = subprocess.run(
            ['whoami', '/user'],
            capture_output=True,
            text=True
        )
        lines = result.stdout.strip().split('\n')
        if len(lines) > 1:
            parts = lines[1].split()
            if len(parts) >= 2:
                return parts[-1]
    except:
        pass
    return None

def get_recycle_bin_path():
    sid = get_user_sid()
    if sid:
        return f'C:\\$Recycle.Bin\\{sid}'
    return 'C:\\$Recycle.Bin'

def safe_path_join(base, *paths):
    result = os.path.normpath(os.path.join(base, *paths))
    if not result.startswith(base):
        return None
    return result