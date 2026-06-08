import os
import logging
from config import CLEANUP_ITEMS, CLEANUP_MODES
from utils import get_file_size, delete_file, list_files_with_pattern, format_size

logger = logging.getLogger(__name__)

class Cleaner:
    def __init__(self):
        self.results = {
            'cleaned': [],
            'skipped': [],
            'errors': [],
            'total_freed': 0
        }
    
    def scan(self, mode='standard'):
        """扫描可清理的文件"""
        items_to_clean = CLEANUP_MODES.get(mode, CLEANUP_MODES['standard'])
        scan_results = []
        
        for item_key in items_to_clean:
            item = CLEANUP_ITEMS.get(item_key)
            if not item:
                continue
            
            total_size = 0
            files = []
            
            for path in item['paths']:
                if not os.path.exists(path):
                    continue
                
                if item['pattern'] == '*':
                    if os.path.isfile(path):
                        files.append(path)
                        total_size += get_file_size(path)
                    elif os.path.isdir(path):
                        for root, dirs, filenames in os.walk(path):
                            for filename in filenames:
                                filepath = os.path.join(root, filename)
                                files.append(filepath)
                                total_size += get_file_size(filepath)
                else:
                    pattern_files = list_files_with_pattern(path, item['pattern'])
                    files.extend(pattern_files)
                    for f in pattern_files:
                        total_size += get_file_size(f)
            
            scan_results.append({
                'key': item_key,
                'name': item['name'],
                'files': files,
                'size': total_size,
                'need_admin': item['need_admin'],
                'safe': item['safe'],
                'note': item.get('note', '')
            })
        
        return scan_results
    
    def clean(self, items_to_clean):
        """执行清理操作"""
        self.results = {
            'cleaned': [],
            'skipped': [],
            'errors': [],
            'total_freed': 0
        }
        
        for item in items_to_clean:
            for filepath in item.get('files', []):
                file_size = get_file_size(filepath)
                success, error = delete_file(filepath)
                if success:
                    self.results['cleaned'].append({
                        'path': filepath,
                        'size': file_size
                    })
                    self.results['total_freed'] += file_size
                    logger.info(f"已清理: {filepath} ({format_size(file_size)})")
                else:
                    self.results['skipped'].append({
                        'path': filepath,
                        'reason': error,
                        'size': file_size
                    })
                    logger.warning(f"跳过: {filepath} - {error} (文件大小: {format_size(file_size)})")
        
        return self.results
    
    def get_summary(self):
        """获取清理摘要"""
        cleaned_count = len(self.results['cleaned'])
        skipped_count = len(self.results['skipped'])
        errors_count = len(self.results['errors'])
        
        return {
            'cleaned_count': cleaned_count,
            'skipped_count': skipped_count,
            'errors_count': errors_count,
            'total_freed': self.results['total_freed'],
            'total_freed_formatted': format_size(self.results['total_freed'])
        }