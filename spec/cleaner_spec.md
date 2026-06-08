# C盘清理工具 - 清理项规格说明

## 1. 清理项汇总表

| 分类 | 安全级别 | 文件类型 | 路径 | 清理 |
|------|----------|----------|------|------|
| **系统临时文件** | 🟢 高 | 用户临时文件 | `%TEMP%` | ✅ |
| | 🟢 高 | Windows 临时文件 | `C:\Windows\Temp` | ✅ |
| | 🟢 高 | 回收站文件 | `C:\$Recycle.Bin\[SID]` | ✅ |
| | 🟢 高 | 缩略图缓存 | `C:\Users\[用户]\AppData\Local\Microsoft\Windows\Explorer\thumbcache_*.db` | ✅ |
| | 🟢 高 | DirectX 着色器缓存 | `C:\Users\[用户]\AppData\Local\D3DSCache` | ✅ |
| | 🟢 高 | 浏览器下载历史记录 | 各浏览器数据库 | ✅ |
| **浏览器缓存** | 🟡 中 | Chrome 缓存 | `C:\Users\[用户]\AppData\Local\Google\Chrome\User Data\Default\Cache` | ✅ |
| | 🟡 中 | Edge 缓存 | `C:\Users\[用户]\AppData\Local\Microsoft\Edge\User Data\Default\Cache` | ✅ |
| | 🟡 中 | Firefox 缓存 | `C:\Users\[用户]\AppData\Local\Mozilla\Firefox\Profiles\[xxx]\cache2` | ✅ |
| **系统缓存** | 🟡 中 | Windows 更新缓存 | `C:\Windows\SoftwareDistribution\Download` | ✅ |
| | 🟡 中 | 预取文件 | `C:\Windows\Prefetch\*.pf` | ❌ |
| | 🟡 中 | 系统错误报告 | `C:\ProgramData\Microsoft\Windows\WER` | ❌ |
| | 🟡 中 | Windows 事件日志 | `C:\Windows\System32\winevt\Logs\*.evtx` | ❌ |
| | 🟡 中 | CBS 日志 | `C:\Windows\Logs\CBS\CBS.log` | ❌ |
| | 🟡 中 | Windows 更新日志 | `C:\Windows\WindowsUpdate.log` | ❌ |
| | 🟡 中 | 内存转储文件 | `C:\Windows\MEMORY.DMP`, `C:\Windows\Minidump` | ❌ |
| | 🟡 中 | 磁盘检查文件 | `C:\found.000`, `C:\found.001` | ❌ |
| **低安全级别** | 🟠 低 | Windows.old 文件夹 | `C:\Windows.old` | ❌ |
| | 🟠 低 | 系统还原点 | vssadmin 管理 | ❌ |
| | 🟠 低 | 休眠文件 | `C:\hiberfil.sys` | ❌ |
| | 🟠 低 | 页面文件 | `C:\pagefile.sys` | ❌ |
| | 🟠 低 | 临时安装文件 | `C:\Windows\Installer\$PatchCache$` | ❌ |
| **其他可清理项** | 🔵 其他 | OneDrive 缓存 | `C:\Users\[用户]\AppData\Local\Microsoft\OneDrive\logs` | ✅ |
| | 🔵 其他 | Visual Studio 缓存 | `C:\Users\[用户]\AppData\Local\Microsoft\VisualStudio\[版本]\Extensions` | ✅ |
| | 🔵 其他 | .NET 优化缓存 | `C:\Windows\assembly\NativeImages_*` | ✅ |
| | 🔵 其他 | 字体缓存 | `C:\Windows\ServiceProfiles\LocalService\AppData\Local\FontCache` | ✅ |
| | 🔵 其他 | 位置缓存 | `C:\Users\[用户]\AppData\Local\Microsoft\Windows\Geolocation` | ✅ |
| | 🔵 其他 | 应用兼容性数据库 | `C:\Windows\AppCompat\Programs` | ✅ |
| | 🔵 其他 | 打印机临时文件 | `C:\Windows\System32\spool\printers` | ✅ |
| | 🔵 其他 | 远程桌面缓存 | `C:\Users\[用户]\AppData\Local\Microsoft\Terminal Server Client\Cache` | ✅ |
| | 🔵 其他 | Skype/Teams 缓存 | `C:\Users\[用户]\AppData\Local\Packages\Microsoft.SkypeApp_*` | ✅ |
| | 🔵 其他 | Outlook 缓存 | `C:\Users\[用户]\AppData\Local\Microsoft\Outlook\*.olk` | ✅ |
| | 🔵 其他 | 媒体播放器缓存 | `C:\Users\[用户]\AppData\Local\Microsoft\Media Player` | ✅ |
| | 🔵 其他 | 搜索索引缓存 | `C:\ProgramData\Microsoft\Search\Data\Applications\Windows\*.jrs` | ✅ |
| | 🔵 其他 | 诊断数据 | `C:\ProgramData\Microsoft\Diagnosis\ETLLogs` | ✅ |

## 2. 清理策略

### 2.1 安全级别说明
- 🟢 **高**：完全安全，不会影响系统运行
- 🟡 **中**：通常安全，但可能影响某些应用的历史记录
- 🟠 **低**：需谨慎操作，可能影响系统功能
- 🔵 **其他**：特定应用缓存，按需清理

### 2.2 清理模式
| 模式 | 包含范围 | 说明 |
|------|----------|------|
| 快速清理 | 高安全级别 | 快速释放空间，无风险 |
| 标准清理 | 高 + 浏览器缓存 + Windows更新缓存 | 平衡清理效果与安全性 |
| 深度清理 | 高 + 中(指定) + 其他可清理项 | 最大化释放空间 |

## 3. 大体积文件查找功能

### 3.1 扫描目录
| 目录路径 | 说明 |
|----------|------|
| `C:\Users\[用户]\Documents` | 用户文档 |
| `C:\Users\[用户]\Downloads` | 下载文件夹 |
| `C:\Users\[用户]\Desktop` | 桌面 |
| `C:\Users\[用户]\Videos` | 视频 |
| `C:\Users\[用户]\Music` | 音乐 |
| `C:\Users\[用户]\Pictures` | 图片 |
| `C:\Program Files` | 程序文件 |
| `C:\Program Files (x86)` | 32位程序文件 |
| `C:\ProgramData` | 程序数据 |

### 3.2 参数配置
- **最小文件大小阈值**：600MB
- **最大显示数量**：100个文件
- **排序方式**：按文件大小降序排列
- **排除目录**：系统保护目录（如 `System Volume Information`, `Recovery`）

### 3.3 输出信息
- 文件路径
- 文件大小（显示为 KB/MB/GB）
- 最后修改时间
- 文件扩展名统计

## 4. 排除的系统文件（禁止删除）

| 文件/目录 | 说明 |
|-----------|------|
| `C:\hiberfil.sys` | 休眠文件（需通过命令禁用） |
| `C:\pagefile.sys` | 虚拟内存文件 |
| `C:\swapfile.sys` | 交换文件 |
| `C:\System Volume Information` | 系统还原信息 |
| `C:\Recovery` | 恢复分区文件 |
| `C:\Boot` | 引导文件 |
| `C:\bootmgr` | 引导管理器 |
| `C:\BOOTSECT.BAK` | 引导扇区备份 |

## 5. 安全策略

1. **权限检查**：需要管理员权限才能访问系统目录
2. **确认机制**：清理前显示可释放空间大小，需用户确认
3. **日志记录**：记录清理操作，便于问题追溯
4. **错误处理**：跳过无法访问的文件，不中断整体流程