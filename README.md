# NeoPlugin Registry

NeoPlugin 插件注册仓库 - 存储所有可用插件的元数据

## 📦 插件列表

查看 [entries/](entries/) 目录获取所有可用插件。

## 🚀 使用方法

### 同步仓库

```bash
python scripts/nmfpm.py -Sy
```

### 搜索插件

```bash
python scripts/nmfpm.py -Ss <关键词>
```

### 安装插件

```bash
python scripts/nmfpm.py -S <插件名>
```

## 📝 提交插件

要将你的插件添加到 registry：

1. Fork 这个仓库
2. 在 `entries/` 目录下创建 `<插件名>.json` 文件
3. 填写插件元数据（参考现有插件）
4. 提交 Pull Request

### 插件 Entry 格式

```json
{
  "name": "plugin-name",
  "type": "plugin",
  "version": "1.0.0",
  "versions": ["1.0.0", "0.9.0"],
  "description": "插件描述",
  "author": "作者名",
  "repository": "https://github.com/user/plugin-repo",
  "download_url": "https://github.com/user/plugin-repo/archive/v1.0.0.tar.gz",
  "checksum": "sha256:...",
  "dependencies": {
    "some-lib": "^1.0.0"
  },
  "keywords": ["keyword1", "keyword2"],
  "license": "MIT"
}
```

## 🤖 自动审核

所有提交的插件都会通过 GitHub Actions 自动审核：
- 检查 JSON 格式
- 验证必填字段
- 检查仓库是否存在
- 验证下载链接

## 📝 License

MIT License
