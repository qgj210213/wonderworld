# 解决 Pylance 导入错误

## 问题
```
Import "crewai_tools" could not be resolved
Pylance reportMissingImports
```

## 解决方案

### 方法1：重新加载 VS Code 窗口（最简单）

1. 按 `Ctrl + Shift + P` 打开命令面板
2. 输入 `Reload Window`
3. 选择 "Developer: Reload Window"

### 方法2：重启 Python 语言服务

1. 按 `Ctrl + Shift + P`
2. 输入 `Restart`
3. 选择 "Python: Restart Language Server"

### 方法3：配置 Python 解释器

1. 按 `Ctrl + Shift + P`
2. 输入 `Python: Select Interpreter`
3. 选择当前正在使用的 Python 解释器

### 方法4：验证安装

在终端运行以下命令验证包是否正确安装：

```bash
python -c "import crewai_tools; print('✅ crewai_tools 导入成功')"
```

如果看到成功消息，说明包已安装，只是 Pylance 需要重新加载。

### 方法5：清理并重新安装

如果上述方法都不行，尝试：

```bash
# 卸载
python -m pip uninstall crewai-tools -y

# 重新安装
python -m pip install crewai-tools

# 重新加载 VS Code 窗口
```

## 为什么会出现这个问题？

Pylance 是 VS Code 的 Python 语言服务器，它会缓存 Python 环境中的包信息。当你安装新包后，Pylance 可能不会立即识别到新安装的包。

## 最佳实践

1. **安装包后重新加载窗口** - 养成安装新包后重新加载 VS Code 的习惯
2. **使用虚拟环境** - 使用虚拟环境可以避免很多环境问题
3. **配置正确的解释器** - 确保 VS Code 使用的解释器与安装包的解释器一致

## 快速修复步骤

1️⃣ 确认包已安装：
```bash
python -m pip list | Select-String -Pattern "crewai"
```

2️⃣ 重新加载 VS Code：
`Ctrl + Shift + P` → `Reload Window`

3️⃣ 完成！现在应该不会再报错了。

## 注意事项

- 导入时使用下划线：`from crewai_tools import BaseTool`
- 包名使用连字符：`pip install crewai-tools`
- 这是 Python 的常见命名约定
