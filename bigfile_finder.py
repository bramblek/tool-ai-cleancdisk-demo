import os
import logging
from config import BIGFILE_CONFIG
from utils import get_file_size, format_size, format_time

logger = logging.getLogger(__name__)

class BigFileFinder:
    def __init__(self):
        self.min_size_bytes = BIGFILE_CONFIG['min_size_mb'] * 1024 * 1024
        self.max_results = BIGFILE_CONFIG['max_results']
        self.scan_dirs = BIGFILE_CONFIG['scan_dirs']
        self.exclude_dirs = BIGFILE_CONFIG['exclude_dirs']
    
    def _should_exclude(self, path):
        """检查路径是否应排除"""
        path = os.path.normpath(path)
        for exclude in self.exclude_dirs:
            if path.startswith(os.path.normpath(exclude)):
                return True
        return False
    
    def scan(self, custom_dirs=None):
        """扫描大体积文件"""
        big_files = []
        scan_dirs = custom_dirs if custom_dirs else self.scan_dirs
        
        for base_dir in scan_dirs:
            if not os.path.exists(base_dir):
                continue
            
            if self._should_exclude(base_dir):
                continue
            
            try:
                for root, dirs, filenames in os.walk(base_dir):
                    if self._should_exclude(root):
                        dirs[:] = []
                        continue
                    
                    for filename in filenames:
                        filepath = os.path.join(root, filename)
                        
                        if self._should_exclude(filepath):
                            continue
                        
                        try:
                            file_size = os.path.getsize(filepath)
                            if file_size >= self.min_size_bytes:
                                mtime = os.path.getmtime(filepath)
                                big_files.append({
                                    'path': filepath,
                                    'size': file_size,
                                    'mtime': mtime,
                                    'extension': os.path.splitext(filename)[1]
                                })
                        except (PermissionError, FileNotFoundError):
                            continue
                        except Exception as e:
                            logger.debug(f"无法访问文件: {filepath} - {e}")
            
            except PermissionError:
                logger.debug(f"无法访问目录: {base_dir}")
            except Exception as e:
                logger.error(f"扫描目录出错: {base_dir} - {e}")
        
        big_files.sort(key=lambda x: x['size'], reverse=True)
        
        if len(big_files) > self.max_results:
            big_files = big_files[:self.max_results]
        
        return big_files
    
    def get_summary(self, big_files):
        """获取扫描摘要"""
        total_size = sum(f['size'] for f in big_files)
        ext_stats = {}
        
        for f in big_files:
            ext = f['extension'].lower() or '.无扩展名'
            ext_stats[ext] = ext_stats.get(ext, 0) + 1
        
        return {
            'file_count': len(big_files),
            'total_size': total_size,
            'total_size_formatted': format_size(total_size),
            'extension_stats': ext_stats
        }
    
    def format_results(self, big_files):
        """格式化扫描结果"""
        formatted = []
        for f in big_files:
            formatted.append({
                'path': f['path'],
                'size': format_size(f['size']),
                'size_bytes': f['size'],
                'modified': format_time(f['mtime']),
                'extension': f['extension']
            })
        return formatted