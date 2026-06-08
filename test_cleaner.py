import os
import sys
import unittest
import tempfile
import shutil
from datetime import datetime

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from utils import (
    is_admin,
    get_file_size,
    format_size,
    delete_file,
    format_time,
    list_files_with_pattern
)
from cleaner import Cleaner
from bigfile_finder import BigFileFinder
from config import CLEANUP_ITEMS, BIGFILE_CONFIG

class TestUtils(unittest.TestCase):
    """工具函数测试"""
    
    def test_format_size(self):
        """测试文件大小格式化"""
        self.assertEqual(format_size(1000), "1000 B")
        self.assertEqual(format_size(2048), "2.00 KB")
        self.assertEqual(format_size(2097152), "2.00 MB")
        self.assertEqual(format_size(2147483648), "2.00 GB")
    
    def test_format_time(self):
        """测试时间格式化"""
        import time
        timestamp = time.time()
        result = format_time(timestamp)
        # 验证格式正确
        self.assertTrue(len(result) == 19)
        self.assertTrue(result.count('-') == 2)
        self.assertTrue(result.count(':') == 2)
    
    def test_get_file_size(self):
        """测试获取文件大小"""
        with tempfile.NamedTemporaryFile(delete=False) as f:
            f.write(b"test content")
            temp_file = f.name
        
        try:
            size = get_file_size(temp_file)
            self.assertEqual(size, 12)
        finally:
            os.unlink(temp_file)
    
    def test_delete_file(self):
        """测试删除文件"""
        with tempfile.NamedTemporaryFile(delete=False) as f:
            f.write(b"test")
            temp_file = f.name
        
        self.assertTrue(os.path.exists(temp_file))
        success, error = delete_file(temp_file)
        self.assertTrue(success)
        self.assertIsNone(error)
        self.assertFalse(os.path.exists(temp_file))
    
    def test_delete_nonexistent_file(self):
        """测试删除不存在的文件"""
        success, error = delete_file("nonexistent_file_12345.txt")
        self.assertFalse(success)
        self.assertEqual(error, "路径不存在")
    
    def test_list_files_with_pattern(self):
        """测试按模式查找文件"""
        with tempfile.TemporaryDirectory() as tmpdir:
            os.makedirs(os.path.join(tmpdir, "subdir"))
            with open(os.path.join(tmpdir, "file1.txt"), "w") as f:
                f.write("test1")
            with open(os.path.join(tmpdir, "file2.txt"), "w") as f:
                f.write("test2")
            with open(os.path.join(tmpdir, "subdir", "file3.txt"), "w") as f:
                f.write("test3")
            
            files = list_files_with_pattern(tmpdir, "*.txt")
            # 模式匹配根目录下的文件
            self.assertEqual(len(files), 2)
            
            files = list_files_with_pattern(tmpdir, "*\\*.txt")
            # 嵌套模式匹配子目录下的文件
            self.assertEqual(len(files), 1)
            
            files = list_files_with_pattern(os.path.join(tmpdir, "subdir"), "*.txt")
            # 直接在子目录查找
            self.assertEqual(len(files), 1)

class TestCleaner(unittest.TestCase):
    """清理功能测试"""
    
    def setUp(self):
        self.cleaner = Cleaner()
    
    def test_scan_quick_mode(self):
        """测试快速模式扫描"""
        results = self.cleaner.scan('quick')
        self.assertIsInstance(results, list)
        self.assertGreaterEqual(len(results), 0)
    
    def test_scan_standard_mode(self):
        """测试标准模式扫描"""
        results = self.cleaner.scan('standard')
        self.assertIsInstance(results, list)
    
    def test_scan_deep_mode(self):
        """测试深度模式扫描"""
        results = self.cleaner.scan('deep')
        self.assertIsInstance(results, list)
    
    def test_clean_summary(self):
        """测试清理摘要"""
        summary = self.cleaner.get_summary()
        self.assertIn('cleaned_count', summary)
        self.assertIn('skipped_count', summary)
        self.assertIn('total_freed', summary)
        self.assertIn('total_freed_formatted', summary)
    
    def test_clean_empty_items(self):
        """测试清理空列表"""
        results = self.cleaner.clean([])
        self.assertEqual(len(results['cleaned']), 0)
        self.assertEqual(len(results['skipped']), 0)

