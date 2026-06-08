import os
import getpass

USERNAME = getpass.getuser()

# 清理项配置
CLEANUP_ITEMS = {
    # 高安全级别
    'user_temp': {
        'name': '用户临时文件',
        'paths': [os.path.expandvars('%TEMP%')],
        'pattern': '*',
        'safe': True,
        'need_admin': False
    },
    'windows_temp': {
        'name': 'Windows临时文件',
        'paths': ['C:\\Windows\\Temp'],
        'pattern': '*',
        'safe': True,
        'need_admin': True
    },
    'recycle_bin': {
        'name': '回收站',
        'paths': [f'C:\\$Recycle.Bin'],
        'pattern': '*',
        'safe': True,
        'need_admin': True
    },
    'thumbcache': {
        'name': '缩略图缓存',
        'paths': [f'C:\\Users\\{USERNAME}\\AppData\\Local\\Microsoft\\Windows\\Explorer'],
        'pattern': 'thumbcache_*.db',
        'safe': True,
        'need_admin': False
    },
    'd3d_cache': {
        'name': 'DirectX着色器缓存',
        'paths': [f'C:\\Users\\{USERNAME}\\AppData\\Local\\D3DSCache'],
        'pattern': '*',
        'safe': True,
        'need_admin': False
    },
    # 浏览器缓存
    'chrome_cache': {
        'name': 'Chrome缓存',
        'paths': [f'C:\\Users\\{USERNAME}\\AppData\\Local\\Google\\Chrome\\User Data\\Default\\Cache'],
        'pattern': '*',
        'safe': True,
        'need_admin': False
    },
    'edge_cache': {
        'name': 'Edge缓存',
        'paths': [f'C:\\Users\\{USERNAME}\\AppData\\Local\\Microsoft\\Edge\\User Data\\Default\\Cache'],
        'pattern': '*',
        'safe': True,
        'need_admin': False
    },
    'firefox_cache': {
        'name': 'Firefox缓存',
        'paths': [f'C:\\Users\\{USERNAME}\\AppData\\Local\\Mozilla\\Firefox\\Profiles'],
        'pattern': '*/cache2/*',
        'safe': True,
        'need_admin': False
    },
    # Windows更新缓存
    'windows_update': {
        'name': 'Windows更新缓存',
        'paths': ['C:\\Windows\\SoftwareDistribution\\Download'],
        'pattern': '*',
        'safe': True,
        'need_admin': True
    },
    # 其他可清理项
    'onedrive_cache': {
        'name': 'OneDrive缓存',
        'paths': [f'C:\\Users\\{USERNAME}\\AppData\\Local\\Microsoft\\OneDrive\\logs'],
        'pattern': '*',
        'safe': True,
        'need_admin': False
    },
    'vs_cache': {
        'name': 'Visual Studio缓存',
        'paths': [f'C:\\Users\\{USERNAME}\\AppData\\Local\\Microsoft\\VisualStudio'],
        'pattern': '*\\Extensions\\*',
        'safe': True,
        'need_admin': False
    },
    'dotnet_cache': {
        'name': '.NET优化缓存(NativeImages)',
        'paths': ['C:\\Windows\\assembly'],
        'pattern': 'NativeImages_*\\*',
        'safe': True,
        'need_admin': True,
        'note': '这些文件被Windows系统进程锁定，通常无法直接删除'
    },
    'font_cache': {
        'name': '字体缓存',
        'paths': ['C:\\Windows\\ServiceProfiles\\LocalService\\AppData\\Local\\FontCache'],
        'pattern': '*',
        'safe': True,
        'need_admin': True
    },
    'location_cache': {
        'name': '位置缓存',
        'paths': [f'C:\\Users\\{USERNAME}\\AppData\\Local\\Microsoft\\Windows\\Geolocation'],
        'pattern': '*',
        'safe': True,
        'need_admin': False
    },
    'compat_db': {
        'name': '应用兼容性数据库',
        'paths': ['C:\\Windows\\AppCompat\\Programs'],
        'pattern': '*',
        'safe': True,
        'need_admin': True
    },
    'printer_spool': {
        'name': '打印机临时文件',
        'paths': ['C:\\Windows\\System32\\spool\\printers'],
        'pattern': '*',
        'safe': True,
        'need_admin': True
    },
    'rdp_cache': {
        'name': '远程桌面缓存',
        'paths': [f'C:\\Users\\{USERNAME}\\AppData\\Local\\Microsoft\\Terminal Server Client\\Cache'],
        'pattern': '*',
        'safe': True,
        'need_admin': False
    },
    'skype_cache': {
        'name': 'Skype/Teams缓存',
        'paths': [f'C:\\Users\\{USERNAME}\\AppData\\Local\\Packages'],
        'pattern': 'Microsoft.SkypeApp_*\\*',
        'safe': True,
        'need_admin': False
    },
    'outlook_cache': {
        'name': 'Outlook缓存',
        'paths': [f'C:\\Users\\{USERNAME}\\AppData\\Local\\Microsoft\\Outlook'],
        'pattern': '*.olk',
        'safe': True,
        'need_admin': False
    },
    'wmp_cache': {
        'name': '媒体播放器缓存',
        'paths': [f'C:\\Users\\{USERNAME}\\AppData\\Local\\Microsoft\\Media Player'],
        'pattern': '*',
        'safe': True,
        'need_admin': False
    },
    'search_cache': {
        'name': '搜索索引缓存',
        'paths': ['C:\\ProgramData\\Microsoft\\Search\\Data\\Applications\\Windows'],
        'pattern': '*.jrs',
        'safe': True,
        'need_admin': True
    },
    'diagnostic_data': {
        'name': '诊断数据',
        'paths': ['C:\\ProgramData\\Microsoft\\Diagnosis\\ETLLogs'],
        'pattern': '*',
        'safe': True,
        'need_admin': True
    }
}

# 大体积文件查找配置
BIGFILE_CONFIG = {
    'min_size_mb': 400,
    'max_results': 100,
    'scan_dirs': [
        f'C:\\Users\\{USERNAME}\\Documents',
        f'C:\\Users\\{USERNAME}\\Downloads',
        f'C:\\Users\\{USERNAME}\\Desktop',
        f'C:\\Users\\{USERNAME}\\Videos',
        f'C:\\Users\\{USERNAME}\\Music',
        f'C:\\Users\\{USERNAME}\\Pictures',
        'C:\\Program Files',
        'C:\\Program Files (x86)',
        'C:\\ProgramData'
    ],
    'exclude_dirs': [
        'C:\\System Volume Information',
        'C:\\Recovery',
        'C:\\Windows\\System32',
        'C:\\Windows\\SysWOW64'
    ]
}

# 日志配置
LOG_CONFIG = {
    'log_dir': 'logs',
    'log_file': 'cleaner.log',
    'max_size_mb': 10,
    'backup_count': 5
}

# 清理模式配置
CLEANUP_MODES = {
    'quick': ['user_temp', 'thumbcache', 'd3d_cache'],
    'standard': ['user_temp', 'windows_temp', 'thumbcache', 'd3d_cache',
                 'chrome_cache', 'edge_cache', 'firefox_cache', 'windows_update'],
    'deep': list(CLEANUP_ITEMS.keys())
}