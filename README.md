# Asuka · 本地文件管理与文档检索

**从一份文档找到一组相关资料。** Asuka 在本地提取 PDF、Word、Excel 和文本内容，用关键词、标签和关系图组织文件。团队可通过局域网发现设备，直接共享选中的资料。

[桌面入口](gui_app.py) · [文档分析](document_analyzer/api/document_analyzer.py) · [搜索](local_file_manager/modules/search/search_engine.py) · [本地存储](local_file_manager/core/data_store.py)

## 从源代码启动

在 Windows 上安装 Python，打开仓库根目录的 PowerShell。下面使用独立环境，不修改全局包。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe gui_app.py
```

先导入一份不含隐私信息的测试文档，检索其中一个词，再添加标签并重新搜索。若启动时提示缺少 `QtCharts`，检查安装依赖和启动 GUI 使用的是否为同一解释器。

## 模块导览

| 任务 | 实现 | 核查方法 |
| --- | --- | --- |
| 文档处理 | [内容提取](document_analyzer/core/extractor.py) · [关键词](document_analyzer/core/keyword.py) | 对照原文检查抽取结果 |
| 文件关系 | [知识图谱](local_file_manager/modules/knowledge_graph/graph_viewer.py) | 检查节点与原始文件对应关系 |
| 局域网共享 | [发现](local_file_manager/modules/p2p/discovery.py) · [通信](local_file_manager/modules/p2p/communication.py) | 仅用测试文件确认收发双方 |

## 组件测试

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -p test_login_dialog.py
```

[独立登录组件](gui/dialogs/login_dialog.py)通过三项离屏测试：空输入拦截、错误凭据反馈和登录成功返回。主窗口的登录实现位于 `gui_app.py`。

开发规范见 [CODE_STYLE.md](CODE_STYLE.md)。