class TestBigFileFinder(unittest.TestCase):
    """大体积文件查找功能测试"""
    
    def setUp(self):
        self.finder = BigFileFinder()
    
    def test_scan_basic(self):
        """测试基本扫描功能"""
        big_files = self.finder.scan()
        self.assertIsInstance(big_files, list)
    
    def test_scan_with_custom_dirs(self):
        """测试自定义目录扫描"""
        with tempfile.TemporaryDirectory() as tmpdir:
            big_files = self.finder.scan([tmpdir])
            self.assertIsInstance(big_files, list)
    
    def test_format_results(self):
        """测试结果格式化"""
        test_files = [{
            'path': 'test/file.txt',
            'size': 1024 * 1024 * 500,
            'mtime': datetime.now().timestamp(),
            'extension': '.txt'
        }]
        formatted = self.finder.format_results(test_files)
        self.assertEqual(len(formatted), 1)
        self.assertEqual(formatted[0]['size'], '500.00 MB')
        # 验证时间格式
        self.assertTrue(len(formatted[0]['modified']) == 19)
    
    def test_get_summary(self):
        """测试获取摘要"""
        test_files = [
            {'size': 1024 * 1024 * 500, 'extension': '.txt'},
            {'size': 1024 * 1024 * 600, 'extension': '.exe'}
        ]
        summary = self.finder.get_summary(test_files)
        self.assertEqual(summary['file_count'], 2)
        # 500MB + 600MB = 1100MB = 1153433600 字节
        self.assertEqual(summary['total_size'], 1153433600)
        self.assertEqual(summary['total_size_formatted'], '1.07 GB')

class TestConfig(unittest.TestCase):
    """配置测试"""
    
    def test_cleanup_items_exists(self):
        """测试清理项配置存在"""
        self.assertIsInstance(CLEANUP_ITEMS, dict)
        self.assertGreater(len(CLEANUP_ITEMS), 0)
    
    def test_bigfile_config_exists(self):
        """测试大文件配置存在"""
        self.assertIsInstance(BIGFILE_CONFIG, dict)
        self.assertIn('min_size_mb', BIGFILE_CONFIG)
        self.assertIn('scan_dirs', BIGFILE_CONFIG)
        self.assertIn('exclude_dirs', BIGFILE_CONFIG)
    
    def test_min_size_threshold(self):
        """测试最小文件大小阈值"""
        self.assertEqual(BIGFILE_CONFIG['min_size_mb'], 400)
    
    def test_cleanup_item_structure(self):
        """测试清理项结构"""
        for key, item in CLEANUP_ITEMS.items():
            self.assertIn('name', item)
            self.assertIn('paths', item)
            self.assertIn('pattern', item)
            self.assertIn('safe', item)
            self.assertIn('need_admin', item)

class TestIntegration(unittest.TestCase):
    """集成测试"""
    
    def test_full_workflow(self):
        """测试完整工作流程"""
        cleaner = Cleaner()
        finder = BigFileFinder()
        
        # 测试扫描
        scan_results = cleaner.scan('quick')
        self.assertIsInstance(scan_results, list)
        
        # 测试大文件查找
        big_files = finder.scan()
        self.assertIsInstance(big_files, list)
        
        # 测试清理（空列表）
        results = cleaner.clean([])
        self.assertIsInstance(results, dict)

def run_tests():
    """运行所有测试"""
    print("=" * 60)
    print("         C盘清理工具 - 测试套件")
    print("=" * 60)
    print(f"测试时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 60)
    
    # 创建测试套件
    suite = unittest.TestSuite()
    
    # 添加测试用例
    suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestUtils))
    suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestCleaner))
    suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestBigFileFinder))
    suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestConfig))
    suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestIntegration))
    
    # 运行测试
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("-" * 60)
    print(f"测试结果: {result.testsRun} 个测试")
    print(f"  - 通过: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"  - 失败: {len(result.failures)}")
    print(f"  - 错误: {len(result.errors)}")
    print("=" * 60)
    
    # 返回测试结果
    return result.wasSuccessful()

if __name__ == '__main__':
    success = run_tests()
    sys.exit(0 if success else 1)